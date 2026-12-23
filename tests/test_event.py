import json
import shutil

import pytest
from conftest import load_post
from test_pipeline import fake_llm, kb  # noqa: F401 - fixtures
from test_site import KB, FakeAPI, ok_fetch, patch_html

from patchwhisperer.analysis.pipeline import patch_id_of, run_analysis
from patchwhisperer.parse.patch_parser import parse_patch
from patchwhisperer.site.build import build_site

EVENT = {
    "name": "Holiday gifts",
    "when": "Ends around Christmas.",
    "rules": ["One of three items at 7 and 14 minutes."],
    "opens": {"1": "7 min", "2": "14 min"},
    "items": [
        {"name": "Snow Boots", "class_name": "upgrade_snow_boots", "tier": 1,
         "slot": "vitality", "active": False, "effect": "60% slow resist."},
        {"name": "Yule Log", "class_name": "upgrade_yule_log", "tier": 2,
         "slot": "weapon", "active": True, "effect": "Allies shoot faster.",
         "limit": "One per team"},
    ],
}


class EventAPI(FakeAPI):
    def items(self, type="upgrade"):
        return super().items() + [
            {"name": "upgrade_yule_log", "item_slot_type": "weapon",
             "shop_image": "https://img.example/yule.png"},
        ]


@pytest.fixture
def site_kb(tmp_path):
    root = tmp_path / "kb"
    shutil.copytree(KB, root)
    return root


def build_html(site_kb, tmp_path):
    out = tmp_path / "dist"
    build_site(kb=site_kb, out=out, api=EventAPI(), cache_dir=tmp_path / "c", fetch=ok_fetch)
    return patch_html(out), (out / "index.html").read_text()


def edit_json(path, **fields):
    path.write_text(json.dumps(json.loads(path.read_text()) | fields))


def test_event_items_are_listed_on_the_page(site_kb, tmp_path):
    pdir = site_kb / "patches" / "2026-01-01-111"
    (pdir / "event.json").write_text(json.dumps(EVENT))
    for html in build_html(site_kb, tmp_path):
        assert 'href="#event"' in html
        assert "Ends around Christmas." in html
        assert "Tier 1 · from 7 min" in html
        assert "60% slow resist." in html
        assert "Weapon · Active · One per team" in html
        assert "assets/item-upgrade-yule-log" in html


def test_notes_that_skipped_analysis_are_printed(site_kb, tmp_path):
    pdir = site_kb / "patches" / "2026-01-01-111"
    edit_json(pdir / "analysis.json", systems=None, items=None, heroes=None)
    for html in build_html(site_kb, tmp_path):
        assert "From the patch notes" in html
        for change in json.loads((pdir / "patch.json").read_text())["changes"]:
            assert change["raw"] in html


def test_analyzed_patch_has_no_notes_warning_or_event(site_kb, tmp_path):
    for html in build_html(site_kb, tmp_path):
        assert "From the patch notes" not in html
        assert 'id="event"' not in html


def test_broker_post_and_its_event_reach_the_prompts(kb, fake_llm, entity_index):  # noqa: F811
    patch = parse_patch(load_post("12-22-2026"), entity_index)
    pdir = kb.patch_dir(patch_id_of(patch))
    (pdir / "event.json").write_text(json.dumps(EVENT))
    bundle = run_analysis(patch, kb, {}, [], fake_llm, update_kb=True)
    assert bundle.systems is not None
    assert bundle.kb_update is not None
    for stage in ("1", "3b1", "4"):
        assert "Yule Log (weapon, active)" in (pdir / f"stage{stage}.prompt.md").read_text()
    for stage in ("1", "4", "6"):
        assert "67 new festive items" in (pdir / f"stage{stage}.prompt.md").read_text()
