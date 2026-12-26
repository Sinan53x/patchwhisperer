import hashlib
import json
import shutil
from datetime import date
from pathlib import Path

import pytest
from jinja2 import Environment, PackageLoader

import patchwhisperer.site.build as site_build
from patchwhisperer.analysis.schemas import (
    ArchetypeEffect,
    BigChange,
    HeroEntry,
    MetaPlay,
    SeasonBundle,
)
from patchwhisperer.analysis.tiers import (
    HeroTier,
    TierBand,
    TierSnapshot,
    build_band,
    build_snapshot,
)
from patchwhisperer.kb.store import slugify
from patchwhisperer.parse.models import Change, Direction, EntityType, Patch
from patchwhisperer.site.build import build_site, load_analysis
from patchwhisperer.site.page import (
    ArchiveEntry,
    _band_note,
    _driving_deltas,
    build_page_model,
    build_season_model,
)

FIXTURES = Path(__file__).parent / "fixtures" / "site"
KB = FIXTURES / "kb"
PATCH_DIR = KB / "patches" / "2026-01-01-111"

HERO_NAMES = [
    "Infernus", "Seven", "Vindicta", "Lady Geist", "Abrams", "Wraith",
    "McGinnis", "Paradox", "Dynamo", "Kelvin", "Haze", "Holliday", "Bebop",
    "Calico", "Grey Talon", "Mo & Krill", "Shiv", "Ivy", "Warden", "Yamato",
    "Lash", "Viscous", "Pocket", "Mirage", "Vyper", "Sinclair", "Mina",
    "Drifter", "Venator", "Victor", "Paige", "The Doorman", "Billy", "Graves",
]


class FakeAPI:
    def heroes(self):
        return [
            {
                "id": i + 1,
                "name": n,
                "images": {
                    "icon_image_small": f"https://img.example/{i}.png"
                },
            }
            for i, n in enumerate(HERO_NAMES)
        ]

    def hero_abilities(self, hero_id):
        return {
            1: [{"name": "Afterburn",
                 "image": "https://img.example/afterburn.png",
                 "type": "ability"}],
            5: [{"name": "Seismic Impact",
                 "image": "https://img.example/seismic.png",
                 "type": "ability"}],
            6: [{"name": "Full Auto",
                 "image": "https://img.example/fullauto.png",
                 "type": "ability"}],
        }.get(hero_id, [])

    def items(self, type="upgrade"):
        return [
            {"name": "Cultist Sacrifice", "item_slot_type": "weapon",
             "shop_image": "https://img.example/cultist.png"},
            {"name": "Tesla Bullets", "item_slot_type": "spirit",
             "image": "https://img.example/tesla.png"},
        ]


def ok_fetch(url):
    return b"PNG" + url.encode()


def bad_fetch(url):
    raise OSError("offline")


def build(tmp_path, fetch=ok_fetch):
    out = tmp_path / "dist"
    n = build_site(
        kb=KB, out=out, api=FakeAPI(),
        cache_dir=tmp_path / "cache", fetch=fetch,
    )
    return out, n


@pytest.fixture
def built(tmp_path):
    return build(tmp_path)


def patch_html(out):
    return (out / "patches" / "2026-01-01-111" / "index.html").read_text()


def all_html(out):
    return "\n".join(p.read_text() for p in out.rglob("*.html"))


def test_index_reuses_latest_page_model(tmp_path, monkeypatch):
    calls = []

    def record(*args, **kwargs):
        calls.append(args[1].date)
        return build_page_model(*args, **kwargs)

    monkeypatch.setattr(site_build, "build_page_model", record)
    build_site(KB, tmp_path / "out", FakeAPI(), tmp_path / "cache", ok_fetch)
    assert len(calls) == 1


def test_build_skips_dirs_missing_either_file(built):
    out, n = built
    assert n == 2
    assert (out / "index.html").exists()
    assert (out / "patches" / "index.html").exists()
    assert (out / "patches" / "2026-01-01-111" / "index.html").exists()
    assert (out / "patches" / "2026-01-03-333" / "index.html").exists()
    assert not (out / "patches" / "2026-01-02-222").exists()
    assert not (out / "patches" / "empty-dir").exists()


def test_writes_static_assets(built):
    out, _ = built
    assert (out / "style.css").exists()
    assert (out / "app.js").exists()
    assert any((out / "assets").iterdir())


def test_asset_urls_carry_content_hash(built):
    out, _ = built
    html = all_html(out)
    css_v = hashlib.sha256((out / "style.css").read_bytes()).hexdigest()[:8]
    js_v = hashlib.sha256((out / "app.js").read_bytes()).hexdigest()[:8]
    assert f"style.css?v={css_v}" in html
    assert f"app.js?v={js_v}" in html
    assert 'href="style.css"' not in html and 'src="app.js"' not in html


def test_subpath_safe_relative_links(built):
    out, _ = built
    index = (out / "index.html").read_text()
    page = patch_html(out)
    assert 'href="style.css?v=' in index
    assert 'src="app.js?v=' in index
    assert 'href="../../style.css?v=' in page
    assert 'src="../../app.js?v=' in page
    for html in (index, page):
        assert 'href="/' not in html
        assert 'src="/' not in html


def test_null_verdict_falls_back_to_direction(built):
    out, _ = built
    html = patch_html(out)
    assert 'data-slug="wraith" data-verdict=""' in html
    wraith = html.split('id="sheet-hero-wraith"', 1)[1].split("</article>", 1)[0]
    assert 'badge v-bench">down<' in wraith


def test_missing_image_falls_back_to_initials(tmp_path):
    out, _ = build(tmp_path, fetch=bad_fetch)
    html = patch_html(out)
    assert 'class="initials"' in html
    assert 'src="../../assets/' not in html


def test_one_liner_is_escaped(built):
    out, _ = built
    html = patch_html(out)
    assert "&lt;script&gt;alert" in html
    assert "<script>alert" not in html
    assert 'alert("x")' not in html


def test_pool_data_never_published(built):
    out, _ = built
    assert "POOL_SECRET_SHHH" not in all_html(out)


def test_empty_rows_fall_back_to_patch_changes(built):
    out, _ = built
    html = patch_html(out)
    abrams = html.split('id="sheet-hero-abrams"', 1)[1].split("</article>", 1)[0]
    assert "Seismic Impact cooldown increased from 20s to 24s" in abrams
    assert "e-bad" in abrams


def test_stale_output_is_removed(tmp_path):
    out = tmp_path / "dist"
    out.mkdir()
    (out / "stale.txt").write_text("old")
    stale_dir = out / "old-dir"
    stale_dir.mkdir()
    (stale_dir / "x").write_text("y")
    build_site(
        kb=KB, out=out, api=FakeAPI(),
        cache_dir=tmp_path / "cache", fetch=ok_fetch,
    )
    assert not (out / "stale.txt").exists()
    assert not stale_dir.exists()


def test_rebuild_is_idempotent(tmp_path):
    out1, _ = build(tmp_path)
    snapshot1 = {
        str(p.relative_to(out1)): p.read_bytes()
        for p in sorted(out1.rglob("*"))
        if p.is_file()
    }
    out2 = tmp_path / "dist2"
    build_site(
        kb=KB, out=out2, api=FakeAPI(),
        cache_dir=tmp_path / "cache2", fetch=ok_fetch,
    )
    snapshot2 = {
        str(p.relative_to(out2)): p.read_bytes()
        for p in sorted(out2.rglob("*"))
        if p.is_file()
    }
    assert snapshot1.keys() == snapshot2.keys()


class FakeArt:
    def hero_portrait(self, name):
        return "assets/p.png"

    def ability_icon(self, hero, ability):
        return "assets/a.png" if ability else None

    def item_icon(self, name):
        return "assets/i.png"

    def item_category(self, name):
        return "weapon"


def _fixture_page(mutate=None, tiers=None):
    analysis = load_analysis(PATCH_DIR / "analysis.json")
    patch = Patch.model_validate_json((PATCH_DIR / "patch.json").read_text())
    if mutate:
        mutate(analysis, patch)
    return build_page_model(analysis, patch, FakeArt(), tiers)


def test_unresolved_note_entity_is_a_system_not_a_hero():
    def add_mid_boss(analysis, patch):
        patch.changes.append(
            Change(
                section="General",
                entity_type=EntityType.unknown,
                entity_name="Mid-Boss",
                raw="Mid-Boss: Health increased by 20%",
                direction=Direction.neutral,
                resolved=False,
            )
        )
        analysis.heroes.heroes.append(
            HeroEntry(hero="Mid-Boss", direction="up", magnitude="major", one_liner="Tougher")
        )

    page = _fixture_page(add_mid_boss)
    assert "Mid-Boss" not in {h.name for h in page.heroes}
    assert "mid-boss" not in {h["slug"] for h in page.picker}
    mid_boss = next(s for s in page.systems if s.name == "Mid-Boss")
    assert mid_boss.change_summary == "Tougher"


def test_board_groups_come_from_the_notes_not_the_model_flag():
    def lie(analysis, patch):
        for h in analysis.heroes.heroes:
            h.in_notes = not h.in_notes

    page = _fixture_page(lie)
    direct = {
        c.entity_name
        for c in Patch.model_validate_json((PATCH_DIR / "patch.json").read_text()).changes
        if c.entity_type == EntityType.hero
    }
    for h in page.heroes:
        assert h.in_notes == (h.name in direct)
        if h.in_notes:
            assert h.board_group in {"buff", "nerf", "rework"}


def test_system_deltas_read_the_numbers_out_of_note_lines():
    deltas = _driving_deltas(
        [
            "Haunts base bounty and growth increased by 10%",
            "Comeback gold from non-hero sources increased from a max of 26% to 30% (when behind)",
            "Breakables growth reduced by 10%",
            "Steam Vents now grant stamina",
        ]
    )
    assert [(d.label, d.value, d.direction) for d in deltas] == [
        ("Haunts base bounty and growth", "+10%", "up"),
        ("Comeback gold from non-hero sources", "26% → 30%", "up"),
        ("Breakables growth", "-10%", "down"),
    ]


def test_approximate_delta_sign_stays_after_the_marker():
    deltas = _driving_deltas(
        [
            "Comeback souls reduced by ~5%",
            "Haunts bounty increased by ~5%",
            "Breakables growth reduced by -10%",
            "Trooper damage increased by +10%",
        ]
    )
    assert [d.value for d in deltas] == ["~−5%", "~+5%", "-10%", "+10%"]


def render(page):
    env = Environment(
        loader=PackageLoader("patchwhisperer.site", "templates"),
        autoescape=True,
    )
    return env.get_template("patch.html").render(page=page, rel="")


def test_item_detail_is_not_rendered_inside_the_grid(built):
    out, _ = built
    html = patch_html(out)
    grid = html.split('id="items"', 1)[1].split("</section>", 1)[0]
    assert 'id="sheet-item-' not in grid
    assert 'data-sheet="item-' in grid
    assert 'id="sheet-item-' in html


def test_biggest_changes_resolve_in_order_and_render(built):
    page = _fixture_page()
    assert [c.sheet for c in page.biggest_changes] == [
        "hero-infernus",
        "item-cultist-sacrifice",
        "sys-jungle-camps",
        "hero-abrams",  # kind said "item" but the subject is a hero
        None,  # unknown subject still renders
    ]
    assert [c.kind_label for c in page.biggest_changes] == [
        "Hero", "Item", "Map & economy", "Hero", "Hero",
    ]
    assert page.biggest_changes[0].portrait == "assets/p.png"
    assert page.biggest_changes[1].icon == "assets/i.png"
    out, _ = built
    biggest = patch_html(out).split('id="biggest"', 1)[1].split("</section>", 1)[0]
    assert 'data-sheet="hero-infernus"' in biggest
    assert 'data-sheet="sys-jungle-camps"' in biggest
    card = biggest.split('<div class="big-card', 1)[1].split("</div>", 1)[0]
    assert "Unresolved subject" in card
    assert "data-sheet" not in card


def test_biggest_cards_have_no_glyph_placeholder(built):
    out, _ = built
    biggest = patch_html(out).split('id="biggest"', 1)[1].split("</section>", 1)[0]
    assert "big-glyph" not in biggest
    assert "◆" not in biggest
    hero = biggest.split('data-sheet="hero-infernus"', 1)[1].split("</a>", 1)[0]
    assert "big-art" in hero
    assert "<img" in hero
    system = biggest.split('data-sheet="sys-jungle-camps"', 1)[1].split("</a>", 1)[0]
    assert "big-art" not in system
    for card in biggest.split('class="big-card')[1:]:
        assert card.index("big-kind") < card.index("big-rank")
        assert card.index("big-rank") < card.index("big-title")


def test_biggest_section_omitted_when_empty():
    def clear(analysis, patch):
        analysis.synthesis.biggest_changes = []

    page = _fixture_page(clear)
    assert page.biggest_changes == []
    assert 'id="biggest"' not in render(page)
    assert "Biggest changes" not in render(page).split("</nav>", 1)[0]


def test_biggest_changes_after_the_first_three_render_as_compact_briefs(built):
    out, _ = built
    biggest = patch_html(out).split('id="biggest"', 1)[1].split("</section>", 1)[0]
    feature, briefs = biggest.split('<div class="big-briefs">', 1)
    assert feature.count('class="big-card ') == 3
    assert briefs.count('class="big-card big-brief') == 2
    assert "Hero · Abrams · Nerf" in briefs
    assert "brief-token" in briefs
    css = (out / "style.css").read_text()
    assert ".big-briefs" in css
    assert "grid-template-columns: repeat(2, minmax(0, 1fr))" in css
    assert "-webkit-line-clamp: 2" in css


def test_tier_rows_order_moves_and_unrated():
    page = _fixture_page()
    assert [r.tier for r in page.tier_boards[0].rows] == ["S", "B", "C", "Unrated"]
    infernus = page.tier_boards[0].rows[0].heroes[0]
    assert (infernus.name, infernus.moved, infernus.was) == ("Infernus", "up", "A")
    abrams = page.tier_boards[0].rows[1].heroes[0]
    assert (abrams.name, abrams.moved, abrams.was) == ("Abrams", None, None)
    wraith = page.tier_boards[0].rows[2].heroes[0]
    assert (wraith.name, wraith.moved, wraith.was) == ("Wraith", "down", "B")
    unrated = page.tier_boards[0].rows[-1]
    assert "Vindicta" in {h.name for h in unrated.heroes}
    assert all(h.moved is None for h in unrated.heroes)


def test_tier_rows_exclude_non_heroes_and_sort_within_a_row():
    def mutate(analysis, patch):
        patch.changes.append(
            Change(
                section="General",
                entity_type=EntityType.unknown,
                entity_name="Mid-Boss",
                raw="Mid-Boss: Health increased by 20%",
                direction=Direction.neutral,
                resolved=False,
            )
        )
        analysis.heroes.heroes.append(
            HeroEntry(
                hero="Mid-Boss", direction="up", magnitude="major",
                tier_after="A",
            )
        )
        for name, before, after in [
            ("Seven", "C", "B"),  # riser
            ("Dynamo", "?", "B"),  # unmoved (before unknown)
            ("Haze", "B", "B"),  # unmoved
            ("Kelvin", "A", "B"),  # faller
        ]:
            h = next(x for x in analysis.heroes.heroes if x.hero == name)
            h.tier_before, h.tier_after = before, after

    page = _fixture_page(mutate)
    b_row = next(r for r in page.tier_boards[0].rows if r.tier == "B")
    assert [h.name for h in b_row.heroes] == [
        "Seven", "Abrams", "Dynamo", "Haze", "Kelvin",
    ]
    tiered = {h.name for r in page.tier_boards[0].rows for h in r.heroes}
    assert "Mid-Boss" not in tiered


def test_tier_board_has_a_visible_key_and_accessible_verdicts(built):
    out, _ = built
    html = patch_html(out)
    heroes = html.split('id="heroes"', 1)[1].split('id="plan"', 1)[0]
    assert "Keep" in heroes and "Watch" in heroes and "Bench" in heroes
    assert heroes.index("tier-key") < heroes.index("tier-row")
    assert 'aria-label="Infernus, tier S, moved up from A, keep"' in html


def test_tier_counts_keep_the_dynamic_hook_and_plural_words(built):
    out, _ = built
    html = patch_html(out)
    assert 'data-count data-singular="hero" data-plural="heroes">1 hero</span>' in html
    assert 'data-count data-singular="hero" data-plural="heroes">31 heroes</span>' in html
    js = (out / "app.js").read_text()
    assert 'getAttribute("data-singular")' in js
    assert 'n === 1 ? singular : plural' in js


def test_minor_items_and_systems_land_in_small_lists(built):
    page = _fixture_page()
    assert {it.name for it in page.small_items} == {"Kinetic Dash"}
    assert page.small_items[0].category == "weapon"  # FakeArt buckets all
    assert "Kinetic Dash" not in {
        it.name for g in page.item_groups for it in g.items
    }
    assert {g.category for g in page.item_groups} == {"weapon"}
    assert [s.name for s in page.systems] == ["Jungle camps"]
    assert [s.name for s in page.small_systems] == ["Steam Vents"]
    out, _ = built
    html = patch_html(out)
    assert 'id="sheet-item-kinetic-dash"' in html
    assert 'id="sheet-sys-steam-vents"' in html
    items_sec = html.split('id="items"', 1)[1].split("</section>", 1)[0]
    assert "Small item changes" in items_sec
    systems_sec = html.split('id="systems"', 1)[1].split("</section>", 1)[0]
    assert "Small map &amp; economy changes" in systems_sec


def test_sections_render_in_priority_order(built):
    out, _ = built
    html = patch_html(out)
    order = [
        html.index(f'id="{s}"')
        for s in ("meta", "biggest", "heroes", "plan", "items", "systems")
    ]
    assert order == sorted(order)


def test_legacy_thesis_and_counts_line():
    page = _fixture_page()
    html = render(page)
    assert html.count("Leads must convert.") == 1
    assert 'class="meta-plays"' not in html
    # infernus is only indirectly affected, so "buffed" counts note-kind only
    assert page.counts_line == "2 nerfed · 4 items · 2 map & economy"


def test_meta_plays_render_without_systems_on_hotfix():
    def hotfix(analysis, patch):
        analysis.systems = None
        meta = analysis.synthesis.meta_thesis
        meta.plays = [
            MetaPlay(title="Hold the wave", advice="Trade with your troopers."),
            MetaPlay(title="Pick & push", advice="Check respawns first."),
        ]

    html = render(_fixture_page(hotfix))
    assert 'href="#meta"' in html and 'id="plan"' not in html
    intro = html.split('id="meta"', 1)[1].split("</section>", 1)[0]
    assert intro.index("Hold the wave") < intro.index("Pick &amp; push")
    assert "Check respawns first." in intro
    assert "href=" not in intro


def test_no_empty_meta_section_or_nav_link():
    page = _fixture_page()
    page.meta_thesis.new = ""
    html = render(page)
    assert 'id="meta"' not in html and 'href="#meta"' not in html
    assert 'class="gauge"' in html


def test_lede_counts_expose_the_full_change_shape():
    def mutate(analysis, patch):
        patch.changes.extend([
            _direct_hero_change("Infernus"),
            _direct_hero_change("Vindicta"),
        ])
        entries = {h.hero: h for h in analysis.heroes.heroes}
        entries["Infernus"].change_kind = "rework"
        entries["Infernus"].change_size = "major"
        entries["Vindicta"].change_kind = "adjusted"
        entries["Vindicta"].change_size = "moderate"

    page = _fixture_page(mutate)
    assert page.counts.buffed == 0
    assert page.counts.nerfed == 2
    assert page.counts.reworked == 1
    assert page.counts.adjusted == 1
    assert page.counts.items == 4
    assert page.counts.systems == 2
    assert page.counts_line == "2 nerfed · 1 reworked · 1 adjusted · 4 items · 2 map & economy"
    html = render(page)
    assert "▼ 2 nerfed" in html
    assert "↻ 1 reworked" in html
    assert "≈ 1 adjusted" in html
    assert "4 items" in html
    assert "2 map &amp; economy" in html


def _direct_hero_change(name):
    return Change(
        section="Heroes",
        entity_type=EntityType.hero,
        entity_name=name,
        raw=f"{name}: adjusted",
        direction=Direction.neutral,
        resolved=True,
    )


def test_cast_orders_by_magnitude_and_keeps_page_order_for_ties():
    def mutate(analysis, patch):
        for name in ("Seven", "Vindicta", "Yamato"):
            patch.changes.append(_direct_hero_change(name))
        entries = {h.hero: h for h in analysis.heroes.heroes}
        entries["Seven"].magnitude = "major"
        entries["Seven"].direction = "down"
        entries["Vindicta"].magnitude = "moderate"
        entries["Vindicta"].direction = "neutral"
        entries["Vindicta"].change_kind = "rework"
        entries["Vindicta"].change_size = "major"
        entries["Yamato"].magnitude = "moderate"
        entries["Yamato"].direction = "up"
        entries["Yamato"].change_kind = "buff"
        entries["Yamato"].change_size = "minor"

    page = _fixture_page(mutate)
    assert [(h.name, h.effect) for h in page.cast] == [
        ("Seven", "down"),
        ("Vindicta", "neutral"),
        ("Abrams", "down"),
        ("Yamato", "up"),
        ("Wraith", "down"),
    ]


def test_buffed_and_nerfed_match_the_counts_line():
    def mutate(analysis, patch):
        patch.changes.append(_direct_hero_change("Infernus"))

    page = _fixture_page(mutate)
    assert (page.buffed, page.nerfed) == (1, 2)
    assert page.counts_line.startswith("1 buffed · 2 nerfed")


@pytest.mark.parametrize(
    ("patch_size", "kind"),
    [
        ("hotfix", "hotfix"),
        ("minor", "minor"),
        ("significant", "significant"),
        ("major", "major"),
        ("mystery", "minor"),
    ],
)
def test_patch_kind_comes_from_the_patch_size_lookup(patch_size, kind):
    def mutate(analysis, patch):
        analysis.synthesis.patch_size = patch_size

    assert _fixture_page(mutate).kind == kind


def test_day_and_month_year_come_from_the_patch_date():
    page = _fixture_page()
    assert page.date_display == "Jan 1, 2026"
    assert (page.day, page.month_year) == ("01", "Jan 2026")


def test_page_model_hero_sort():
    page = _fixture_page()
    assert page.headline == "Comeback gold moves to the jungle."
    assert page.heroes[0].name == "Infernus"  # major magnitude first
    infernus = page.heroes[0]
    assert infernus.tier_chip == "A → S"
    assert {c for g in infernus.groups for c in (g.ability,)} == {
        "Afterburn", None
    }
    wraith = next(h for h in page.heroes if h.name == "Wraith")
    assert wraith.badge_word == "down"
    vindicta = next(h for h in page.heroes if h.name == "Vindicta")
    assert vindicta.badge_word == "watch"


def test_lenient_load_drops_invalid_hero_entry():
    analysis = load_analysis(PATCH_DIR / "analysis.json")
    assert analysis.heroes is not None
    assert len(analysis.heroes.heroes) == 34
    assert all(h.hero for h in analysis.heroes.heroes)


def test_archive_lists_patch(built):
    out, _ = built
    html = (out / "patches" / "index.html").read_text()
    assert 'href="2026-01-01-111/"' in html
    assert "Fixture Update" in html


def _copy_kb(tmp_path):
    kb = tmp_path / "kb"
    shutil.copytree(KB, kb)
    return kb


def _add_direct_changes(patch_path, names):
    data = json.loads(patch_path.read_text())
    data["changes"].extend(
        {
            "section": "Heroes",
            "entity_type": "hero",
            "entity_name": name,
            "raw": f"{name}: adjusted",
            "direction": "neutral",
            "resolved": True,
        }
        for name in names
    )
    patch_path.write_text(json.dumps(data))


def _build_with_archive_entries(tmp_path, monkeypatch, kb=KB, api=None):
    entries = []
    real_entry = ArchiveEntry

    def capture(**kwargs):
        entry = real_entry(**kwargs)
        entries.append(entry)
        return entry

    monkeypatch.setattr(site_build, "ArchiveEntry", capture)
    out = tmp_path / "dist"
    build_site(
        kb=kb,
        out=out,
        api=api or FakeAPI(),
        cache_dir=tmp_path / "cache",
        fetch=ok_fetch,
    )
    return out, entries


def test_archive_entry_truncates_the_cast_to_four(tmp_path, monkeypatch):
    kb = _copy_kb(tmp_path)
    _add_direct_changes(
        kb / "patches" / "2026-01-01-111" / "patch.json",
        ["Infernus", "Dynamo", "Seven", "Vindicta"],
    )
    _, entries = _build_with_archive_entries(tmp_path, monkeypatch, kb=kb)

    entry = next(e for e in entries if e.patch_id == "2026-01-01-111")
    assert [h.name for h in entry.cast] == [
        "Infernus", "Abrams", "Wraith", "Dynamo",
    ]
    assert entry.cast_more == 2
    assert (entry.buffed, entry.nerfed) == (1, 2)
    assert (entry.kind, entry.day, entry.month_year) == ("major", "01", "Jan 2026")
    assert entry.badge is None


def archive_html(out):
    return (out / "patches" / "index.html").read_text()


def test_archive_links_use_headline_names_and_machine_readable_dates(built):
    out, _ = built
    html = archive_html(out)
    lead = html.split('<a class="archive-lead', 1)[1].split("</a>", 1)[0]
    assert 'aria-labelledby="archive-lead-headline archive-lead-title"' in lead
    assert "aria-label=" not in lead
    assert '<time class="archive-dateblock archive-lead-date" datetime="2026-01-03">' in lead
    assert 'id="archive-lead-headline"' in lead
    assert 'id="archive-lead-title"' in lead

    row_id = "archive-2026-01-01-111"
    row = html.split('href="2026-01-01-111/"', 1)[0].rsplit("<li>", 1)[1] + html.split('href="2026-01-01-111/"', 1)[1].split("</a>", 1)[0]
    assert f'aria-labelledby="{row_id}-headline {row_id}-title"' in row
    assert f'aria-describedby="{row_id}-counts"' in row
    assert '<time class="archive-dateblock archive-row-date" datetime="2026-01-01">' in row
    assert f'id="{row_id}-counts">2 nerfed</span>' in row
    assert "<img" in row and 'alt=""' in row


def test_archive_rendered_cast_overflow_chip(tmp_path):
    kb = _copy_kb(tmp_path)
    _add_direct_changes(
        kb / "patches" / "2026-01-01-111" / "patch.json",
        ["Infernus", "Dynamo", "Seven", "Vindicta"],
    )
    out = tmp_path / "dist"
    build_site(kb=kb, out=out, api=FakeAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    html = archive_html(out)
    assert '<span aria-hidden="true">+2</span>' in html
    assert '<span class="visually-hidden">2 more heroes</span>' in html


def test_archive_rendered_season_rank_badge(tmp_path):
    class RankAPI(FakeAPI):
        def ranks(self):
            names = ["Oracle", "Phantom", "Ascendant", "Eternus"]
            return [{"tier": 0, "name": "Obscurus"}] + [
                {"tier": i + 1, "name": n, "color": "#123456",
                 "images": {"small_webp": f"https://img/{n}.webp"}}
                for i, n in enumerate(names)
            ]

    out = tmp_path / "dist"
    build_site(kb=KB, out=out, api=RankAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    html = archive_html(out)
    assert '<span class="archive-rank-badge"><img src="../assets/rank-eternus-' in html


def _set_season_dates(kb, date_value, starts_value):
    season_path = kb / "patches" / "2026-01-03-333" / "season.json"
    data = json.loads(season_path.read_text())
    data["date"] = date_value
    data["starts"] = starts_value
    season_path.write_text(json.dumps(data))


def test_archive_omits_an_empty_date_block_for_an_undated_season(tmp_path):
    kb = _copy_kb(tmp_path)
    _set_season_dates(kb, "0", "0")
    out = tmp_path / "dist"
    build_site(kb=kb, out=out, api=FakeAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    html = archive_html(out)
    assert "since 0" not in html
    assert "since Jan 1" in html

    row_start = html.rfind('<a class="archive-row', 0, html.index('href="2026-01-03-333/"'))
    row_end = html.index("</a>", html.index('href="2026-01-03-333/"'))
    row = html[row_start:row_end]
    assert "no-date" in row
    assert "<time" not in row
    assert 'class="archive-day"' not in row
    assert 'class="archive-month"' not in row

    season = season_html(out)
    eyebrow = season.split('<p class="eyebrow">', 1)[1].split("</p>", 1)[0]
    assert " · started" not in eyebrow


@pytest.mark.parametrize("date_value", ["2026-01-03T04:05:06Z", "not-a-date"])
def test_season_start_parsing_does_not_depend_on_the_date_field(tmp_path, date_value):
    kb = _copy_kb(tmp_path)
    _set_season_dates(kb, date_value, "2026-01-03")
    out = tmp_path / "dist"
    build_site(kb=kb, out=out, api=FakeAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    html = archive_html(out)
    assert 'datetime="2026-01-03"' in html
    assert "not-a-date" not in html
    assert "2026-01-03T04:05:06Z" not in html
    assert "started Jan 3, 2026" in season_html(out)


def season_html(out):
    return (out / "patches" / "2026-01-03-333" / "index.html").read_text()


def test_season_page_renders_rules(built):
    out, _ = built
    html = season_html(out)
    assert "Ranked season" in html
    assert "Beta Season 9" in html
    assert "started Jan 3, 2026" in html
    assert "May 1, 2027" in html
    assert "<s>5 losses</s>" in html
    assert "<b>3 losses</b>" in html
    assert "Phantom and up have no shields at all." in html
    # brand-new rule: tagged New, no struck before
    assert '<span class="new-tag">New</span><b>50 matches</b>' in html
    assert 'id="who"' in html and "Players who grind" in html
    assert 'href="https://example.com/season"' in html


def test_season_rules_get_visual_indicators(built):
    html = season_html(built[0])
    # shields 5 -> 3: three kept pips and two lost ones
    assert html.count("pip p-keep") == 3 + 3  # shields + bans
    assert html.count("pip p-lost") == 2
    assert html.count("pip p-gained") == 1  # bans 3 -> 4
    # points 300 -> 350 are too big for pips, so they get bars
    assert 'class="bar-new" style="width: 100%"' in html
    assert 'class="bar-old" style="width: 86%"' in html
    assert "rule e-harsher" in html and "rule e-easier" in html
    assert "1 easier" in html and "1 harsher" in html and "2 neutral" in html


def test_season_number_is_unbreakable_in_display_text(built):
    html = season_html(built[0])
    assert "Beta Season\u00a09" in html

    bundle = SeasonBundle.model_validate_json(
        (KB / "patches" / "2026-01-03-333" / "season.json").read_text()
    )
    bundle.season_name = "Beta Season 2"
    bundle.headline = "Ranked Beta Season 2 resets ranks."
    page = build_season_model(bundle, "season-test", date(2026, 1, 10))
    assert page.season_name_display == "Beta Season\u00a02"
    assert page.headline_display == "Ranked Beta Season\u00a02 resets ranks."


def test_scoped_masthead_and_contrast_rules_are_present(built):
    css = (built[0] / "style.css").read_text()
    assert ".archive-masthead { display: block; }" in css
    assert '.season-lede' in css
    assert '"headline timeline"' in css
    assert ".season-lede h1 { text-wrap: wrap; }" in css
    assert ".rule.e-harsher .effect { color: #ff746b; }" in css


def test_season_ladder_marks_caps_and_shieldless_ranks(tmp_path):
    class RankAPI(FakeAPI):
        def ranks(self):
            names = ["Oracle", "Phantom", "Ascendant", "Eternus"]
            return [{"tier": 0, "name": "Obscurus"}] + [
                {"tier": i + 1, "name": n, "color": "#123456",
                 "images": {"small_webp": f"https://img/{n}.webp"}}
                for i, n in enumerate(names)
            ]

    out = tmp_path / "dist"
    build_site(kb=KB, out=out, api=RankAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    html = season_html(out)
    assert "Obscurus" not in html
    assert html.count('role="listitem"') == 4
    assert html.count("rung no-shield") == 2
    assert '<span class="pin pin-new">New max</span>' in html
    assert '<span class="pin pin-old">Old max</span>' in html
    assert "Soft reset about -1 badge" in html


def test_archive_lists_season_with_label(built):
    out, _ = built
    html = (out / "patches" / "index.html").read_text()
    assert 'href="2026-01-03-333/"' in html
    assert "Ranked season" in html
    assert "Ranked - Beta Season 9" in html


def test_archive_season_entry_has_season_kind_and_top_rank_badge(tmp_path, monkeypatch):
    class RankAPI(FakeAPI):
        def ranks(self):
            names = ["Oracle", "Phantom", "Ascendant", "Eternus"]
            return [{"tier": 0, "name": "Obscurus"}] + [
                {"tier": i + 1, "name": n, "color": "#123456",
                 "images": {"small_webp": f"https://img/{n}.webp"}}
                for i, n in enumerate(names)
            ]

    _, entries = _build_with_archive_entries(
        tmp_path, monkeypatch, api=RankAPI()
    )

    season = next(e for e in entries if e.patch_id == "2026-01-03-333")
    assert season.kind == "season"
    assert season.badge is not None
    assert season.badge.startswith("assets/rank-eternus-")
    assert season.badge.endswith(".webp")
    assert season.cast == []
    assert (season.cast_more, season.buffed, season.nerfed) == (0, 0, 0)
    assert (season.day, season.month_year) == ("03", "Jan 2026")


def test_root_index_stays_balance_patch_with_banner(tmp_path):
    out = tmp_path / "dist"
    build_site(
        kb=KB,
        out=out,
        api=FakeAPI(),
        cache_dir=tmp_path / "cache",
        fetch=ok_fetch,
        today=date(2026, 1, 10),
    )
    index = (out / "index.html").read_text()
    assert "Fixture Update" in index
    assert "Comeback gold moves to the jungle." in index
    assert 'href="patches/2026-01-03-333/"' in index
    assert "Ranked Beta Season 9 started Jan 3" in index


def test_no_banner_when_season_is_not_recent(built):
    out, _ = built
    index = (out / "index.html").read_text()
    assert "season-banner" not in index
    # the banner is also absent from individual patch pages
    assert "season-banner" not in patch_html(out)


def test_items_render_with_direction_badges(built):
    out, _ = built
    html = patch_html(out)
    assert "d-rework" in html
    assert "d-nerf" in html
    assert "d-buff" in html
    for cat in ("weapon", "spirit", "other"):
        assert f'class="cat">{cat}<' in html


def test_empty_kb_builds_nothing(tmp_path):
    out = tmp_path / "dist"
    n = build_site(
        kb=tmp_path / "nope", out=out, api=FakeAPI(),
        cache_dir=tmp_path / "cache", fetch=ok_fetch,
    )
    assert n == 0
    assert not (out / "index.html").exists()


def test_downloads_are_cached(tmp_path):
    calls = []

    def counting_fetch(url):
        calls.append(url)
        return b"PNG" + url.encode()

    out = tmp_path / "dist"
    cache = tmp_path / "cache"
    build_site(
        kb=KB, out=out, api=FakeAPI(),
        cache_dir=cache, fetch=counting_fetch,
    )
    first = len(calls)
    assert first > 0
    build_site(
        kb=KB, out=tmp_path / "dist2", api=FakeAPI(),
        cache_dir=cache, fetch=counting_fetch,
    )
    assert len(calls) == first


def test_picker_payload_is_json_safe(built):
    out, _ = built
    html = patch_html(out)
    marker = "window.PW_POOL = "
    payload = html.split(marker, 1)[1].split(";", 1)[0]
    heroes = json.loads(payload)
    assert {h["slug"] for h in heroes} >= {"infernus", "abrams", "wraith"}
    assert "<" not in payload


def test_board_follows_the_notes_kind_not_the_net_direction():
    def buffed_but_hurt_by_items(analysis, patch):
        h = next(h for h in analysis.heroes.heroes if h.hero == "Abrams")
        h.direction = "down"
        h.change_kind = "buff"
        h.change_size = "moderate"

    page = _fixture_page(buffed_but_hurt_by_items)
    abrams = next(h for h in page.heroes if h.name == "Abrams")
    assert abrams.board_group == "buff"
    assert abrams.kind_word == "Buffed"
    assert abrams.chevrons == 2


def test_unchanged_hero_gets_a_pool_only_group_and_site_has_no_owner_link(built):
    page = _fixture_page(_mark_unchanged)
    mina = next(h for h in page.heroes if h.name == "Infernus")
    assert mina.board_group == "unchanged"
    out, _ = built
    assert "github.com" not in all_html(out).lower()
    assert "sinan" not in all_html(out).lower()


def _mark_unchanged(analysis, patch):
    h = next(h for h in analysis.heroes.heroes if h.hero == "Infernus")
    h.direction = "neutral"


def test_biggest_change_with_a_shortened_system_name_still_links():
    analysis = load_analysis(PATCH_DIR / "analysis.json")
    patch = Patch.model_validate_json((PATCH_DIR / "patch.json").read_text())
    system = analysis.systems.systems_changed[0]
    short = system.system.split()[-1]
    analysis.synthesis.biggest_changes = [
        BigChange(kind="system", subject=short, title="t")
    ]
    page = build_page_model(analysis, patch, FakeArt())
    assert page.biggest_changes[0].sheet == f"sys-{slugify(system.system)}"


def _band(key, heroes):
    return TierBand(key=key, label=key, post_patch=True, matches=9000, heroes=heroes)


def test_measured_tiers_override_the_ai_read_everywhere():
    analysis = load_analysis(PATCH_DIR / "analysis.json")
    patch = Patch.model_validate_json((PATCH_DIR / "patch.json").read_text())
    hero = analysis.heroes.heroes[0].hero
    analysis.heroes.heroes[0].verdict = "bench"
    tiers = TierSnapshot(
        generated_at=1793400000,
        patch_unix=1793390000,
        bands=[
            _band("ranked", {hero: HeroTier(
                tier="S", prev_tier="B", win_rate=0.6, matches=1000,
                pick_rate=0.2, delta=0.03, delta_z=2.4, delta_significant=True,
            )}),
            # a legacy band (no z): the verdict stays on all ranks
            _band("high", {hero: HeroTier(
                tier="D", win_rate=0.4, matches=500, pick_rate=0.2,
            )}),
        ],
    )
    page = build_page_model(analysis, patch, FakeArt(), tiers)
    ranked, high = page.tier_boards
    top = ranked.rows[0]
    assert (top.tier, top.heroes[0].name) == ("S", hero)
    assert (top.heroes[0].moved, top.heroes[0].was) == ("up", "B")
    assert top.heroes[0].win_rate == "60.0%"
    assert high.rows[0].tier == "D"
    card = next(h for h in page.heroes if h.name == hero)
    assert (card.verdict, card.verdict_from) == ("keep", "ranked")
    assert [s.tier for s in card.tier_stats] == ["S", "D"]
    assert card.tier_stats[0].delta == "+3.0 since the patch"
    assert card.tier_stats[0].delta_effect == "good"


def test_too_few_post_patch_games_falls_back_to_pre_patch_data_and_says_so():
    rows = [{"hero_id": i, "wins": 300, "matches": 600} for i in range(1, 13)]
    band = build_band("ranked", "All", post=rows[:1], pre=rows, names={1: "Abrams"})
    assert band.post_patch is False
    assert band.heroes["Abrams"].prev_tier is None
    assert "from before it" in _band_note(band, "Nov 4")


def test_street_brawl_lines_are_kept_apart_from_main_game_changes():
    analysis = load_analysis(PATCH_DIR / "analysis.json")
    patch = Patch.model_validate_json((PATCH_DIR / "patch.json").read_text())
    patch.changes.append(
        Change(
            section="Street Brawl", entity_type=EntityType.hero,
            entity_name="Brawl Only Hero", raw="Brawl Only Hero: Radius down",
            direction=Direction.nerf, resolved=True,
        )
    )
    page = build_page_model(analysis, patch, FakeArt())
    assert "Brawl Only Hero" not in {h.name for h in page.heroes}
    brawl = next(s for s in page.small_systems if s.name == "Street Brawl only")
    assert brawl.lines == ["Brawl Only Hero: Radius down"]


def test_band_note_flags_an_early_post_patch_sample():
    from patchwhisperer.analysis.tiers import TierBand
    from patchwhisperer.site.page import _band_note

    early = TierBand(key="ranked", label="All ranks", post_patch=True, matches=6049, heroes={})
    settled = TierBand(key="ranked", label="All ranks", post_patch=True, matches=90000, heroes={})
    assert "early sample" in _band_note(early, "Nov 5")
    assert "early sample" not in _band_note(settled, "Nov 5")


def test_pace_card_shows_the_gauge(built):
    page = _fixture_page()
    assert page.tempo.position == 23  # 50 - 45 * 0.6 confidence toward tempo
    html = patch_html(built[0])
    assert 'class="gauge"' in html and "gauge-mark" in html
    assert "Early tempo" in html and "Late scaling" in html


def test_pace_card_stays_centered_when_a_patch_shifts_nothing():
    def neutral(analysis, patch):
        analysis.systems.tempo_shift.direction = "neutral"
        analysis.systems.archetype_effects = []

    page = _fixture_page(neutral)
    assert page.tempo.position == 50
    html = render(page)
    plan = html.split('id="plan"', 1)[1].split("</section>", 1)[0]
    assert 'class="gauge"' in plan
    assert "No hero type clearly favored." in plan


def test_pace_card_still_renders_when_archetypes_exist():
    def neutral_with_archetypes(analysis, patch):
        analysis.systems.tempo_shift.direction = "neutral"
        analysis.systems.archetype_effects = [
            ArchetypeEffect(
                archetype="split pusher",
                direction="down",
                magnitude="minor",
                why="slower rotations",
            )
        ]

    page = _fixture_page(neutral_with_archetypes)
    assert page.tempo is not None
    assert page.tempo.position == 50
    html = render(page)
    assert 'class="pace"' in html
    assert 'arche-chip d-down' in html


def test_archetype_chips_expose_direction_and_explanation_without_hover():
    def mutate(analysis, patch):
        analysis.systems.archetype_effects = [
            ArchetypeEffect(
                archetype="split pusher",
                direction="down",
                magnitude="minor",
                why="slower rotations",
            )
        ]

    html = render(_fixture_page(mutate))
    assert '<details class="arche-item d-down">' in html
    assert '<span class="visually-hidden"> hurt</span>' in html
    assert '<p class="arche-note">slower rotations</p>' in html
    chip = html.split('<details class="arche-item d-down">', 1)[1].split('</details>', 1)[0]
    assert "title=" not in chip


def test_map_and_economy_hides_completely_without_systems():
    def clear(analysis, patch):
        analysis.systems.systems_changed = []

    page = _fixture_page(clear)
    html = render(page)
    assert 'id="systems"' not in html
    nav = html.split("<nav", 1)[1].split("</nav>", 1)[0]
    assert 'href="#systems"' not in nav


def test_what_to_watch_is_gone(built):
    out, _ = built
    html = patch_html(out)
    assert "What to watch" not in html
    assert 'details class="watch"' not in html


def _snap(*bands):
    return TierSnapshot(
        generated_at=1793400000, patch_unix=1793390000, bands=list(bands)
    )


def _stat(win_rate, delta, matches=900, tier="B"):
    return HeroTier(
        tier=tier, win_rate=win_rate, matches=matches, pick_rate=0.1, delta=delta
    )


class _WindowAPI:
    def __init__(self, pre_matches):
        self.pre_matches, self.calls = pre_matches, []

    def heroes(self):
        return [{"id": 1, "name": "Abrams"}]

    def hero_stats(self, *, min_unix, max_unix=None, **_):
        self.calls.append((min_unix, max_unix))
        matches = self.pre_matches if max_unix else 0
        return [{"hero_id": 1, "wins": matches // 2, "matches": matches}]


PATCH_UNIX = 2_000_000_000
TWO_WEEKS_BEFORE = PATCH_UNIX - 14 * 86400


def test_comparison_starts_after_the_previous_patch():
    api = _WindowAPI(pre_matches=120_000)
    build_snapshot(api, PATCH_UNIX, prev_patch_unix=PATCH_UNIX - 6 * 86400)
    starts = {low for low, high in api.calls if high}
    assert starts == {PATCH_UNIX - 6 * 86400 + 3600}


def test_comparison_widens_when_the_previous_patch_is_too_recent():
    api = _WindowAPI(pre_matches=1200)
    build_snapshot(api, PATCH_UNIX, prev_patch_unix=PATCH_UNIX - 3600)
    assert any(low == TWO_WEEKS_BEFORE for low, high in api.calls if high)


def test_comparison_keeps_two_weeks_after_an_old_patch():
    api = _WindowAPI(pre_matches=120_000)
    build_snapshot(api, PATCH_UNIX, prev_patch_unix=PATCH_UNIX - 40 * 86400)
    assert {low for low, high in api.calls if high} == {TWO_WEEKS_BEFORE}


# -- measured tiers: honest statistics, presence, archetypes, meta lens ------

LIVE_LABELS = {
    "ranked": "All ranks",
    "high": "Ascendant+",
    "eternus": "Eternus",
    "experienced": "Experienced pilots",
}


def _live_stat(win_rate, presence=None, **extra):
    """A hero as the current tiers.py writes it: z and interval measured,
    presence known when the band has ban data."""
    fields = {
        "tier": "B", "win_rate": win_rate, "matches": 4000, "pick_rate": 0.2,
        "post_win_rate": win_rate, "z": 0.0, "ci_low": win_rate - 0.01,
        "ci_high": win_rate + 0.01, "presence": presence,
        "ban_rate": None if presence is None else 0.02,
    }
    return HeroTier(**(fields | extra))


def _live_band(key, heroes, post_patch=True):
    return TierBand(
        key=key, label=LIVE_LABELS.get(key, key), post_patch=post_patch,
        matches=40_000, heroes=heroes,
    )


def _live_snapshot(high_heroes, ranked_heroes=None):
    ranked_heroes = ranked_heroes or high_heroes
    return _snap(
        _live_band("ranked", ranked_heroes),
        _live_band("high", high_heroes),
        _live_band("eternus", high_heroes),
        _live_band("experienced", high_heroes),
    )


ROSTER = ["Infernus", "Abrams", "Wraith", "Vindicta", "Seven", "Haze"]


def _roster(presence=True):
    return {
        name: _live_stat(0.47 + 0.01 * i, presence=(0.6 - 0.1 * i) if presence else None)
        for i, name in enumerate(ROSTER)
    }


def _tile(page, board_key, name):
    board = next(b for b in page.tier_boards if b.key == board_key)
    return next(h for r in board.rows for h in r.heroes if h.name == name)


@pytest.mark.parametrize(
    ("significant", "arrow"), [(True, ("down", "A")), (False, (None, None))]
)
def test_tier_arrow_needs_a_significant_win_rate_change(significant, arrow):
    heroes = _roster()
    heroes["Wraith"] = heroes["Wraith"].model_copy(
        update={"tier": "C", "prev_tier": "A", "delta": -0.03,
                "delta_z": -2.5 if significant else -1.2,
                "delta_significant": significant}
    )
    page = _fixture_page(tiers=_live_snapshot(heroes))
    wraith = _tile(page, "ranked", "Wraith")
    assert (wraith.moved, wraith.was) == arrow


def test_legacy_tiers_without_significance_draw_no_arrows():
    legacy = {"Wraith": HeroTier(
        tier="C", prev_tier="A", win_rate=0.45, matches=900, pick_rate=0.1, delta=-0.03,
    )}
    page = _fixture_page(tiers=_snap(_live_band("ranked", legacy)))
    wraith = _tile(page, "ranked", "Wraith")
    assert (wraith.moved, wraith.was) == (None, None)
    stat = next(h for h in page.heroes if h.name == "Wraith").tier_stats[0]
    # significance unknown: shown plainly, neither colored nor called noise
    assert (stat.delta, stat.delta_effect) == ("-3.0 since the patch", "neutral")


def test_sheet_stat_shows_interval_presence_bans_and_noise():
    heroes = _roster()
    heroes["Abrams"] = heroes["Abrams"].model_copy(update={
        "win_rate": 0.526, "ci_low": 0.512, "ci_high": 0.540,
        "presence": 0.54, "ban_rate": 0.07, "delta": 0.009, "delta_z": 1.1,
        "uncertain": True,
    })
    page = _fixture_page(tiers=_live_snapshot(heroes))
    stat = next(h for h in page.heroes if h.name == "Abrams").tier_stats[0]
    assert stat.win_rate == "52.6%"
    assert stat.interval == "51.2–54.0%"
    assert stat.presence == "54% seen (7% banned)"
    assert stat.delta == "+0.9 since the patch, within noise"
    assert (stat.delta_effect, stat.delta_significant) == ("neutral", False)
    assert stat.uncertain


def test_low_ban_rate_is_left_out_of_presence():
    page = _fixture_page(tiers=_live_snapshot(_roster()))
    stat = next(h for h in page.heroes if h.name == "Infernus").tier_stats[0]
    assert stat.presence == "60% seen"


def test_tiles_carry_presence_uncertainty_and_one_archetype():
    heroes = _roster()
    heroes["Seven"] = heroes["Seven"].model_copy(update={
        "uncertain": True,
        "badges": ["Ban Magnet", "High-Elo Staple"],
        "primary_badge": "Ban Magnet",
        "badge_detail": "Banned in 21% of Ascendant+ games, 3.1x the average hero",
    })
    heroes["Haze"] = heroes["Haze"].model_copy(update={
        "badges": ["High-Elo Staple"], "primary_badge": "High-Elo Staple",
        "badge_detail": "Picked or banned in 60% of Ascendant+ games",
    })
    page = _fixture_page(tiers=_live_snapshot(heroes))
    seven = _tile(page, "high", "Seven")
    assert (seven.win_rate, seven.presence) == ("51.0%", "20%")
    assert seven.uncertain
    assert seven.archetype == "Ban Magnet"
    assert seven.archetype_detail.startswith("Banned in 21%")
    assert _tile(page, "high", "Haze").archetype == "Staple"
    assert not _tile(page, "high", "Infernus").uncertain
    card = next(h for h in page.heroes if h.name == "Seven")
    assert (card.archetype, card.archetype_detail) == (seven.archetype, seven.archetype_detail)


def test_verdict_reads_a_confident_ascendant_tier():
    high = _roster()
    high["Infernus"] = high["Infernus"].model_copy(update={"tier": "D", "z": -1.8})
    ranked = _roster()
    ranked["Infernus"] = ranked["Infernus"].model_copy(update={"tier": "S", "z": 1.4})
    page = _fixture_page(tiers=_live_snapshot(high, ranked))
    card = next(h for h in page.heroes if h.name == "Infernus")
    assert (card.verdict, card.verdict_from) == ("bench", "Ascendant+")


@pytest.mark.parametrize("why", ["uncertain", "pre_patch"])
def test_verdict_falls_back_to_all_ranks(why):
    high = _roster()
    high["Infernus"] = high["Infernus"].model_copy(
        update={"tier": "D", "z": -1.8, "uncertain": why == "uncertain"}
    )
    ranked = _roster()
    ranked["Infernus"] = ranked["Infernus"].model_copy(update={"tier": "S", "z": 1.4})
    tiers = _snap(
        _live_band("ranked", ranked),
        _live_band("high", high, post_patch=why != "pre_patch"),
    )
    card = next(h for h in _fixture_page(tiers=tiers).heroes if h.name == "Infernus")
    assert (card.verdict, card.verdict_from) == ("keep", "All ranks")


def test_all_four_bands_then_the_opt_in_meta_board():
    page = _fixture_page(tiers=_live_snapshot(_roster()))
    assert [b.label for b in page.tier_boards] == [
        "All ranks", "Ascendant+", "Eternus", "Experienced pilots", "Meta power",
    ]
    meta = page.tier_boards[-1]
    assert meta.key == "meta"
    assert "Opt-in meta lens: blends Ascendant+ win rate and pick+ban presence" in meta.note
    assert "Pure win-rate bands remain the default." in meta.note


def test_meta_board_orders_by_blended_score_not_win_rate():
    win_rate = dict(zip(ROSTER, [0.51, 0.50, 0.52, 0.53, 0.54, 0.55]))
    heroes = {
        name: _live_stat(win_rate[name], presence=0.9 if name == "Infernus" else 0.1)
        for name in ROSTER
    }
    page = _fixture_page(tiers=_live_snapshot(heroes))

    def order(key):
        board = next(b for b in page.tier_boards if b.key == key)
        return [h.name for r in board.rows for h in r.heroes if h.name in ROSTER]

    # Infernus barely wins but is in 90% of games: near last on win rate,
    # first (and S) on the meta lens
    assert order("high")[-2:] == ["Infernus", "Abrams"]
    assert order("meta")[0] == "Infernus"
    meta = next(b for b in page.tier_boards if b.key == "meta")
    assert (meta.rows[0].tier, [h.name for h in meta.rows[0].heroes]) == ("S", ["Infernus"])
    assert _tile(page, "meta", "Infernus").moved is None


def test_no_meta_board_without_presence():
    page = _fixture_page(tiers=_live_snapshot(_roster(presence=False)))
    assert "meta" not in [b.key for b in page.tier_boards]


def test_band_notes_name_each_bands_games():
    for key, who in [
        ("ranked", "ranked games"),
        ("high", "Ascendant and Eternus games"),
        ("eternus", "Eternus games"),
        ("experienced", "100+ games on the hero"),
    ]:
        band = _live_band(key, {})
        assert who in _band_note(band, "Dec 1")
    reset = _band_note(_live_band("eternus", {}), "Dec 1", reset_on="Nov 30")
    assert "Ranks were reset on Nov 30." in reset


def _render_with_tiers(tmp_path, snapshot):
    kb = _copy_kb(tmp_path)
    patch_dir = kb / "patches" / PATCH_DIR.name
    (patch_dir / "tiers.json").write_text(snapshot.model_dump_json())
    out = tmp_path / "dist"
    build_site(kb=kb, out=out, api=FakeAPI(), cache_dir=tmp_path / "cache", fetch=ok_fetch)
    return patch_html(out)


def test_measured_page_renders_honest_tiles_and_methodology(tmp_path):
    heroes = _roster()
    heroes["Seven"] = heroes["Seven"].model_copy(update={
        "uncertain": True, "badges": ["Ban Magnet"], "primary_badge": "Ban Magnet",
        "badge_detail": "Banned in 21% of Ascendant+ games",
    })
    html = _render_with_tiers(tmp_path, _live_snapshot(heroes))
    assert 'data-rank="meta" class="rank-opt"' in html
    assert 'class="tile tier-tile uncertain"' in html
    assert 'title="Small or noisy sample — tier may shift"' in html
    assert 'title="Win rate · Presence (pick + ban)"' in html
    assert '<span class="arch-badge" title="Banned in 21% of Ascendant+ games">Ban Magnet</span>' in html
    assert '<details class="how-tiers">' in html
    assert "|z| ≥ 2" in html
    assert "Meta power is opt-in." in html
    board = html[html.index('id="tier-board"'):html.index('id="changes-board"')]
    assert board.index("tier-note") < board.index("how-tiers")


def test_legacy_page_has_no_meta_lens_or_presence(tmp_path):
    legacy = {"Infernus": HeroTier(tier="A", win_rate=0.52, matches=900, pick_rate=0.1)}
    html = _render_with_tiers(tmp_path, _snap(_live_band("ranked", legacy)))
    assert 'data-rank="meta"' not in html
    assert "tier-pres" not in html
    assert "Meta power is opt-in." not in html
    assert '<details class="how-tiers">' in html


def test_estimate_board_has_no_methodology(built):
    out, _ = built
    assert "how-tiers" not in patch_html(out)


def test_repeat_builds_reuse_compiled_templates():
    # Each build still asks Jinja for the template so its reload check runs.
    first = site_build._env().get_template("patch.html")
    assert site_build._env().get_template("patch.html") is first
    assert site_build._env().auto_reload
