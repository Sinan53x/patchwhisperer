import json
import shutil

import httpx
import pytest
from test_event import EVENT, EventAPI
from test_site import KB, ok_fetch, patch_html
from typer.testing import CliRunner

from patchwhisperer import cli
from patchwhisperer.analysis.event_picks import load_picks, refresh_picks
from patchwhisperer.kb.store import KBStore
from patchwhisperer.site.build import build_site

NAMES = ["Snow Boots", "Hand Warmers", "Peppermint", "Sugar Cookie", "Lump of Coal"]


def event():
    boots = EVENT["items"][0]
    items = [boots | {"name": n, "class_name": f"up_{i}", "effect": f"{n} effect."}
             for i, n in enumerate(NAMES)]
    items[0]["short"] = "Shrugs off slows"
    return EVENT | {"opens": {"1": "7 min"}, "items": items}


def row(item, wpa, purchases=1000, bucket=0):
    return {"item_id": item, "bucket": bucket, "wpa": wpa, "wpa_low": wpa - 0.5,
            "wpa_high": wpa + 0.5, "purchases": purchases}


class PicksAPI(EventAPI):
    # 999 is a shop item, which must not count towards the event's average
    overall = (row(0, 3), row(1, 2), row(2, 1), row(3, 0), row(4, -1), row(999, 40))
    by_hero = (row(0, 0, bucket=1), row(1, 0, bucket=1), row(2, 0, bucket=1),
               row(3, 4, bucket=1), row(4, 9, purchases=20, bucket=1))

    def items(self, type="upgrade"):
        return super().items() + [
            {"id": i, "class_name": f"up_{i}", "name": n} for i, n in enumerate(NAMES)
        ]

    def item_wpa(self, min_unix, bucket=None):
        return self.by_hero if bucket == "hero" else self.overall


@pytest.fixture
def kb(tmp_path):
    root = tmp_path / "kb"
    shutil.copytree(KB, root)
    # the newest patch is the one that gets refreshed
    for path in (root / "patches").iterdir():
        if path.name != "2026-01-01-111":
            shutil.rmtree(path)
    (root / "patches" / "2026-01-01-111" / "event.json").write_text(json.dumps(event()))
    return KBStore(root)


def picks(kb, api=None):
    return load_picks(refresh_picks(kb, api or PicksAPI()).parent)


def test_items_are_ranked_against_their_own_tier(kb):
    tier = picks(kb).overall[1]
    assert [(p.item, p.edge) for p in tier.best] == [("Snow Boots", 2.0), ("Hand Warmers", 1.0)]
    assert [p.item for p in tier.skip] == ["Lump of Coal", "Sugar Cookie"]


def test_hero_picks_skip_rare_items_and_flag_what_suits_the_hero(kb):
    (hero,) = picks(kb).heroes.values()
    assert [(p.item, p.suits) for p in hero[1].best] == [("Sugar Cookie", True)]


def test_patch_without_event_or_data_writes_nothing(kb):
    class Empty(PicksAPI):
        overall = (row(999, 40),)

    assert refresh_picks(kb, Empty()) is None
    (kb.root / "patches" / "2026-01-01-111" / "event.json").unlink()
    assert refresh_picks(kb, PicksAPI()) is None
    assert not list(kb.root.rglob("event_picks.json"))


def test_failed_refresh_keeps_last_picks_and_still_refreshes_tiers(kb, monkeypatch):
    path = refresh_picks(kb, PicksAPI())
    before = path.read_text()

    class Down(PicksAPI):
        def item_wpa(self, *args, **kwargs):
            raise httpx.ConnectError("down")

    refreshed = []
    monkeypatch.setattr(cli, "DeadlockAPI", Down)
    monkeypatch.setattr(
        "patchwhisperer.analysis.tiers.refresh_latest",
        lambda store, api, *, window: refreshed.append(window[0]) or "tiers.json",
    )
    result = CliRunner().invoke(cli.app, ["tiers", "refresh", "--kb", str(kb.root)])
    assert result.exit_code == 0, result.output
    assert refreshed == [path.parent]
    assert path.read_text() == before


def test_page_shows_picks_for_any_hero_and_in_the_hero_sheet(kb, tmp_path):
    refresh_picks(kb, PicksAPI())
    out = tmp_path / "dist"
    build_site(kb=kb.root, out=out, api=PicksAPI(), cache_dir=tmp_path / "c", fetch=ok_fetch)
    html = patch_html(out)
    section = html[html.index('id="picks"'):html.index('id="event"')]
    assert "Snow Boots" in section and "+2.0" in section
    assert "Shrugs off slows" in section
    assert "Hand Warmers effect." in section
    assert section.count("<option value=") == 2  # any hero, and the one with data
    sheets = html[html.index('id="sheet-store"'):]
    assert sheets.count('class="pick-board"') == 1
    assert "Suits this hero" in sheets


def test_event_without_picks_has_no_picks_section(kb, tmp_path):
    out = tmp_path / "dist"
    build_site(kb=kb.root, out=out, api=PicksAPI(), cache_dir=tmp_path / "c", fetch=ok_fetch)
    html = patch_html(out)
    assert 'id="event"' in html
    assert 'id="picks"' not in html and 'class="pick-board"' not in html
