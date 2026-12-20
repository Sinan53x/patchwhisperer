# Task: item analysis

Patch: Street Brawl Hotfix - 12-19-2026 (2026-12-20)

## Reader corrections (authoritative, overrides the knowledge base)

# Reader corrections

Human-authored facts and judgments that override model output. Injected verbatim into
the KB enrichment and the per-hero analysis stage. Keep entries short; date them.

## 2026-09-19

- Infernus: not a pure gun hero. Roughly 50/50 between a gun build (burn synergy) and
  "Dashfernus", a full-spirit dash/mobility build. Both are mainstream, not niche.
- Vindicta: S tier is doubtful. Flyers got hurt this patch: Silver's Weighted Bola now
  grounds/interrupts flyers, and slows now affect air drag. Cross-hero effects like this
  (a buffed anti-air tool on a strong hero) must count against flyers.
- Calico: likely benefits from the tempo meta; re-evaluate upward.
- Haze: rated too high. The Fixation buff is good but T4 gun items are still weak, so
  gun carries that depend on them do not scale as the tier suggests. Compare against
  Venator, who is probably the better pick in that slot.
- General: reason about builds (which items, gun vs spirit, and how popular each build
  actually is) and about how heroes affect each other given who is strong right now,
  not just about a hero's own numbers.

## 2026-09-23

- Haze: not inherently a side-lane farming gun carry. That is how she is played in the
  current patch, but historically she often plays as a roamer/ganker (Smoke Bomb picks,
  Fixation on isolated targets). Her playstyle swings with balance and meta, so frame the
  farm-carry role as meta-dependent, not as her identity.
- Counter items: note the main counter items per archetype where relevant (e.g. Plated
  Armor vs gun carries, Phantom Strike vs flyers/mobile heroes), but remember counters
  have counters (e.g. Armor Piercing Rounds vs Plated Armor). Mention the key ones; do
  not try to list every counter item for every hero.

## 2026-11-03

- The Broker is gone from the game. It was a limited-time feature of City Never Sleeps.
  Never mention it, its 30-minute spawn or its shop as a current mechanic. Corrupted
  items came from the Broker and no longer exist, so never suggest them.
- Apollo (10-30): Riposte's Pommel Hit went from a stun to an immobilize and parry
  disable. That is a rework and a real loss, since it can no longer interrupt channels.
- General: crowd control changing type is never a plain buff, even when its duration rises.

## 2026-11-04

- Steam Vents still grant invisibility. Halloween only added +150% stamina regen on top.
  Never say they lost invisibility.
- General: an added effect is not a replacement. Say something was removed only when the
  notes say so.
- Lines under a "Street Brawl" header apply only to that mode. Never present them as
  main-game changes.
- Tiers come from measured match data, not from the notes. A heavily nerfed hero can still
  be the strongest hero: Baba took big nerfs on 10-30 and still has the top win rate.

## 2026-11-05: Minor Update 11-04 fact-check

- Apollo's Riposte stopped interrupting channels on 10-30. The 11-04 notes do not touch channels.
- Measured counter data, 30 days at Ascendant and up: Holliday, Ivy, Yamato and Vyper all win their Mo & Krill matchup. Billy loses to Mo & Krill.
- Healbane's 72% is its 4-stack value, not a cap.
- Sand Blast T2 going to -28% is a small buff on both axes. The parser's direction tag is a guess, not a note from Valve.
- Celeste's Radiant Daggers range bonus moved to T2, so 30m is still reachable with that upgrade.


## Systems analysis of this patch (already done)

{
 "systems_changed": [],
 "tempo_shift": {
  "direction": "neutral",
  "confidence": 0.9,
  "why": "no systems changes — the General/systems sections are empty; this is a Street Brawl hotfix whose item and hero lines apply only to that mode, so main-game soul income, objectives and fight locations are untouched."
 },
 "archetype_effects": [],
 "intent_read": "Valve is doing mode-local cleanup in Street Brawl (nine items, eight heroes) rather than reshaping the main game. No economy, objective, respawn or movement lever moved, so the 11-30 tempo thesis — early kills and Rift pressure over late scaling — stands unchanged."
}

## Item changes in this patch (grouped by item)

Seraphim Wings:
  - [rework] Seraphim Wings: No longer grants damage reduction while in the air
Celestial Blessing:
  - [nerf] Celestial Blessing: Cooldown increased from 30s to 40s
  - [buff] Celestial Blessing: Enhanced cooldown reduction reduced from -20s to -10s
Haunting Shot:
  - [nerf] Haunting Shot: Cooldown increased from 2.5s to 3s
Shadow Strike:
  - [fix] Shadow Strike: Fixed spirit resist reduction not applying at all
  - [rework] Shadow Strike: Now applies on melee abilities
  - [rework] Shadow Strike: Now always empowers the next melee attack to deal the bonus, rather than only within the invisibility period
Electric Slippers:
  - [rework] Electric Slippers: Can now slide uphill
Cursed Relic:
  - [buff] Cursed Relic: Enhanced changed from +0.25s duration and -40s cooldown to +0.75s duration and -20s cooldown
Rescue Beam:
  - [nerf] Rescue Beam: Enhanced changed from -45s cooldown and +15% healing to +30% max health healing
Disarming Hex:
  - [buff] Disarming Hex: Enhanced changed from -8s cooldown and -7% bullet resist to -15% bullet resist and +2s duration
Echo Shard:
  - [buff] Echo Shard: Enhanced version also reduces the additional imbued ability cooldown by -50%

## Knowledge base: the changed items (who buys them and why)

Celestial Blessing: (not in KB yet)
Cursed Relic:
  name: Cursed Relic
  role: debuff spirit item
  bought_by: []
  slot: Spirit
  tier: 3
  notes: "07-28: lost innate -14% damage output, now applies -25% for 3.25s \u2014\
    \ the CC/debuff-slop role creators call 'Curse'."

Disarming Hex: (not in KB yet)
Echo Shard:
  name: Echo Shard
  role: ability reset item
  bought_by:
  - Bebop
  - Billy
  - Calico
  - Celeste
  - Graves
  - Haze
  - Ivy
  - Mina
  - Mirage
  - Paradox
  - Pocket
  - Sinclair
  - The Doorman
  - Victor
  - Viscous
  - Yamato
  slot: Spirit
  tier: 4
  notes: '10-30: post-cast 0.5->0.2s. Only matters where the doubled ability is the
    finisher (Graves'' summon/cooldown cluster); it does not revive lines that already
    fell out of usage.'

Electric Slippers: (not in KB yet)
Haunting Shot: (not in KB yet)
Rescue Beam: (not in KB yet)
Seraphim Wings: (not in KB yet)
Shadow Strike: (not in KB yet)

## Knowledge base: heroes whose core_items or build_variants include a changed item

Graves:
  name: Graves
  role: gun carry/summoner split pusher
  archetypes:
  - gun carry
  - split pusher
  - late scaler
  tier: S
  trend: falling
  why: "Best gun-summoner split pusher whose income from post-10m trooper siege and\
    \ the 40% nearby objective share still pays her solo Walker, but both objective\
    \ stalling levers are gone \u2014 a flat 6.5s Rejuvenator and no trailing-team\
    \ Rift resists let an ahead team close out her ~25-minute window. Capped by the\
    \ 5% slower cycle rate, 6.5m move speed and a respawn tax that starts at 0% net\
    \ worth lead."
  core_items:
  - Restorative Shot
  - Mystic Shot
  - Extra Spirit
  - Arcane Surge
  - Improved Spirit
  - Heroic Aura
  - Toxic Bullets
  - Superior Duration
  - Echo Shard
  build_variants:
  - Summoner/cooldown spirit
  - On-hit gun
  enabled_by:
  - Jar of Dead buffs
  - health/boon buffs (33->35)
  - stall supports (Kelvin, Ivy)
  - late-game scaling
  - +5% bullet damage growth per boon (she is not on the exclusion list)
  countered_by:
  - mobile assassins (Holliday, Lash, Yamato, Mina, Calico, Drifter)
  - dive
  - out-scaling gun carries (Haze, Silver, Wraith, Warden)
  - slows
  - anti-gun-carry defences (Bullet Resilience 30->35%, Return Fire's now-visible
    10% bullet resist)
  - Barrel Mimics (crate chains while low HP)
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-30: no direct change; the lead-scaled crystal delay and the trailing\
    \ team's Rift resists are both deleted, so a ~25-minute split-push comp loses\
    \ both ways of buying time against an ahead Mid-Boss. Snapshot 57% still conflicts\
    \ with the KB's 48.5%/21% \u2014 recheck before re-tiering.\n\n11-29: no direct\
    \ change; not on the base gun exclusion list (+4%), and the 25->40% nearby objective\
    \ share plus trooper siege pay her solo split push directly, partly refunding\
    \ the 11-26 ghoul -25% objective damage. The respawn ramp now starting at 0% net\
    \ worth lead charges the richest carry on the winning team the longest timer,\
    \ and none of her mobile-assassin counters were weakened.\n\n11-26: 5% slower\
    \ cycle rate, move speed 6.7->6.5m, ghouls -25% damage to objectives, Split Shot\
    \ multi-hero bonus now actually applies; trap-clearing into Venator is dead (traps\
    \ immune to weapon damage before arming), and the snapshot's 57.5% WR still conflicts\
    \ with the KB's 48.5%/21%."
  builds:
  - name: Summoner/cooldown spirit
    damage: spirit
    core_items:
    - Extra Spirit
    - Arcane Surge
    - Improved Spirit
    - Echo Shard
    - Superior Duration
    popularity: primary
    notes: Cooldown/duration stack (Echo Shard + Superior Duration + Arcane Surge)
      to spam Jar of Dead summons and Grasping Hands; the most-bought cluster and
      why she is not a pure gun hero.
  - name: On-hit gun
    damage: gun
    core_items:
    - Restorative Shot
    - Mystic Shot
    - Heroic Aura
    - Toxic Bullets
    popularity: secondary
    notes: Lane-sustain into sustained on-hit; Heroic Aura's fire-rate aura plus Toxic
      Bullets vs tanks, but she lacks the scaling to out-carry a real gun carry.
  matchups:
    beats:
    - Venator
    - Shiv
    - Paradox
    loses_to:
    - Bebop
    - Drifter
    - Haze
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    61%, Shiv 52%, Paradox 51%. Worst: Bebop 45%, Drifter 46%, Haze 47%, Lash 49%.'
  confidence: 0.6
  released_on: null
  provisional: false


## What to do

For each changed item, decide the net direction and magnitude, then trace the consequence to heroes: who has it as a core slot, who used it situationally, and who might now pick it up. Note build-path changes (component changes, slot moves, what it now competes with). Think about the systems context: an item that was good because of the old economy may be worse even if its numbers went up, and vice versa.

Group multiple lines for the same item into one entry. Skip pure bug fixes unless the fix meaningfully changes an interaction (then say which heroes it affects).

Magnitude guide: minor = tuning that will not change who buys it; moderate = changes timing or priority in builds; major = adds or removes the item from core builds, or changes what it does.

## Change rows

`rows` is a list of scannable one-line changes for a phone screen. Give rows for **every item**.

- `label`: 1-3 plain words naming what changed ("Channel time", "T3", "New interrupts", "Teamplay").
- Prefer `old` + `new` when the note gives before/after values; otherwise `text` of at most 8 words. Never both.
- `effect`: judged for the player who buys this item: "good", "bad", or "neutral". A longer channel time is bad.
- `ability`: the exact ability name when the change applies to one.
- Merge lines that say the same thing. Keep every gameplay-relevant change. Never add anything not in the notes; every number in a row must come from the notes verbatim.

Example (Mirage's Traveler):

```json
{"label": "Channel time", "old": "2s", "new": "3s", "effect": "bad", "ability": "Traveler"}
{"label": "T3", "old": "-90s cooldown", "new": "Damage can't interrupt it", "effect": "good", "ability": "Traveler"}
{"label": "Base ability", "text": "Now includes a barrier (no scaling)", "effect": "good", "ability": "Traveler"}
```

## Output schema

{
  "items": [
    {
      "item": "canonical item name",
      "direction": "buff|nerf|rework|neutral",
      "magnitude": "minor|moderate|major",
      "summary": "1-2 sentences of consequence, not restatement",
      "affected_heroes": [
        {"hero": "hero name", "relationship": "core|situational|new_option", "effect": "up|down|neutral", "why": "1 sentence"}
      ],
      "build_shift": "optional 1 sentence on component/slot/competition changes, or empty string",
      "rows": [{"label": "1-3 words", "old": "before", "new": "after", "effect": "good|bad|neutral", "ability": "optional exact name"}]
    }
  ],
  "notable_item_stories": ["0-3 one-sentence cross-item stories, e.g. 'invisibility items were buffed together, expect Shadow Weave on more gun carries'"]
}
