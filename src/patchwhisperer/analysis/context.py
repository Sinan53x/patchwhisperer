import json
from collections import Counter
from datetime import UTC, date, datetime
from pathlib import Path

import yaml

from patchwhisperer.kb.schema import HeroState, PatchEvent
from patchwhisperer.kb.store import KBStore
from patchwhisperer.parse.models import Change, EntityType, Patch


def format_changes(changes: list[Change]) -> str:
    """Group change lines by entity, each line tagged with the heuristic direction."""
    by_entity: dict[str, list[Change]] = {}
    for c in changes:
        by_entity.setdefault(c.entity_name, []).append(c)
    out = []
    for name, lines in by_entity.items():
        out.append(f"{name}:")
        for c in lines:
            ability = f"{c.ability}: " if c.ability else ""
            out.append(f"  - [{c.direction.value}] {ability}{c.raw}")
    return "\n".join(out)


def format_event(event: PatchEvent | None) -> str:
    if event is None:
        return "(none)"
    lines = [f"{event.name}. {event.when}", *(f"- {r}" for r in event.rules)]
    for tier, opens in sorted(event.opens.items()):
        lines.append(f"Tier {tier} (from {opens}):")
        for it in event.items:
            if it.tier == tier:
                kind = "active" if it.active else "passive"
                limit = f" [{it.limit}]" if it.limit else ""
                lines.append(f"  - {it.name} ({it.slot}, {kind}): {it.effect}{limit}")
    return "\n".join(lines)


def system_changes(patch: Patch) -> list[Change]:
    changes = [
        c
        for c in patch.changes
        if c.section not in ("Heroes", "Items")
        and not c.mode_only
        and c.entity_type in (EntityType.system, EntityType.unknown)
    ]
    # Map lines (major content updates) come first in the stage-1 input
    return sorted(changes, key=lambda c: c.section != "Map")


def map_changes(patch: Patch) -> list[Change]:
    return [c for c in patch.changes if c.section == "Map"]


def item_changes(patch: Patch) -> list[Change]:
    return [
        c
        for c in patch.changes
        if not c.mode_only
        and (c.section == "Items" or c.entity_type == EntityType.item)
    ]


def hero_changes(patch: Patch) -> list[Change]:
    return [
        c
        for c in patch.changes
        if not c.mode_only
        and (c.section == "Heroes" or c.entity_type == EntityType.hero)
    ]


def _non_empty(model: dict) -> dict:
    return {k: v for k, v in model.items() if v not in (None, "", [], {})}


def expected_hero_names(kb: KBStore, changes: list[Change]) -> list[str]:
    """Every hero stage 3 must cover: the KB roster (in order) plus any hero
    named in the direct changes that the KB does not know yet."""
    names = list(kb.load_heroes())
    seen = set(names)
    for c in changes:
        if c.entity_name not in seen:
            seen.add(c.entity_name)
            names.append(c.entity_name)
    return names


def stage3_hero_context(
    heroes: dict[str, HeroState], names: list[str], *, compact: bool
) -> str:
    """Full batch entries plus their matchup partners in KB order."""
    batch = set(names)
    included = batch.copy()
    for name in batch:
        if hero := heroes.get(name):
            included.update(hero.matchups.beats)
            included.update(hero.matchups.loses_to)

    entries = {}
    for name, hero in heroes.items():
        if name not in included:
            continue
        if compact and name not in batch:
            # Preserve core items, counters and measured matchup evidence.
            entries[name] = hero.model_dump(exclude={"builds", "build_variants", "notes"})
        else:
            entries[name] = hero.model_dump()
    return yaml.safe_dump(entries, sort_keys=False) if entries else "(none)"


def heroes_kb(kb: KBStore) -> str:
    heroes = kb.load_heroes()
    return yaml.safe_dump(
        {k: _non_empty(v.model_dump()) for k, v in heroes.items()}, sort_keys=False
    )


def heroes_kb_subset(kb: KBStore, names: list[str]) -> str:
    heroes = kb.load_heroes()
    sub = {k: v.model_dump() for k, v in heroes.items() if k in names}
    return yaml.safe_dump(sub, sort_keys=False) if sub else "(none)"


def items_kb(kb: KBStore, names: list[str]) -> str:
    items = kb.load_items()
    out = []
    for name in names:
        if name in items:
            out.append(
                yaml.safe_dump({name: items[name].model_dump()}, sort_keys=False)
            )
        else:
            out.append(f"{name}: (not in KB yet)")
    return "\n".join(out) if out else "(none)"


def _pct(x: float) -> str:
    return f"{x * 100:.1f}"


# Optional columns, shown only when some hero carries the field; a legacy
# {win_rate, pick_rate, matches} snapshot renders exactly as before.
_EXTRA_COLUMNS = (
    ("tier", "tier", lambda s: s["tier"] + ("?" if s.get("uncertain") else "")),
    ("ci_low", "80% CI", lambda s: f"{_pct(s['ci_low'])}-{_pct(s['ci_high'])}"),
    ("presence", "presence%", lambda s: _pct(s["presence"])),
    ("primary_badge", "badge", lambda s: s["primary_badge"]),
)


def snapshot_table(snapshot: dict) -> str:
    rows = sorted(snapshot.items(), key=lambda kv: kv[1]["win_rate"], reverse=True)
    extras = [
        c for c in _EXTRA_COLUMNS if any(s.get(c[0]) is not None for _, s in rows)
    ]
    lines = [" | ".join(["hero", "WR%", "PR%", "matches", *(c[1] for c in extras)])]
    for name, s in rows:
        cells = [name, _pct(s["win_rate"]), _pct(s["pick_rate"]), str(s["matches"])]
        cells += [fmt(s) if s.get(key) is not None else "-" for key, _, fmt in extras]
        lines.append(" | ".join(cells))
    if any(c[0] == "tier" for c in extras):
        lines.append("(tier? = the measured tier is more likely wrong than right)")
    return "\n".join(lines)


def change_counts(patch: Patch) -> str:
    counts = Counter(c.section for c in patch.changes)
    parts = [f"{k} {v}" for k, v in counts.items()]
    return ", ".join(parts) + f", total {len(patch.changes)}"


def stage3_movers_json(heroes_analysis) -> str:
    movers = [
        h
        for h in heroes_analysis.heroes
        if h.direction != "neutral" or h.magnitude != "minor" or h.change_size == "major"
    ]
    return json.dumps([h.model_dump() for h in movers], indent=1)


def stage3_pool_json(heroes_analysis, pool: list[str]) -> str:
    entries = [h for h in heroes_analysis.heroes if h.hero in pool]
    return json.dumps([h.model_dump() for h in entries], indent=1)


def stage2_pool_json(item_analysis, pool: list[str]) -> str:
    entries = [
        i for i in item_analysis.items if any(a.hero in pool for a in i.affected_heroes)
    ]
    return json.dumps([i.model_dump() for i in entries], indent=1)


def heroes_kb_pool(kb: KBStore, pool: list[str]) -> str:
    return heroes_kb_subset(kb, pool)


def heroes_kb_movers(kb: KBStore, heroes_analysis) -> str:
    return heroes_kb_subset(
        kb, [h.hero for h in heroes_analysis.heroes if h.direction != "neutral"]
    )


def hero_names_affected_by_items(kb: KBStore, changed_items: list[str]) -> list[str]:
    heroes = kb.load_heroes()
    names = []
    for name, h in heroes.items():
        touched = set(h.core_items) | set(h.build_variants)
        if touched & set(changed_items):
            names.append(name)
    return names


def creator_claims(sources_dir: Path) -> dict[str, list[str]]:
    """Creator claims per hero, newest first (same format as cli.enrich)."""
    claims: dict[str, list[str]] = {}
    for f in sorted(sources_dir.glob("*.json"), reverse=True):
        d = json.loads(f.read_text())
        parts = f.stem.rsplit("-", 2)
        date_s, author = parts[1] if len(parts) > 2 else "?", parts[0]
        for c in d.get("hero_claims", []):
            line = (
                f"{date_s} {author}: tier {c.get('tier')}, "
                f"direction {c.get('direction')} — {c.get('why')}; "
                f"items: {', '.join(c.get('items') or [])}"
            )
            claims.setdefault(c.get("hero", ""), []).append(line)
    return claims


def creator_sources_since(sources_dir: Path, since: date) -> str:
    """Render kb/sources/*.json distilled sources published on/after `since`."""
    entries = []
    for f in sources_dir.glob("*.json"):
        parts = f.stem.rsplit("-", 2)
        if len(parts) < 3 or not parts[1].isdigit():
            continue
        d = datetime.strptime(parts[1], "%Y%m%d").replace(tzinfo=UTC).date()
        if d >= since:
            entries.append((d, parts[0], f))
    entries.sort(key=lambda t: t[0], reverse=True)
    out = []
    for d, author, f in entries[:6]:
        data = json.loads(f.read_text())
        lines = [f"### {author} ({d})"]
        if data.get("meta_thesis"):
            lines.append(data["meta_thesis"])
        for c in data.get("map_claims", []):
            line = f"- map/{c.get('topic', '')}: {c.get('claim', '')}"
            if c.get("numbers"):
                line += f" ({c['numbers']})"
            lines.append(line)
        pc = data.get("patch_calls") or {}
        if pc.get("size") or pc.get("headline"):
            call = f"- patch call: {pc.get('size') or '?'}"
            if pc.get("headline"):
                call += f" — {pc['headline']}"
            for key in ("winners", "losers", "non_obvious_calls"):
                if pc.get(key):
                    call += f"; {key}: {', '.join(pc[key])}"
            lines.append(call)
        for c in data.get("hero_claims", []):
            bits = [b for b in (f"tier {c.get('tier')}", c.get("direction")) if b]
            lines.append(
                f"- {c.get('hero', '?')}: {' '.join(bits)} — {c.get('why', '')}"
            )
        out.append("\n".join(lines))
    return "\n\n".join(out)


def tier_list(kb: KBStore) -> str:
    heroes = kb.load_heroes()
    return "\n".join(
        f"{h.name}: {h.tier} ({h.trend}) — {h.role}" for h in heroes.values()
    )
