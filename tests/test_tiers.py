import json
import math

import pytest

from patchwhisperer.analysis.tiers import (
    BANDS,
    CI_Z,
    EXPERIENCED_GAMES,
    SHRINK_MAX,
    SHRINK_MIN,
    HeroTier,
    TierBand,
    Trait,
    award_badges,
    ban_rates,
    build_band,
    build_snapshot,
    load_tiers,
    measure,
    meta_power_band,
    pilot_gaps,
    pre_patch_snapshot,
    rank_slopes,
    tier_of_z,
    tier_probability,
)

HEROES = 24
NAMES = {i: f"H{i}" for i in range(1, HEROES + 1)}
PATCH = 2_000_000_000


def _row(hero_id, win_rate, matches, **extra):
    return {"hero_id": hero_id, "wins": round(win_rate * matches), "matches": matches, **extra}


def _offset(hero_id):
    """Heroes spread evenly from -4.6pp (H1) to +4.6pp (H24)."""
    return (hero_id - 12.5) * 0.004


def _volume(hero_id):
    return 20_000 + 400 * hero_id


class FakeAPI:
    """Ranked data with planted archetypes:
    H1 Specialist, H2 Ban Magnet, H12 falls hard after the patch,
    H23 a strong hero few play at high rank, H24 a pubstomper."""

    def __init__(self):
        self.calls = []

    def heroes(self):
        return [{"id": i, "name": n} for i, n in NAMES.items()]

    def hero_stats(self, *, min_unix, max_unix=None, **params):
        self.calls.append({"min_unix": min_unix, "max_unix": max_unix, **params})
        if params.get("bucket") == "avg_badge":
            return self._by_rank()
        if params.get("hero_matches_total_buckets"):
            return self._by_experience()
        pre = max_unix is not None
        high = params.get("min_average_badge") is not None
        rows = []
        for i in NAMES:
            wr = 0.5 + _offset(i)
            if i == 12 and pre:
                wr = 0.54
            n = _volume(i)
            if i == 23 and high:
                n = 4000
            rows.append(_row(i, wr, n))
        return rows

    def hero_ban_stats(self, **params):
        self.calls.append({"bans": True, **params})
        return [
            {"hero_id": i, "bucket": 0, "bans": 400 if i == 2 else 150, "matches": 1000}
            for i in NAMES
        ]

    def _by_rank(self):
        rows = []
        for i in NAMES:
            for rank in range(1, 12):
                wr = 0.5 + (0.08 - 0.01 * rank if i == 24 else 0.0)
                rows.append(_row(i, wr, 3000, bucket=rank * 10 + 3))
        return rows

    def _by_experience(self):
        rows = []
        for i in NAMES:
            novice, expert = (0.44, 0.56) if i == 1 else (0.48, 0.52)
            rows += [
                _row(i, novice, 5000, bucket=1),
                _row(i, 0.5, 5000, bucket=25),
                _row(i, expert, 5000, bucket=EXPERIENCED_GAMES),
            ]
        return rows


class NoExtrasAPI(FakeAPI):
    """An API without ban data whose bucketed queries fail."""

    hero_ban_stats = None

    def hero_stats(self, **params):
        if params.get("bucket") or params.get("hero_matches_total_buckets"):
            raise RuntimeError("unsupported filter")
        return super().hero_stats(**params)


@pytest.fixture(scope="module")
def snapshot():
    return build_snapshot(FakeAPI(), PATCH, prev_patch_unix=PATCH - 30 * 86400)


def _band(snapshot, key):
    return next(b for b in snapshot.bands if b.key == key)


# -- measurement -------------------------------------------------------------


def test_tier_cuts_are_z_scores():
    assert [tier_of_z(z) for z in (1.0, 0.99, 0.3, -0.5, -1.5, -1.51)] == [
        "S", "A", "A", "B", "C", "D",
    ]


def test_shrinkage_is_estimated_from_the_spread_between_heroes():
    spread = [_row(i, 0.5 + _offset(i), 20_000) for i in NAMES]
    _, wide = measure(spread)
    # 2.8pp true spread on big samples: k = p(1-p)/tau^2 ~ 320
    assert 250 < wide.shrink < 400

    noise = [_row(i, 0.5 + (0.004 if i % 2 else -0.004), 2000) for i in NAMES]
    _, flat = measure(noise)
    assert flat.shrink == SHRINK_MAX

    huge = [_row(i, 0.5 + _offset(i) * 5, 20_000) for i in NAMES]
    _, steep = measure(huge)
    assert steep.shrink == SHRINK_MIN


def test_measure_shrinks_toward_the_mean_and_brackets_it_with_an_80pct_interval():
    rows = [_row(i, 0.5 + _offset(i), 20_000) for i in NAMES]
    rows.append(_row(99, 0.70, 40))
    out, scale = measure(rows)
    tiny = out[99]
    assert scale.mean < tiny.post_win_rate < tiny.win_rate
    assert tiny.uncertain  # too few games to trust any tier
    best = out[24]
    se = math.sqrt(best.post_win_rate * (1 - best.post_win_rate) / (best.matches + scale.shrink))
    assert best.ci_high - best.ci_low == pytest.approx(2 * CI_Z * se)
    assert best.ci_low < best.post_win_rate < best.ci_high
    assert (best.tier, best.uncertain) == ("S", False)


def test_tiers_are_uncertain_when_the_hero_is_likely_in_another_tier():
    assert tier_probability(0.55, 0.01, 0.52, None) > 0.99
    on_the_cut = tier_probability(0.5201, 0.01, 0.52, 0.53)
    assert on_the_cut < 0.5
    rows = [_row(i, 0.5 + _offset(i), 600) for i in NAMES]
    out, _ = measure(rows)
    assert any(m.uncertain for m in out.values())
    assert not all(m.uncertain for m in out.values())


def test_significant_moves_need_a_real_win_rate_change():
    pre = [_row(i, 0.5 + _offset(i), 20_000) for i in NAMES]
    post = [dict(r) for r in pre]
    post[0] = _row(1, 0.5 + _offset(1) + 0.004, 20_000)  # ~0.8 sigma: noise
    post[1] = _row(2, 0.5 + _offset(2) + 0.03, 20_000)  # ~6 sigma: real
    band = build_band("ranked", "All ranks", post, pre, NAMES)
    h1, h2 = band.heroes["H1"], band.heroes["H2"]
    assert (h1.delta_significant, h2.delta_significant) == (False, True)
    assert h2.delta_z > 2 and h2.prev_matches == 20_000
    assert h2.delta == pytest.approx(0.03, abs=1e-4)


def test_too_few_post_patch_games_keeps_the_pre_patch_tiers_without_moves():
    pre = [_row(i, 0.5 + _offset(i), 20_000) for i in NAMES]
    post = [_row(i, 0.5, 10) for i in NAMES]
    band = build_band("ranked", "All ranks", post, pre, NAMES)
    assert not band.post_patch
    assert band.heroes["H24"].win_rate == pytest.approx(0.5 + _offset(24), abs=1e-4)
    assert all(h.prev_tier is None and h.delta_z is None for h in band.heroes.values())


# -- the snapshot --------------------------------------------------------------


def test_snapshot_has_the_four_bands_from_ranked_games_only(snapshot):
    assert [(b.key, b.label) for b in snapshot.bands] == [
        ("ranked", "All ranks"),
        ("high", "Ascendant+"),
        ("eternus", "Eternus"),
        ("experienced", "Experienced pilots"),
    ]
    eternus, experienced = _band(snapshot, "eternus"), _band(snapshot, "experienced")
    assert (eternus.min_badge, eternus.max_badge) == (111, 116)
    assert experienced.min_hero_matches_total == EXPERIENCED_GAMES
    for band in snapshot.bands:
        assert band.mean_win_rate == pytest.approx(0.5, abs=0.01)
        assert SHRINK_MIN <= band.shrink <= SHRINK_MAX
        assert list(band.cuts) == ["S", "A", "B", "C"]


def test_every_query_is_ranked_and_only_experienced_filters_pilots():
    api = FakeAPI()
    build_snapshot(api, PATCH)
    assert {c.get("match_mode") for c in api.calls} == {"ranked"}
    filtered = [c for c in api.calls if c.get("min_hero_matches_total")]
    assert filtered and all(c["min_average_badge"] == 101 for c in filtered)
    # high and experienced share a ban window, so they share one call
    bans = [c for c in api.calls if c.get("bans")]
    assert len(bans) == len(BANDS) - 1


def test_ban_rate_and_presence(snapshot):
    h2 = _band(snapshot, "high").heroes["H2"]
    assert h2.ban_rate == pytest.approx(0.4)
    assert h2.presence == pytest.approx(min(1.0, h2.pick_rate + 0.4))


def test_rank_slope_and_pilot_gap_are_measured(snapshot):
    ranked = _band(snapshot, "ranked").heroes
    assert ranked["H24"].rank_slope == pytest.approx(-0.01, abs=0.001)
    assert ranked["H24"].rank_slope_z < -2
    assert abs(ranked["H5"].rank_slope) < 0.001
    assert ranked["H1"].pilot_gap == pytest.approx(0.12)
    assert ranked["H5"].pilot_gap == pytest.approx(0.04)


def test_badges_are_planted_ones_only(snapshot):
    heroes = _band(snapshot, "high").heroes
    badged = {n: h.badges for n, h in heroes.items() if h.badges}
    assert "Specialist" in badged["H1"]
    assert badged["H2"][0] == "Ban Magnet"
    assert "Pubstomper" in badged["H24"]
    assert "Sleeper" in badged["H23"]
    assert len(badged) <= HEROES // 2
    h1 = heroes["H1"]
    assert h1.primary_badge == h1.badges[0]
    assert "win 12.0pp more often" in h1.badge_detail and "+4.3pp" in h1.badge_detail
    assert "40%" in heroes["H2"].badge_detail


def test_badges_are_the_same_in_every_band(snapshot):
    by_band = [b.heroes["H24"].badges for b in snapshot.bands]
    assert all(b == by_band[0] for b in by_band)


def test_missing_ban_data_and_failing_trait_queries_leave_fields_empty():
    snap = build_snapshot(NoExtrasAPI(), PATCH)
    for band in snap.bands:
        for h in band.heroes.values():
            assert h.ban_rate is None and h.presence is None
            assert h.rank_slope is None and h.pilot_gap is None
            assert not {"Ban Magnet", "Specialist", "Pubstomper"} & set(h.badges)


def test_pubstomper_needs_a_significant_slope():
    stat = HeroTier(tier="A", win_rate=0.53, matches=5000, pick_rate=0.3, post_win_rate=0.53)
    band = TierBand(
        key="ranked", label="All ranks", post_patch=True, matches=10_000,
        heroes={"X": stat}, mean_win_rate=0.5,
    )
    noisy = award_badges([band], {"X": Trait(-0.02, 0.02)}, {})
    clear = award_badges([band], {"X": Trait(-0.02, 0.002)}, {})
    assert noisy == {}
    assert [b for b, _ in clear["X"]] == ["Pubstomper"]


# -- trait parsing ------------------------------------------------------------


def test_ban_rates_skip_rows_without_matches():
    rows = [
        {"hero_id": 1, "bans": 10, "matches": 100},
        {"hero_id": 2, "bans": 0, "matches": 0},
        "garbage",
    ]
    assert ban_rates(rows) == {1: 0.1}


def test_rank_slope_ignores_unranked_badges_and_thin_cells():
    rows = [_row(1, 0.5, 1000, bucket=0), _row(1, 0.5, 10, bucket=43)]
    rows += [_row(2, 0.5, 1000, bucket=b) for b in (13, 53, 93)]
    rows += [_row(1, 0.5, 1000, bucket=b) for b in (13, 53)]
    out = rank_slopes(rows)
    assert 1 not in out  # two usable ranks only
    assert 2 in out


def test_pilot_gap_needs_both_ends():
    rows = [_row(1, 0.45, 1000, bucket=1), _row(2, 0.45, 1000, bucket=1),
            _row(2, 0.55, 1000, bucket=EXPERIENCED_GAMES)]
    out = pilot_gaps(rows)
    assert list(out) == [2]
    assert out[2].value == pytest.approx(0.10)


# -- compatibility -----------------------------------------------------------


def test_tiers_json_from_before_the_new_fields_still_loads(tmp_path):
    legacy = {
        "generated_at": 1,
        "patch_unix": 2,
        "bands": [{
            "key": "high", "label": "High rank", "post_patch": True, "matches": 9000,
            "heroes": {"Abrams": {
                "tier": "A", "prev_tier": "B", "win_rate": 0.52, "matches": 900,
                "pick_rate": 0.3, "delta": 0.01,
            }},
        }],
    }
    (tmp_path / "tiers.json").write_text(json.dumps(legacy))
    snap = load_tiers(tmp_path)
    abrams = snap.bands[0].heroes["Abrams"]
    assert abrams.tier == "A"
    assert (abrams.uncertain, abrams.delta_significant, abrams.badges) == (False, False, [])
    assert abrams.ci_low is None and abrams.primary_badge is None
    assert snap.bands[0].cuts == {}


def test_pre_patch_snapshot_is_ranked_and_measured():
    api = FakeAPI()
    snap = pre_patch_snapshot(api, PATCH)
    stat_calls = [c for c in api.calls if not c.get("bans")]
    assert stat_calls == [{
        "min_unix": PATCH - 14 * 86400, "max_unix": PATCH, "match_mode": "ranked",
        "min_average_badge": None, "max_average_badge": None,
    }]
    h24 = snap["H24"]
    assert h24["tier"] == "S"
    assert h24["ci_low"] < h24["win_rate"] < h24["ci_high"] + 0.01
    assert snap["H2"]["ban_rate"] == pytest.approx(0.4)
    assert snap["H2"]["presence"] == pytest.approx(snap["H2"]["pick_rate"] + 0.4)


# -- opt-in meta lens ---------------------------------------------------------


def _meta_input(win_rates, presences, **band):
    heroes = {
        f"H{i}": HeroTier(
            tier="B", prev_tier="A", win_rate=wr, post_win_rate=wr, matches=2000,
            pick_rate=pres, presence=pres, ban_rate=0.0, delta_significant=True,
        )
        for i, (wr, pres) in enumerate(zip(win_rates, presences), start=1)
    }
    return TierBand(key="high", label="Ascendant+", post_patch=True, matches=9000,
                    heroes=heroes, cuts={"S": 0.53}, **band)


def _z(values):
    mean = sum(values) / len(values)
    std = math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))
    return [(v - mean) / std for v in values]


def test_meta_power_is_z_win_rate_plus_z_presence_restandardized():
    wrs = [0.46, 0.48, 0.50, 0.51, 0.53, 0.55, 0.49, 0.52]
    pres = [0.70, 0.10, 0.25, 0.30, 0.15, 0.40, 0.20, 0.60]
    meta = meta_power_band(_meta_input(wrs, pres))
    expected = _z([w + p for w, p in zip(_z(wrs), _z(pres))])
    for i, z in enumerate(expected, start=1):
        stat = meta.heroes[f"H{i}"]
        assert stat.z == pytest.approx(z)
        assert stat.tier == tier_of_z(z)
    scores = [h.z for h in meta.heroes.values()]
    assert scores == sorted(scores, reverse=True)
    assert sum(scores) / len(scores) == pytest.approx(0.0, abs=1e-9)


def test_meta_power_rewards_presence_at_equal_win_rate():
    meta = meta_power_band(_meta_input([0.50, 0.50, 0.55, 0.45], [0.8, 0.1, 0.3, 0.3]))
    assert meta.heroes["H1"].z > meta.heroes["H2"].z
    assert list(meta.heroes)[-1] in ("H2", "H4")


def test_meta_power_band_is_its_own_opt_in_board():
    source = _meta_input([0.48, 0.50, 0.52], [0.2, 0.3, 0.4])
    meta = meta_power_band(source)
    assert (meta.key, meta.label, meta.matches, meta.post_patch) == (
        "meta", "Meta power", 9000, True,
    )
    assert meta.cuts == {}  # no win-rate threshold earns a meta tier
    # a lens, not a measured move: no arrows, and the source band is untouched
    assert all(h.prev_tier is None for h in meta.heroes.values())
    assert source.key == "high" and source.heroes["H1"].prev_tier == "A"


def test_meta_power_flags_thin_samples():
    source = _meta_input([0.48, 0.50, 0.52], [0.2, 0.3, 0.4])
    source.heroes["H1"].matches = 80
    meta = meta_power_band(source)
    assert meta.heroes["H1"].uncertain
    assert not meta.heroes["H2"].uncertain


def test_meta_power_needs_presence_on_every_hero():
    legacy = _meta_input([0.48, 0.50, 0.52], [0.2, 0.3, 0.4])
    legacy.heroes["H2"].presence = None
    assert meta_power_band(legacy) is None
    assert meta_power_band(_meta_input([0.5], [0.3])) is None


def test_patch_window_sorts_by_timestamp_then_directory(tmp_path):
    from pathlib import Path

    from patchwhisperer.analysis.tiers import latest_patch_window
    from patchwhisperer.kb.store import KBStore

    kb = KBStore(tmp_path)
    patch = Path("tests/fixtures/site/kb/patches/2026-01-01-111/patch.json")
    for name, year in (("b", 2026), ("z", 2025), ("a", 2026), ("partial", 2027)):
        directory = kb.patch_dir(name)
        data = dict(json.loads(patch.read_text()), date=f"{year}-01-01T00:00:00Z")
        (directory / "patch.json").write_text(json.dumps(data))
        if name != "partial":
            (directory / "analysis.json").touch()
    assert latest_patch_window(kb) == (kb.patch_dir("b"), 1767225600, 1767225600)
