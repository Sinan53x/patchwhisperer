# Task: update the knowledge base after this patch

Patch: {{patch_title}} ({{patch_date}})

## Synthesis

{{stage4_json}}

## Original systems notes (authoritative for rule changes and numbers)

{{notes}}

## Hero analysis (movers only)

{{stage3_movers_json}}

## Item analysis

{{stage2_json}}

## Current meta.md

{{meta_md}}

## Current item entries (changed items only; may be empty for items not yet in the KB)

{{items_kb}}

## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary. Copy the numbers you keep exactly, with their units.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: {{patch_title}} ({{patch_date}})`
   - `## Thesis` — 2-4 sentences on when and how games are won. Carry forward a strategic conclusion only while its supporting mechanics or measured results still hold. Keep tactical inferences separate from rule changes. Omit creator opinions and attributions. When a change is partially reverted, update only the affected mechanic.
   - Keep a time-limited event out of the thesis. Give it one bullet under Economy and systems with its start and expected end, and one under Watchlist to confirm when it ends.
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "{{patch_title}}: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
