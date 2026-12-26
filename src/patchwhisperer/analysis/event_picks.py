"""Which event items win most, per tier and per hero, from public match data."""

from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

from pydantic import BaseModel

from patchwhisperer.analysis.tiers import PatchWindow, latest_patch_window
from patchwhisperer.kb.schema import PatchEvent
from patchwhisperer.kb.store import KBStore, load_event

BEST = 3
SKIP = 2
MIN_PICKS = 200
SUITS_EDGE = 1.5  # points above the item's usual edge to call it a hero's own


class Pick(BaseModel):
    item: str
    # extra wins per 100 games over the average event item of the same tier
    edge: float
    suits: bool = False


class TierPicks(BaseModel):
    best: list[Pick]
    skip: list[Pick]


class EventPicks(BaseModel):
    since: datetime
    updated: datetime
    picks: int
    overall: dict[int, TierPicks]
    heroes: dict[str, dict[int, TierPicks]]


def tier_mean(rows: list[dict]) -> float:
    return sum(r["wpa"] * r["purchases"] for r in rows) / sum(r["purchases"] for r in rows)


def rank_tier(
    rows: list[dict], names: dict[int, str], usual: dict[int, float] | None = None
) -> TierPicks:
    """Event items compete only with each other, so the bar is their own average
    and not the shop items the API also compares them with. `usual` holds each
    item's edge over all heroes."""
    mean = tier_mean(rows)
    ranked = sorted(
        (r for r in rows if r["purchases"] >= MIN_PICKS), key=lambda r: -r["wpa"]
    )

    def pick(row: dict) -> Pick:
        edge = row["wpa"] - mean
        return Pick(
            item=names[row["item_id"]],
            edge=round(edge, 1),
            suits=usual is not None and edge - usual[row["item_id"]] >= SUITS_EDGE,
        )

    return TierPicks(
        best=[pick(r) for r in ranked[:BEST] if r["wpa"] > mean],
        skip=[pick(r) for r in reversed(ranked[-SKIP:]) if r["wpa_high"] < mean],
    )


def build_picks(api, event: PatchEvent, since: int) -> EventPicks | None:
    """None when no event item has been picked yet."""
    items = {it.class_name: it for it in event.items}
    ids = {
        row["id"]: items[row["class_name"]]
        for row in api.items()
        if row.get("class_name") in items
    }
    names = {id_: it.name for id_, it in ids.items()}

    def tiers(rows: list[dict]) -> dict[int, list[dict]]:
        by_tier = defaultdict(list)
        for row in rows:
            by_tier[ids[row["item_id"]].tier].append(row)
        return dict(sorted(by_tier.items()))

    def event_rows(**params) -> list[dict]:
        rows = api.item_wpa(since, **params)
        return [r for r in rows if r["item_id"] in ids and r["purchases"]]

    overall = event_rows()
    if not overall:
        return None
    usual = {
        r["item_id"]: r["wpa"] - tier_mean(rows)
        for rows in tiers(overall).values()
        for r in rows
    }
    by_hero = defaultdict(list)
    for row in event_rows(bucket="hero"):
        by_hero[row["bucket"]].append(row)
    return EventPicks(
        since=datetime.fromtimestamp(since, tz=UTC),
        updated=datetime.now(tz=UTC),
        picks=sum(r["purchases"] for r in overall),
        overall={t: rank_tier(rows, names) for t, rows in tiers(overall).items()},
        heroes={
            h["name"]: {
                t: rank_tier(rows, names, usual) for t, rows in tiers(by_hero[h["id"]]).items()
            }
            for h in api.heroes()
            if h["id"] in by_hero
        },
    )


def picks_path(patch_dir: Path) -> Path:
    return patch_dir / "event_picks.json"


def load_picks(patch_dir: Path) -> EventPicks | None:
    path = picks_path(patch_dir)
    return EventPicks.model_validate_json(path.read_text()) if path.exists() else None


def refresh_picks(
    kb: KBStore, api, *, window: PatchWindow | None = None
) -> Path | None:
    """Update the latest patch's picks. None when it has no event or no data."""
    patch_dir, since, _ = window or latest_patch_window(kb)
    event = load_event(patch_dir)
    picks = build_picks(api, event, since) if event else None
    if picks is None:
        return None
    path = picks_path(patch_dir)
    path.write_text(picks.model_dump_json(indent=1))
    return path
