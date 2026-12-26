"""Hero tiers measured from public match data, never from model opinion.

Each band shrinks every hero's win rate toward the band mean (empirical Bayes,
with the prior strength estimated from the spread the data actually shows),
then cuts tiers on the z-score of that posterior. Uncertainty, movement
significance and archetype badges are all measured, never guessed.
"""

import math
import time
from pathlib import Path
from typing import NamedTuple

from pydantic import BaseModel

from patchwhisperer.kb.store import KBStore
from patchwhisperer.parse.models import Patch

MIN_POST_PATCH_MATCHES = 3000
PRE_PATCH_DAYS = 14
SETTLE_SECONDS = 3600

# Empirical-Bayes prior strength, in pseudo-matches at the band mean.
SHRINK_FALLBACK = 300.0
SHRINK_MIN, SHRINK_MAX = 200.0, 1500.0
TAU2_FLOOR = 1e-5
MIN_HEROES_FOR_EB = 5
Z_STD_FLOOR = 0.012
TIER_CUTS = (("S", 1.0), ("A", 0.3), ("B", -0.5), ("C", -1.5))
TIER_ORDER = ("S", "A", "B", "C", "D")
CI_Z = 1.2816  # two-sided 80%
UNCERTAIN_MATCHES = 150
# A tier is uncertain when the hero is more likely outside it than in it.
UNCERTAIN_TIER_PROB = 0.5
SIGNIFICANT_Z = 2.0

EXPERIENCED_GAMES = 100
NOVICE_GAMES = 25
PILOT_BUCKETS = f"1,{NOVICE_GAMES},{EXPERIENCED_GAMES}"
RANK_TIERS = range(1, 12)  # Initiate .. Eternus
RANK_SLOPE_MIN_MATCHES = 30

# Badge gates, set against the 2026-11-30 patch's live data so that roughly a
# third of heroes earn one.
SPECIALIST_GAP = 0.04  # 100+ game pilots beat <25 game pilots by 4pp+ ...
SPECIALIST_EXCESS = 0.03  # ... and by 3pp more than the average hero's gap
PUBSTOMPER_SLOPE = -0.005  # loses 0.5pp+ win rate per rank tier climbed
BAN_MAGNET_RATIO = 2.0  # banned twice as often as the average hero
BAN_MAGNET_TOP = 5
BADGE_PRIORITY = ("Ban Magnet", "Specialist", "Pubstomper", "Sleeper", "High-Elo Staple")


class Band(NamedTuple):
    key: str
    label: str
    match_mode: str
    min_badge: int | None
    max_badge: int | None
    min_matches: int = MIN_POST_PATCH_MATCHES
    min_hero_matches_total: int | None = None


BANDS = (
    Band("ranked", "All ranks", "ranked", None, None),
    Band("high", "Ascendant+", "ranked", 101, 116),
    Band("eternus", "Eternus", "ranked", 111, 116, min_matches=1500),
    Band(
        "experienced", "Experienced pilots", "ranked", 101, 116,
        min_matches=1500, min_hero_matches_total=EXPERIENCED_GAMES,
    ),
)


class HeroTier(BaseModel):
    """One hero in one band. Every field past `delta` is optional so tiers.json
    files written before it existed still load."""

    tier: str
    prev_tier: str | None = None
    win_rate: float
    matches: int
    pick_rate: float
    delta: float | None = None
    # shrunk win rate the tier is cut on, its z-score and 80% interval
    post_win_rate: float | None = None
    z: float | None = None
    ci_low: float | None = None
    ci_high: float | None = None
    uncertain: bool = False
    prev_matches: int | None = None
    # z of the raw win-rate change; |delta_z| >= 2 is a real move, not noise
    delta_z: float | None = None
    delta_significant: bool = False
    # None when the band has no ban data; presence is then unknown too
    ban_rate: float | None = None
    presence: float | None = None
    # win-rate change per rank tier (ranked games), and its z
    rank_slope: float | None = None
    rank_slope_z: float | None = None
    # win rate of 100+ game pilots minus <25 game pilots, and its z
    pilot_gap: float | None = None
    pilot_gap_z: float | None = None
    badges: list[str] = []
    primary_badge: str | None = None
    badge_detail: str | None = None


class TierBand(BaseModel):
    key: str
    label: str
    post_patch: bool
    # player slots / 12; with a pilot filter that is fewer than the games played
    matches: int
    heroes: dict[str, HeroTier]
    min_badge: int | None = None
    max_badge: int | None = None
    min_hero_matches_total: int | None = None
    mean_win_rate: float | None = None
    shrink: float | None = None
    # lowest posterior win rate that still earns each tier (D has none)
    cuts: dict[str, float] = {}


class TierSnapshot(BaseModel):
    generated_at: int
    patch_unix: int
    bands: list[TierBand]


# -- measurement -----------------------------------------------------------


class Measured(NamedTuple):
    tier: str
    win_rate: float
    matches: int
    pick_rate: float
    post_win_rate: float
    z: float
    ci_low: float
    ci_high: float
    uncertain: bool


class Scale(NamedTuple):
    mean: float
    shrink: float
    std: float

    def cuts(self) -> dict[str, float]:
        return {name: self.mean + z * self.std for name, z in TIER_CUTS}


def _shrink(rates: list[tuple[float, int]], mean: float) -> float:
    """Prior strength k = p0(1-p0)/tau^2, where tau^2 is the hero-to-hero
    variance left after removing binomial noise."""
    if len(rates) < MIN_HEROES_FOR_EB:
        return SHRINK_FALLBACK
    avg = sum(p for p, _ in rates) / len(rates)
    observed = sum((p - avg) ** 2 for p, _ in rates) / len(rates)
    noise = sum(p * (1 - p) / n for p, n in rates) / len(rates)
    tau2 = max(observed - noise, TAU2_FLOOR)
    return min(max(mean * (1 - mean) / tau2, SHRINK_MIN), SHRINK_MAX)


def tier_of_z(z: float) -> str:
    return next((name for name, cut in TIER_CUTS if z >= cut), "D")


def _tier_bounds(tier: str, cuts: dict[str, float]) -> tuple[float | None, float | None]:
    i = TIER_ORDER.index(tier)
    low = cuts.get(tier)
    high = cuts.get(TIER_ORDER[i - 1]) if i > 0 else None
    return low, high


def _phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def tier_probability(p: float, se: float, low: float | None, high: float | None) -> float:
    """Posterior probability that the true win rate lies in [low, high)."""
    if not se:
        return 1.0
    above_low = 1 - _phi((low - p) / se) if low is not None else 1.0
    above_high = 1 - _phi((high - p) / se) if high is not None else 0.0
    return above_low - above_high


def measure(rows: list[dict]) -> tuple[dict[int, Measured], Scale | None]:
    rows = [r for r in rows if r.get("matches")]
    slots = sum(r["matches"] for r in rows)
    if not slots:
        return {}, None
    mean = sum(r["wins"] for r in rows) / slots
    total_matches = slots / 12
    k = _shrink([(r["wins"] / r["matches"], r["matches"]) for r in rows], mean)
    post = {r["hero_id"]: (r["wins"] + k * mean) / (r["matches"] + k) for r in rows}
    avg_post = sum(post.values()) / len(post)
    std = math.sqrt(sum((p - avg_post) ** 2 for p in post.values()) / len(post))
    scale = Scale(mean, k, max(std, Z_STD_FLOOR))
    cuts = scale.cuts()
    out = {}
    for r in rows:
        n, p = r["matches"], post[r["hero_id"]]
        z = (p - mean) / scale.std
        tier = tier_of_z(z)
        se = math.sqrt(p * (1 - p) / (n + k))
        ci_low, ci_high = max(0.0, p - CI_Z * se), min(1.0, p + CI_Z * se)
        in_tier = tier_probability(p, se, *_tier_bounds(tier, cuts))
        out[r["hero_id"]] = Measured(
            tier=tier,
            win_rate=r["wins"] / n,
            matches=n,
            pick_rate=n / total_matches,
            post_win_rate=p,
            z=z,
            ci_low=ci_low,
            ci_high=ci_high,
            uncertain=in_tier < UNCERTAIN_TIER_PROB or n < UNCERTAIN_MATCHES,
        )
    return out, scale


def _diff_z(wr: float, n: int, prev_wr: float, prev_n: int) -> float | None:
    se = math.sqrt(wr * (1 - wr) / n + prev_wr * (1 - prev_wr) / prev_n)
    return (wr - prev_wr) / se if se else None


def build_band(
    key: str,
    label: str,
    post: list[dict],
    pre: list[dict],
    names: dict[int, str],
    *,
    min_matches: int = MIN_POST_PATCH_MATCHES,
    bans: dict[int, float] | None = None,
    spec: Band | None = None,
) -> TierBand:
    match_count = _games(post)
    post_patch = match_count >= min_matches
    before, before_scale = measure(pre)
    current, scale = measure(post) if post_patch else (before, before_scale)
    heroes = {}
    for hero_id, m in current.items():
        if hero_id not in names:
            continue
        prior = before.get(hero_id) if post_patch else None
        delta_z = (
            _diff_z(m.win_rate, m.matches, prior.win_rate, prior.matches)
            if prior
            else None
        )
        ban_rate = bans.get(hero_id, 0.0) if bans else None
        presence = min(1.0, m.pick_rate + ban_rate) if ban_rate is not None else None
        heroes[names[hero_id]] = HeroTier(
            tier=m.tier,
            prev_tier=prior.tier if prior else None,
            win_rate=m.win_rate,
            matches=m.matches,
            pick_rate=m.pick_rate,
            delta=m.win_rate - prior.win_rate if prior else None,
            post_win_rate=m.post_win_rate,
            z=m.z,
            ci_low=m.ci_low,
            ci_high=m.ci_high,
            uncertain=m.uncertain,
            prev_matches=prior.matches if prior else None,
            delta_z=delta_z,
            delta_significant=delta_z is not None and abs(delta_z) >= SIGNIFICANT_Z,
            ban_rate=ban_rate,
            presence=presence,
        )
    return TierBand(
        key=key,
        label=label,
        post_patch=post_patch,
        matches=match_count if post_patch else _games(pre),
        heroes=heroes,
        min_badge=spec.min_badge if spec else None,
        max_badge=spec.max_badge if spec else None,
        min_hero_matches_total=spec.min_hero_matches_total if spec else None,
        mean_win_rate=scale.mean if scale else None,
        shrink=scale.shrink if scale else None,
        cuts=scale.cuts() if scale else {},
    )


def _games(rows: list[dict]) -> int:
    return sum(r["matches"] for r in rows) // 12


# -- opt-in meta lens --------------------------------------------------------

META_PRESENCE_WEIGHT = 1.0  # backtested: best nerf-vs-buff AUC, on the plateau


def _standardize(values: list[float]) -> list[float]:
    mean = sum(values) / len(values)
    std = math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))
    return [(v - mean) / std if std else 0.0 for v in values]


def meta_power_band(band: TierBand) -> TierBand | None:
    """Opt-in "Meta power" lens over one band: z(win rate) + w * z(presence),
    re-standardized so the usual z cuts apply, ordered strongest first.

    Blending in presence predicts Valve's nerfs better than win rate alone, but
    it measures meta pressure, not strength, so it never replaces a WR band.
    None when the band lacks presence (snapshots older than ban data)."""
    stats = band.heroes
    if len(stats) < 2 or any(s.presence is None for s in stats.values()):
        return None
    names = list(stats)
    wr = _standardize([stats[n].post_win_rate or stats[n].win_rate for n in names])
    pres = _standardize([stats[n].presence or 0.0 for n in names])
    score = _standardize([w + META_PRESENCE_WEIGHT * p for w, p in zip(wr, pres)])
    ranked = sorted(zip(names, score), key=lambda ns: -ns[1])
    heroes = {
        name: stats[name].model_copy(
            update={
                "tier": tier_of_z(z),
                "z": z,
                "prev_tier": None,
                "uncertain": stats[name].matches < UNCERTAIN_MATCHES,
            }
        )
        for name, z in ranked
    }
    return band.model_copy(
        update={"key": "meta", "label": "Meta power", "heroes": heroes, "cuts": {}}
    )


# -- hero traits (best effort: absent data leaves fields None) ---------------


class Trait(NamedTuple):
    value: float
    se: float

    @property
    def z(self) -> float:
        return self.value / self.se


def _best_effort(fn, **params) -> list[dict]:
    """Optional analytics: an API without the endpoint or filter yields no rows."""
    try:
        rows = fn(**params)
    except Exception:  # noqa: BLE001 - extras must never sink the tier list
        return []
    return rows if isinstance(rows, list) else []


def ban_rates(rows: list[dict]) -> dict[int, float]:
    return {
        r["hero_id"]: r["bans"] / r["matches"]
        for r in rows
        if isinstance(r, dict) and r.get("matches") and "bans" in r
    }


def rank_slopes(rows: list[dict]) -> dict[int, Trait]:
    """Weighted least-squares slope of a hero's win-rate offset from each rank
    tier's mean, in win-rate fraction per rank tier, with its z-score."""
    cells: dict[tuple[int, int], list[int]] = {}
    for r in rows:
        if not isinstance(r, dict) or "bucket" not in r:
            continue
        rank = r["bucket"] // 10
        if rank not in RANK_TIERS:
            continue
        cell = cells.setdefault((r["hero_id"], rank), [0, 0])
        cell[0] += r["wins"]
        cell[1] += r["matches"]
    rank_totals: dict[int, list[int]] = {}
    for (_, rank), (wins, n) in cells.items():
        t = rank_totals.setdefault(rank, [0, 0])
        t[0] += wins
        t[1] += n
    points: dict[int, list[tuple[float, float, float]]] = {}
    for (hero_id, rank), (wins, n) in cells.items():
        if n < RANK_SLOPE_MIN_MATCHES:
            continue
        rank_mean = rank_totals[rank][0] / rank_totals[rank][1]
        p = min(max(wins / n, 0.01), 0.99)
        points.setdefault(hero_id, []).append((rank, wins / n - rank_mean, n / (p * (1 - p))))
    out = {}
    for hero_id, pts in points.items():
        if len({x for x, _, _ in pts}) < 3:
            continue
        sw = sum(w for _, _, w in pts)
        xbar = sum(w * x for x, _, w in pts) / sw
        ybar = sum(w * y for _, y, w in pts) / sw
        sxx = sum(w * (x - xbar) ** 2 for x, _, w in pts)
        if not sxx:
            continue
        slope = sum(w * (x - xbar) * (y - ybar) for x, y, w in pts) / sxx
        out[hero_id] = Trait(slope, 1 / math.sqrt(sxx))
    return out


def pilot_gaps(rows: list[dict]) -> dict[int, Trait]:
    """Win rate of players with 100+ games on the hero minus those with fewer
    than 25, with the z-score of that gap."""
    by_hero: dict[int, dict[int, tuple[int, int]]] = {}
    for r in rows:
        if not isinstance(r, dict) or r.get("bucket") not in (1, EXPERIENCED_GAMES):
            continue
        by_hero.setdefault(r["hero_id"], {})[r["bucket"]] = (r["wins"], r["matches"])
    out = {}
    for hero_id, b in by_hero.items():
        if 1 not in b or EXPERIENCED_GAMES not in b:
            continue
        (w_new, n_new), (w_exp, n_exp) = b[1], b[EXPERIENCED_GAMES]
        if not n_new or not n_exp:
            continue
        p_new, p_exp = w_new / n_new, w_exp / n_exp
        se = math.sqrt(p_exp * (1 - p_exp) / n_exp + p_new * (1 - p_new) / n_new)
        if se:
            out[hero_id] = Trait(p_exp - p_new, se)
    return out


def _percentile(values: list[float], q: float) -> float:
    s = sorted(values)
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def _pp(x: float) -> str:
    return f"{x * 100:.1f}pp"


def _presence(stat: HeroTier) -> tuple[float, str]:
    """How often a hero shapes a game, and how to say it: picked or banned, or
    picked alone when the band has no ban data."""
    if stat.presence is not None:
        return stat.presence, "picked or banned"
    return stat.pick_rate, "picked"


def award_badges(
    bands: list[TierBand],
    slopes: dict[str, Trait],
    gaps: dict[str, Trait],
) -> dict[str, list[tuple[str, str]]]:
    """Measured archetypes per hero, each with a one-line reason carrying the
    numbers. Every rule is gated on significance or a percentile, so most heroes
    get none."""
    by_key = {b.key: b for b in bands}
    ranked, high, eternus = by_key.get("ranked"), by_key.get("high"), by_key.get("eternus")
    badges: dict[str, list[tuple[str, str]]] = {}

    def give(name: str, badge: str, detail: str) -> None:
        badges.setdefault(name, []).append((badge, detail))

    if high and high.heroes:
        bans = {n: h.ban_rate for n, h in high.heroes.items() if h.ban_rate is not None}
        mean_ban = sum(bans.values()) / len(bans) if bans else 0.0
        for name in sorted(bans, key=lambda n: -bans[n])[:BAN_MAGNET_TOP]:
            if mean_ban and bans[name] >= BAN_MAGNET_RATIO * mean_ban:
                give(
                    name,
                    "Ban Magnet",
                    f"Banned in {bans[name] * 100:.0f}% of {high.label} games, "
                    f"{bans[name] / mean_ban:.1f}x the average hero",
                )

    if gaps:
        mean_gap = sum(g.value for g in gaps.values()) / len(gaps)
        for name, g in gaps.items():
            excess = g.value - mean_gap
            if (
                g.value >= SPECIALIST_GAP
                and excess >= SPECIALIST_EXCESS
                and excess / g.se >= SIGNIFICANT_Z
            ):
                give(
                    name,
                    "Specialist",
                    f"Pilots with {EXPERIENCED_GAMES}+ games on the hero win "
                    f"{_pp(g.value)} more often than those under {NOVICE_GAMES} "
                    f"(average hero +{_pp(mean_gap)})",
                )

    if ranked and ranked.mean_win_rate is not None:
        for name, s in slopes.items():
            stat = ranked.heroes.get(name)
            if (
                stat
                and s.value <= PUBSTOMPER_SLOPE
                and s.z <= -SIGNIFICANT_Z
                and (stat.post_win_rate or stat.win_rate) > ranked.mean_win_rate
            ):
                give(
                    name,
                    "Pubstomper",
                    f"{stat.win_rate * 100:.1f}% across all ranks, but loses "
                    f"{_pp(-s.value)} of win rate per rank tier climbed",
                )

    if high and len(high.heroes) >= 4 and high.mean_win_rate is not None:
        presence = {n: _presence(h) for n, h in high.heroes.items()}
        p25 = _percentile([p for p, _ in presence.values()], 0.25)
        p75 = _percentile([p for p, _ in presence.values()], 0.75)
        for name, (pres, seen) in presence.items():
            for band in (high, eternus):
                stat = band.heroes.get(name) if band else None
                if (
                    stat
                    and pres <= p25
                    and stat.tier in ("S", "A")
                    and band.mean_win_rate is not None
                    and (stat.ci_low or 0.0) > band.mean_win_rate
                ):
                    give(
                        name,
                        "Sleeper",
                        f"{stat.tier} tier in {band.label} at {stat.win_rate * 100:.1f}%, "
                        f"yet {seen} in only {pres * 100:.0f}% of {high.label} games",
                    )
                    break
            stat = high.heroes[name]
            if pres >= p75 and (stat.post_win_rate or stat.win_rate) >= high.mean_win_rate:
                give(
                    name,
                    "High-Elo Staple",
                    f"{seen.capitalize()} in {pres * 100:.0f}% of {high.label} games "
                    f"and still winning {stat.win_rate * 100:.1f}%",
                )
    return badges


def _apply_traits(
    bands: list[TierBand],
    slopes: dict[str, Trait],
    gaps: dict[str, Trait],
    badges: dict[str, list[tuple[str, str]]],
) -> None:
    for band in bands:
        for name, stat in band.heroes.items():
            if name in slopes:
                stat.rank_slope, stat.rank_slope_z = slopes[name].value, slopes[name].z
            if name in gaps:
                stat.pilot_gap, stat.pilot_gap_z = gaps[name].value, gaps[name].z
            earned = dict(badges.get(name, []))
            stat.badges = [b for b in BADGE_PRIORITY if b in earned]
            if stat.badges:
                stat.primary_badge = stat.badges[0]
                stat.badge_detail = earned[stat.primary_badge]


# -- snapshot --------------------------------------------------------------


def build_snapshot(
    api, patch_unix: int, prev_patch_unix: int | None = None
) -> TierSnapshot:
    """Compare against games since the previous patch, so its effects aren't
    counted as this one's. Falls back to two weeks if those games are too few."""
    names = {h["id"]: h["name"] for h in api.heroes()}
    since = patch_unix + SETTLE_SECONDS
    two_weeks = patch_unix - PRE_PATCH_DAYS * 86400
    pre_since = max(two_weeks, (prev_patch_unix or 0) + SETTLE_SECONDS)
    bands: list[TierBand] = []
    windows: dict[str, dict] = {}
    ban_cache: dict[tuple, dict[int, float]] = {}
    for spec in BANDS:
        common = {
            "match_mode": spec.match_mode,
            "min_average_badge": spec.min_badge,
            "max_average_badge": spec.max_badge,
        }
        if spec.min_hero_matches_total is not None:
            common["min_hero_matches_total"] = spec.min_hero_matches_total
        post = api.hero_stats(min_unix=since, **common)
        pre_window = {"min_unix": pre_since, "max_unix": patch_unix}
        pre = api.hero_stats(**pre_window, **common)
        if pre_since > two_weeks and _games(pre) < spec.min_matches:
            pre_window = {"min_unix": two_weeks, "max_unix": patch_unix}
            pre = api.hero_stats(**pre_window, **common)
        window = {"min_unix": since} if _games(post) >= spec.min_matches else pre_window
        windows[spec.key] = window
        ban_query = {
            **window,
            "match_mode": spec.match_mode,
            "min_average_badge": spec.min_badge,
            "max_average_badge": spec.max_badge,
        }
        ban_key = tuple(sorted(ban_query.items()))
        if ban_key not in ban_cache:
            ban_cache[ban_key] = ban_rates(
                _best_effort(getattr(api, "hero_ban_stats", None), **ban_query)
            )
        bands.append(
            build_band(
                spec.key, spec.label, post, pre, names,
                min_matches=spec.min_matches,
                bans=ban_cache[ban_key] or None,
                spec=spec,
            )
        )
    # Rank slope and pilot gap need volume, so they come from all ranked games.
    trait_window = windows.get("ranked", {"min_unix": since})
    slope_rows = _best_effort(
        api.hero_stats, **trait_window, match_mode="ranked", bucket="avg_badge"
    )
    gap_rows = _best_effort(
        api.hero_stats, **trait_window, match_mode="ranked",
        hero_matches_total_buckets=PILOT_BUCKETS,
    )
    slopes = {names[h]: t for h, t in rank_slopes(slope_rows).items() if h in names}
    gaps = {names[h]: t for h, t in pilot_gaps(gap_rows).items() if h in names}
    _apply_traits(bands, slopes, gaps, award_badges(bands, slopes, gaps))
    return TierSnapshot(
        generated_at=int(time.time()), patch_unix=patch_unix, bands=bands
    )


def ranked_snapshot(
    api,
    min_unix: int,
    max_unix: int | None = None,
    min_badge: int | None = None,
    max_badge: int | None = None,
) -> dict[str, dict]:
    """Per-hero ranked stats by name, from the same games and the same
    measurement as a tier band: win and pick rate, measured tier, 80% interval,
    and ban rate and presence when ban data exists."""
    window = {"min_unix": min_unix, "max_unix": max_unix}
    badges = {"min_average_badge": min_badge, "max_average_badge": max_badge}
    rows = api.hero_stats(**window, match_mode="ranked", **badges)
    names = {h["id"]: h["name"] for h in api.heroes()}
    measured, _ = measure(rows)
    bans = ban_rates(
        _best_effort(getattr(api, "hero_ban_stats", None), **window, match_mode="ranked", **badges)
    )
    total_matches = sum(r["matches"] for r in rows) / 12
    snap: dict[str, dict] = {}
    for r in rows:
        n = r["matches"]
        entry = {
            "hero_id": r["hero_id"],
            "matches": n,
            "win_rate": r["wins"] / n if n else 0.0,
            "pick_rate": n / total_matches if total_matches else 0.0,
        }
        m = measured.get(r["hero_id"])
        if m:
            entry |= {"tier": m.tier, "ci_low": m.ci_low, "ci_high": m.ci_high,
                      "uncertain": m.uncertain}
        if bans:
            entry["ban_rate"] = bans.get(r["hero_id"], 0.0)
            entry["presence"] = min(1.0, entry["pick_rate"] + entry["ban_rate"])
        snap[names.get(r["hero_id"], str(r["hero_id"]))] = entry
    return snap


def pre_patch_snapshot(api, patch_ts: float) -> dict[str, dict]:
    """Ranked state over the two weeks before a patch: the prior the analysis
    reasons from and the tiers `sync_kb_tiers` writes."""
    patch_unix = int(patch_ts)
    return ranked_snapshot(api, patch_unix - PRE_PATCH_DAYS * 86400, patch_unix)


def tiers_path(patch_dir: Path) -> Path:
    return patch_dir / "tiers.json"


def load_tiers(patch_dir: Path) -> TierSnapshot | None:
    path = tiers_path(patch_dir)
    if not path.exists():
        return None
    return TierSnapshot.model_validate_json(path.read_text())


PatchWindow = tuple[Path, int, int | None]


def latest_patch_window(kb: KBStore) -> PatchWindow:
    """The newest analyzed patch's directory, its time, and the previous one's."""
    candidates = []
    for patch_json in (kb.root / "patches").glob("*/patch.json"):
        if (patch_json.parent / "analysis.json").exists():
            date = Patch.model_validate_json(patch_json.read_bytes()).date
            candidates.append((date, patch_json.parent))
    if not candidates:
        raise ValueError("no analyzed patch to refresh")
    candidates.sort(key=lambda c: (c[0], c[1].name))
    latest, patch_dir = candidates[-1]
    prev_unix = int(candidates[-2][0].timestamp()) if len(candidates) > 1 else None
    return patch_dir, int(latest.timestamp()), prev_unix


def refresh_latest(kb: KBStore, api, *, window: PatchWindow | None = None) -> Path:
    patch_dir, patch_unix, prev_unix = window or latest_patch_window(kb)
    snapshot = build_snapshot(api, patch_unix, prev_unix)
    path = tiers_path(patch_dir)
    path.write_text(snapshot.model_dump_json(indent=1))
    return path


def sync_kb_tiers(kb: KBStore, snapshot: dict) -> None:
    """Start each analysis from measured tiers, so a past guess can't compound."""
    if not snapshot or not kb.heroes_path.exists():
        return
    rows = [
        {"hero_id": name, "wins": s["win_rate"] * s["matches"], "matches": s["matches"]}
        for name, s in snapshot.items()
    ]
    measured, _ = measure(rows)
    if not measured:
        return
    heroes = kb.load_heroes()
    for name, m in measured.items():
        if name in heroes:
            heroes[name].tier = m.tier
    kb.save_heroes(heroes)
