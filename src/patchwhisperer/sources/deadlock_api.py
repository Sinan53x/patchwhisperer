import json
import time
from pathlib import Path

import httpx
from pydantic import BaseModel

from patchwhisperer.analysis.tiers import ranked_snapshot

BASE = "https://api.deadlock-api.com"
CACHE_DIR = Path.home() / ".cache" / "patchwhisperer"


class ItemUsage(BaseModel):
    item: str
    share: float
    win_rate: float
    avg_buy_min: float
    slot: str | None = None
    tier: int | None = None


class Counters(BaseModel):
    beats: list[tuple[str, float, int]] = []
    loses_to: list[tuple[str, float, int]] = []


def _params(**params) -> dict:
    return {k: v for k, v in params.items() if v is not None}


class DeadlockAPI:
    def __init__(self, client: httpx.Client | None = None) -> None:
        self._own = client is None
        self.client = client or httpx.Client(timeout=60)

    def close(self) -> None:
        if self._own:
            self.client.close()

    def _get(self, path: str, **params) -> list | dict:
        r = self.client.get(f"{BASE}{path}", params=params or None)
        r.raise_for_status()
        return r.json()

    def heroes(self) -> list[dict]:
        return self._get("/v1/assets/heroes", only_active="true")

    def ranks(self) -> list[dict]:
        return self._get("/v1/assets/ranks")

    def all_heroes(self) -> list[dict]:
        return self._get("/v1/assets/heroes")

    def hero_abilities(self, hero_id: int) -> list[dict]:
        return self._get(f"/v1/assets/items/by-hero-id/{hero_id}")

    def items(self, type: str = "upgrade") -> list[dict]:
        return self._get("/v1/assets/items", type=type)

    def hero_stats(
        self,
        min_unix: int,
        max_unix: int | None = None,
        min_average_badge: int | None = None,
        match_mode: str | None = None,
        max_average_badge: int | None = None,
        bucket: str | None = None,
        min_hero_matches: int | None = None,
        min_hero_matches_total: int | None = None,
        hero_matches_total_buckets: str | None = None,
    ) -> list[dict]:
        """Per-hero player-slot aggregates. `bucket="avg_badge"` splits rows by the
        match's average badge (rank tier * 10 + subtier). `hero_matches_total_buckets`
        (e.g. "1,25,100") splits rows by each player's lifetime games on the hero,
        each row's `bucket` being the lower bound."""
        params = _params(
            min_unix_timestamp=min_unix,
            max_unix_timestamp=max_unix,
            min_average_badge=min_average_badge,
            max_average_badge=max_average_badge,
            match_mode=match_mode,
            bucket=bucket,
            min_hero_matches=min_hero_matches,
            min_hero_matches_total=min_hero_matches_total,
            hero_matches_total_buckets=hero_matches_total_buckets,
        )
        return self._get("/v1/analytics/hero-stats", **params)

    def hero_ban_stats(
        self,
        min_unix: int,
        max_unix: int | None = None,
        min_average_badge: int | None = None,
        max_average_badge: int | None = None,
        match_mode: str | None = None,
    ) -> list[dict]:
        """Rows of {hero_id, bucket, bans, matches}; `matches` counts games with ban
        data, so a hero's ban rate is bans / matches."""
        params = _params(
            min_unix_timestamp=min_unix,
            max_unix_timestamp=max_unix,
            min_average_badge=min_average_badge,
            max_average_badge=max_average_badge,
            match_mode=match_mode,
        )
        data = self._get("/v1/analytics/hero-ban-stats", **params)
        return data if isinstance(data, list) else []

    def item_wpa(self, min_unix: int, bucket: str | None = None) -> list[dict]:
        """Win probability added per item, in points: how much more often teams
        won than with the same tier's other items in the same situation.
        `bucket="hero"` splits by buyer, each row's `bucket` being the hero id."""
        params = _params(min_unix_timestamp=min_unix, bucket=bucket)
        return self._get("/v1/analytics/item-wpa-stats", **params)

    def snapshot(self, days: int = 14, min_average_badge: int = 100) -> dict[str, dict]:
        return ranked_snapshot(
            self,
            min_unix=int(time.time()) - days * 86400,
            min_badge=min_average_badge,
        )

    def hero_build_stats(self, hero_id: int) -> list[dict]:
        # NOTE: returns per-build aggregates (hero_build_id, wins, losses,
        # matches, players), not per-item rows. Best-effort: sorted by matches.
        data = self._get(f"/v1/analytics/hero-build-stats/{hero_id}")
        if isinstance(data, list):
            return sorted(data, key=lambda b: b.get("matches", 0), reverse=True)
        return [data]

    # -- analytics with daily disk cache ---------------------------------

    def _get_cached(self, cache_key: str, path: str, **params):
        cache_file = CACHE_DIR / f"{cache_key}-{time.strftime('%Y%m%d')}.json"
        if cache_file.exists():
            return json.loads(cache_file.read_text())
        data = self._get(path, **params)
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(data))
        return data

    def hero_match_counts(self, *, min_unix: int, min_badge: int = 100) -> dict[int, int]:
        rows = self.hero_stats(min_unix=min_unix, min_average_badge=min_badge)
        return {row["hero_id"]: row["matches"] for row in rows}

    def hero_item_usage(
        self,
        hero_id: int,
        index,
        *,
        days: int = 30,
        min_badge: int = 100,
        top: int = 15,
        min_unix: int | None = None,
        match_counts: dict[int, int] | None = None,
    ) -> list[ItemUsage]:
        if min_unix is None:
            min_unix = int(time.time()) - days * 86400
        rows = self._get_cached(
            f"item-stats-{hero_id}-{days}d-{min_badge}",
            "/v1/analytics/item-stats",
            hero_id=hero_id,
            min_unix_timestamp=min_unix,
            min_average_badge=min_badge,
        )
        if match_counts is None:
            match_counts = self.hero_match_counts(min_unix=min_unix, min_badge=min_badge)
        hero_matches = match_counts.get(hero_id, 0)
        item_by_id = {it["id"]: it for it in index.items}
        out = []
        for r in rows:
            it = item_by_id.get(r["item_id"])
            if it is None or not hero_matches:
                continue
            out.append(
                ItemUsage(
                    item=it["name"],
                    share=r["matches"] / hero_matches,
                    win_rate=r["wins"] / r["matches"] if r["matches"] else 0.0,
                    avg_buy_min=(r.get("avg_buy_time_s") or 0) / 60,
                    slot=it.get("item_slot_type"),
                    tier=it.get("item_tier"),
                )
            )
        out.sort(key=lambda u: -u.share)
        return out[:top]

    def hero_counters(
        self, *, days: int = 30, min_badge: int = 100, min_matches: int = 150
    ) -> dict[int, Counters]:
        rows = self._get_cached(
            f"counter-stats-{days}d",
            "/v1/analytics/hero-counter-stats",
            min_unix_timestamp=int(time.time()) - days * 86400,
            min_average_badge=min_badge,
        )
        name_by_id = {h["id"]: h["name"] for h in self.heroes()}
        by_hero: dict[int, list[tuple[str, float, int]]] = {}
        for r in rows:
            n = r.get("matches_played") or r.get("matches") or 0
            if n < min_matches:
                continue
            wr = r["wins"] / n if n else 0.0
            enemy = name_by_id.get(r["enemy_hero_id"])
            if enemy:
                by_hero.setdefault(r["hero_id"], []).append((enemy, wr, n))
        out = {}
        for hid, pairs in by_hero.items():
            pairs.sort(key=lambda p: -p[1])
            out[hid] = Counters(beats=pairs[:5], loses_to=pairs[-5:][::-1])
        return out
