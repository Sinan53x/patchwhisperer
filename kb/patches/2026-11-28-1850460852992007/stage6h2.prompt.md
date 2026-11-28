# Task: update hero knowledge-base entries after this patch

Patch: Minor Update - 11-27-2026 (2026-11-28)

## Synthesis

{
 "patch_size": "hotfix",
 "size_why": "Ten lines, all of them hero-kit edits on two heroes (Apollo, Baba) — no systems, no items, no map. The label undersells it only because Baba was already S-tier and her main poke got roughly 50% stronger.",
 "headline": "Baba, already the best frontline in the game, got her poke and her heavy melee buffed; Apollo's parry now punishes melee hits.",
 "meta_thesis": {
  "previous": "Whoever opens the fight wins: damage amps feed every damage type, base HP fell 8%, anti-burst and anti-CC cooldowns went up, catch-up gold is thinner, and the six dedicated gun carries lost per-boon growth.",
  "new": "Structurally unchanged — the 11-26 burst-favored, thin-catch-up tempo still stands untested. The only movement is at the edges: the S-tier resist-wall frontline now also deals damage, and the melee bruiser archetype 11-26 promoted picks up a new tax in Apollo's Riposte.",
  "relationship": "continuation",
  "why": "No soul income, objective, respawn, movement or jungle line moved, so nothing re-prices tempo. Baba's Threadsap 12->18 and Granny Long Legs 0.6->0.9 scaling, plus Riposte's melee proc, are kit-level edits inside the existing meta."
 },
 "winners": [
  {
   "hero": "Baba",
   "why": "Threadsap 12+0.26 -> 18+0.3 per bullet on a 28->26s cooldown is roughly 50% more poke, and Granny Long Legs spirit scaling 0.6->0.9 turns her heavy melee into a damage source — the 11-26 resist-wall nerfs get repaid in output.",
   "indirect": false
  },
  {
   "hero": "Apollo",
   "why": "Riposte procs on melee hits again, on a 22->20s cooldown with a +1->+1.25s T2 debuff, so the parry is now a lane tool against bruisers, not just an ability-burst deflect.",
   "indirect": false
  }
 ],
 "losers": [
  {
   "hero": "Drifter",
   "why": "His melee-heavy brawl is exactly what the new Riposte trigger punishes, and he currently wins the Apollo lane 59% — that edge is the one being trimmed.",
   "indirect": true
  },
  {
   "hero": "Abrams",
   "why": "Melee brawl into a 20s-cooldown Riposte that now fires on melee hits, in a lane Apollo already wins 51%.",
   "indirect": true
  },
  {
   "hero": "Paradox",
   "why": "Baba is her worst lane at 38% and just got Threadsap damage, cooldown and Granny Long Legs scaling — the D-tier hole gets deeper.",
   "indirect": true
  },
  {
   "hero": "Billy",
   "why": "Close-range melee brawl (Spirit Snatch, Close Quarters) now eats a parry proc it could previously ignore.",
   "indirect": true
  },
  {
   "hero": "Lady Geist",
   "why": "Still S at 56%, but both Baba (a near-even lane) and Apollo (a 63% win for her) got buffed — two of her wins got harder in the same patch.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The Riposte melee proc is an anti-bruiser change disguised as an Apollo buff — it taxes the entire heavy-melee archetype that 11-26 deliberately promoted.",
   "why": "11-26 made Melee Resist count boon bullet resist and let heavy melee resolve while immobilized; one patch later the parry hero gets a melee trigger back, which hits Drifter, Abrams, Billy, Silver, Shiv and Calico at once.",
   "confidence": 0.65
  },
  {
   "claim": "Baba's buff is compensation, not a new direction — she was S-tier before the 11-26 resist-wall trims and is S-tier after, now with damage on top.",
   "why": "Threadsap 12->18 base is a ~50% jump on the per-bullet number, and base bullet resist -7% -> -4% gives back survivability she lost; the net is a stronger version of the same hero.",
   "confidence": 0.6
  },
  {
   "claim": "Granny Long Legs 0.6->0.9 spirit scaling quietly re-opens the Tough Crate route for Baba.",
   "why": "Crates are Heavy Melee only and pay ~12% less since 11-26; a heavy melee that now scales 50% harder on spirit makes the crate-and-hub route worth running again on a hero who already builds spirit.",
   "confidence": 0.5
  },
  {
   "claim": "This patch has almost no indirect winners — it is a two-hero edit, so any tier movement beyond Baba and Apollo is noise.",
   "why": "Zero item and zero system lines means no archetype gets re-priced; the only cross-hero effect is Riposte's melee proc, and it is purely negative for melee bruisers.",
   "confidence": 0.7
  }
 ],
 "uncertainties": [
  "Whether Riposte's melee proc actually moves win rates: it is a parry window, so the value depends on bruisers walking into it rather than on the trigger existing.",
  "Whether Baba's Threadsap buff changes anything measurable at all — she was already top win rate, and a hero at the ceiling often just converts a buff into ban/pick pressure.",
  "Whether the melee proc is a re-add of a trigger removed on 11-26 or a genuinely new one; the notes do not say, and it changes how much of a correction this is.",
  "Whether the 11-26 systems (thin catch-up, burst-favored amps, Haunt tax) are actually settling as intended — this patch gives no new evidence either way."
 ],
 "what_to_watch": [
  "Apollo's win rate specifically into Drifter, Abrams and Billy in the first week — that is the clean test of the melee proc.",
  "Baba's win rate and pick rate: if she climbs off an already-top number, the Threadsap buff was too much.",
  "Whether melee bruisers start itemizing around parry windows (baiting Riposte before committing) or just stop picking into Apollo.",
  "Whether Baba players shift item priority toward spirit and cooldown (Compress Cooldown, Superior Cooldown) to exploit both buffed abilities.",
  "Any sign that Valve is holding systems changes back for a larger patch — two consecutive hero-only updates suggests a bigger swing is queued."
 ],
 "biggest_changes": [
  {
   "kind": "hero",
   "subject": "Baba",
   "title": "Baba's main poke hits about 50% harder",
   "why": "Threadsap goes from 12+0.26 to 18+0.3 damage per bullet on a 28->26s cooldown.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Apollo",
   "title": "Riposte now procs when you melee Apollo",
   "why": "The parry triggers on melee hits, so bruisers can no longer brawl him for free.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Baba",
   "title": "Granny Long Legs heavy melee scales 0.6 to 0.9",
   "why": "Spirit scaling up 50% with a 32->30s cooldown makes her heavy melee a real damage and crate tool.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Apollo",
   "title": "Riposte cooldown down to 20 seconds",
   "why": "22->20s with a +1->+1.25s T2 debuff means the parry is up for nearly every bruiser engage.",
   "effect": "up"
  }
 ]
}

## Item analysis

{
 "items": [],
 "notable_item_stories": []
}

## Hero analysis (this batch only)

[
 {
  "hero": "Baba",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.7,
  "direct_reasons": [
   "Threadsap damage per bullet 12+0.26 \u2192 18+0.3 and cooldown 28\u219226s \u2014 her main poke hits roughly 50% harder and comes up faster.",
   "Granny Long Legs heavy melee spirit scaling 0.6\u21920.9 with 0.1s faster playout and 32\u219230s cooldown \u2014 the crate-clear/hub-fight tool is now a real damage source.",
   "Base bullet resistance -7% \u2192 -4% and Feed The Birds T1 +4m \u2192 +5m cast range."
  ],
  "indirect_reasons": [],
  "build_changes": [
   "Cooldown caster line (Compress Cooldown, Superior Cooldown, Rapid Recharge) pays more now \u2014 both Threadsap and Granny Long Legs cycle faster.",
   "Granny Long Legs heavy melee is worth leaning on for Tough Crates and grouped hub fights, not just utility."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Threadsap hits ~50% harder and Granny Long Legs scales 0.6\u21920.9 \u2014 the resist-wall nerfs get repaid in damage.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bullet resist",
    "old": "-7%",
    "new": "-4%",
    "text": null,
    "effect": "good",
    "ability": null
   },
   {
    "label": "Cooldown",
    "old": "28s",
    "new": "26s",
    "text": null,
    "effect": "good",
    "ability": "Threadsap"
   },
   {
    "label": "Damage per bullet",
    "old": "12 + 0.26",
    "new": "18 + 0.3",
    "text": null,
    "effect": "good",
    "ability": "Threadsap"
   },
   {
    "label": "Cooldown",
    "old": "32s",
    "new": "30s",
    "text": null,
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Heavy melee",
    "old": null,
    "new": null,
    "text": "0.1s faster to play out",
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Heavy melee scaling",
    "old": "0.6",
    "new": "0.9",
    "text": null,
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "T1",
    "old": "+4m cast range",
    "new": "+5m cast range",
    "text": null,
    "effect": "good",
    "ability": "Feed The Birds"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Violet",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Baba \u2014 a frontline HP stack her DoT can't chew (KB countered_by) \u2014 got Threadsap damage and Granny Long Legs scaling buffs, worsening a matchup already against her."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing for Violet, but the frontline she already struggles to burn (Baba) got a damage buff.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

Baba:
  name: Baba
  role: bulky spirit bruiser-caster
  archetypes:
  - spirit carry
  - tank/frontline
  - lane bully
  - initiator
  tier: S
  trend: falling
  why: Grounded regen bruiser whose resist wall (spirit resist scaling 0.05->0.02)
    and Threadsap window (16s->10s) were cut for the third patch running; Feed The
    Birds 450->650 and 18->20m is the offset, but the pigeon is now blocked by invulnerable/unstoppable
    targets and getting parried stuns her.
  core_items:
  - Extra Charge
  - Extra Regen
  - Mystic Regeneration
  - Spirit Strike
  - Spirit Resilience
  - Torment Pulse
  - Compress Cooldown
  - Spirit Snatch
  - Duration Extender
  - Superior Cooldown
  build_variants:
  - Spirit regen bruiser
  - Cooldown caster
  enabled_by:
  - "Tough Crates need heavy melee and Haunts group-and-sustain-check \u2014 Baba\
    \ clears both with Granny Long Legs melee plus a regen stack"
  - Forced, telegraphed hub fights at Sunken Plaza and Bell Tower reward her AoE hex
    and silence on grouped enemies
  - Global slows -20% / air drag 35% favor grounded bruisers over flyers
  - Heavy-Melee Cauldrons and Healing Snacks 10->14%
  countered_by:
  - 'Anti-heal vs her regen wall: Healbane (now stacking), Decay -55%, Toxic Bullets
    40%'
  - Random brew order + 1.5s cycle removes on-demand silence/barrier
  - 'Sustain supports that neutralize her grind: Kelvin, Dynamo, Paige'
  - 'Channel interrupts/silence on her ult: Knockdown, Cursed Relic, Silencer'
  - 'Burst/mobile gun pressure she can''t out-poke: Holliday, Wraith; Plated Armor
    and Bullet Resilience vs her gun damage'
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: spirit resist scaling 0.05->0.02, move speed 6.5->6.4m, Threadsap\
    \ 16->10s (T2 +8->+6s) but 8->12 damage per bullet; Granny Long Legs now stuns\
    \ her when parried and heavy melee no longer hits through walls; Feed The Birds\
    \ 450->650 max damage, 18->20m, time-to-max 3.5->4s and blocked by invulnerable/unstoppable\
    \ targets. Kelvin and Holliday nerfs offset \u2014 held S, trend falling.\n\n\
    11-04 Minor: S held (measured). Spirit Resistance scaling 0.7->0.5, melee damage\
    \ -10% per boon, Granny Long Legs melee/debuff resist 30->25%, Baba's Brew cooldown\
    \ 27->28s, cycle 1.5->1.6s and burn scaling 0.15->0.13 \u2014 the resist wall\
    \ and crate-clear both thinner.\n\n10-30 Halloween + Gameplay Update: C -> D.\
    \ Baba's Brew order is random each cast on a 1->1.5s cycle (silence 3->2.75s),\
    \ spirit-resist scaling 0.1->0.07, Threadsap 22->16s and cleanse now wipes stolen\
    \ spirit, Granny heavy-melee slow 4->2s; Radiant Regeneration (94% buy) and Healing\
    \ Booster both gutted into an anti-heal patch. Offsets: Heavy-Melee Cauldrons,\
    \ Healing Snacks 10->14%."
  builds:
  - name: Cooldown caster
    damage: spirit
    core_items:
    - Compress Cooldown
    - Spirit Snatch
    - Duration Extender
    - Superior Cooldown
    - Rapid Recharge
    - Spirit Resilience
    popularity: primary
    notes: "The regen shell is gone \u2014 Radiant Regeneration and Healing Booster\
      \ were both gutted \u2014 so the cooldown/duration line is the build now. Brew\
      \ order is random each cast on a 1->1.5s cycle: hold the cast until the needed\
      \ brew cycles in rather than opening fights blind."
  - name: Spirit bruiser
    damage: spirit
    core_items:
    - Extra Charge
    - Extra Regen
    - Mystic Regeneration
    - Spirit Strike
    - Torment Pulse
    - Spirit Resilience
    popularity: secondary
    notes: HP/regen filler to out-sustain Haunt chip and hub fights; Torment Pulse
      18->22% melee resist is the only sustain gain, and anti-heal stacking (Decay
      -55%, Healbane) now cuts straight through it.
  matchups:
    beats:
    - Paradox
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    62%. Worst: Lady Geist 50%.'
  confidence: 0.55
  released_on: '2026-10-06'
  provisional: false
Violet:
  name: Violet
  role: spirit zone-control caster
  archetypes:
  - spirit carry
  - burst caster
  - initiator
  - late scaler
  tier: D
  trend: stable
  why: Zone caster whose ult was cut on every axis at 10-30 and whose regen stack
    (Radiant Regeneration 96%, Mystic Regeneration 93%, Healing Booster 78%) now faces
    a weaker stacked anti-heal ceiling (82.2->72%), the one item-side relief her build
    needed; still 50.8% and no escape.
  core_items:
  - Extra Spirit
  - Mystic Regeneration
  - Extra Charge
  - Improved Spirit
  - Rapid Recharge
  - Superior Cooldown
  - Boundless Spirit
  - Tankbuster
  - Spirit Lifesteal
  build_variants:
  - Spirit caster (lead)
  - Anti-bruiser sustain
  - Mystic Shot poke
  enabled_by:
  - "Grouped, chasing Haunt camps \u2014 AoE spirit clear is the fastest income in\
    \ the off-lane corridor meta"
  - "Tough Crates (58 souls, guaranteed) \u2014 opened on her standard 116 heavy melee\
    \ without committing to a gun build"
  - Scheduled hub fights at Bell Tower (~280 souls, one rope, three vaults) and Sunken
    Plaza plus Buff Container rolls, where a vision-blocking silence zone decides
    the contest
  - "Superior Cooldown + Boundless Spirit \u2014 the kit is cooldown-gated and those\
    \ are the only two purchases above her baseline (52.9% / 54.4%)"
  - "Tankbuster \u2014 the meta's frontline density (Rat King, Mo & Krill, Victor,\
    \ Shiv, Silver) makes %-HP spirit damage her best mid-game slot"
  countered_by:
  - "Dive assassins (Lash, Holliday, Calico, Yamato) \u2014 no dash, 710 HP, no escape\
    \ once the engage lands"
  - "Vindicta \u2014 39% WR, outranges the zone and flyers are the one ranged archetype\
    \ she does not beat"
  - "Frontline HP stacks (Rat King, Mo & Krill, Baba \u2014 all 41%) that walk through\
    \ the DoT"
  - "Healbane / anti-heal \u2014 Radiant Regeneration (96%), Mystic Regeneration (93%)\
    \ and Healing Booster (78%) are near-universal, so one anti-heal item taxes most\
    \ of her spend"
  - "Silence Wave / Knockdown / Disarming Hex \u2014 interrupt or cancel the Still\
    \ Life gaze"
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-04 Minor: no direct change; Healbane's stacked heal-cut ceiling 82.2->72%\
    \ is the one item-side relief for her Radiant Regeneration/Mystic Regeneration/Healing\
    \ Booster stack, while Baba's resist/melee cuts soften a listed loss and Rat King's\
    \ buffs worsen another \u2014 held B, trend falling -> stable.\n\n10-30 Halloween\
    \ + Gameplay Update: B -> C. Abstract Landscape 165->180s, 0.04->0.01 duration\
    \ scaling, ends on death, 0.5->0.75s re-apply and T3 ink destructible again; Still\
    \ Life stun 1.0->0.9s, LOS required at channel end, T1 regen only while drawing\
    \ (0.25->0.15). Spirit Lifesteal 6->8 spirit / 13->15% is the replacement sustain;\
    \ anti-heal stacking taxes the rest.\n\n7-day check-in (2026-10-23): tier B ->\
    \ C, WR 50%, PR 64% over 539876 matches. Data corrects the day-0 read: B/rising\
    \ was a tooltip judgment, so C is a correction, not a decline \u2014 46.1% WR\
    \ at 70.9% PR, and she loses to frontline brawlers rather than punishing melee.\
    \ Watch whether her WR climbs with reps; the tooltip read also claimed Seven and\
    \ the gun line as wins, but Seven is 49% over 170 and Living Ink/HVR no longer\
    \ appear in her item data at all. 10-20 Shh...: no Violet changes; her position\
    \ moves on systems (Haunt grouping, Tough Crates, hub fights) and on the dive/frontline\
    \ meta around her."
  builds:
  - name: Spirit caster (lead)
    damage: spirit
    core_items:
    - Extra Spirit
    - Mystic Regeneration
    - Extra Charge
    - Improved Spirit
    - Rapid Recharge
    - Superior Cooldown
    - Boundless Spirit
    - Spirit Lifesteal
    popularity: primary
    notes: Cooldown/regen ramp into T3-T4 spirit; Radiant Regeneration is out and
      Spirit Lifesteal (6->8 spirit, 13->15%) is the replacement sustain. Only Superior
      Cooldown (52.9%) and Boundless Spirit (54.4%) beat her 46% baseline, and both
      land after 24 min.
  - name: Anti-bruiser sustain
    damage: spirit
    core_items:
    - Extra Regen
    - Grit
    - Spirit Shielding
    - Tankbuster
    - Spirit Lifesteal
    popularity: secondary
    notes: Vitality shell plus Tankbuster (57% share, 49.7% WR, 24.4 min) to chew
      the Rat King/Mo & Krill/Victor/Shiv frontlines; Healing Booster lost Extra Regen
      and its flat regen, and the regen half dies to Healbane stacking.
  - name: Mystic Shot poke
    damage: hybrid
    core_items:
    - Mystic Shot
    - Mystic Burst
    popularity: niche
    notes: Mystic Shot (47% share, 46.9%) is the only weapon-side item left in her
      data; the Living Ink / High-Velocity Rounds gun line from the day-0 read has
      fallen out of usage entirely.
  matchups:
    beats: []
    loses_to:
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Haze 49%.'
  confidence: 0.6
  released_on: '2026-10-16'
  provisional: false


## What to do

Produce the post-patch knowledge base state for the heroes in this batch. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **hero_updates**: for each mover, the fields that changed. Allowed fields: role, archetypes, trend, why, core_items, builds (full replacement list of {name, damage, core_items, popularity, notes}), enabled_by, countered_by, notes. When an item change kills or creates a build, update `builds`, not just `notes`. Set `last_changed_patch` to "Minor Update - 11-27-2026" for heroes that had direct changes. `why` is 1-2 sentences of present-tense state ("strong because X; weak to Y"), not a changelog. `notes` may hold a short changelog line (keep the last 3 lines, newest first). Do not write `tier`, `matchups` or `matchup_notes`: they come from measured match data. Do not touch heroes not in this batch.

   For each hero, output only the fields whose value actually changes. Omit any field that stays the same — omitted fields are kept as-is in the KB. Include `builds` only if at least one build is created, killed, or its core items change; when you include it, it is a full replacement list. Include `matchups` only if a matchup changes.
2. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "hero_updates": {"Hero Name": {"trend": "falling", "why": "...", "core_items": ["..."], "last_changed_patch": "...", "notes": "..."}},
  "change_log": ["Hero Name: trend stable -> falling (Card Trick heal nerfs + Veil Walker loss)", "..."]
}
