# Task: fact-check hero entries against the patch notes

Patch: Street Brawl Hotfix - 12-19-2026 (2026-12-20)

A separate analyst wrote the entries below. Find mistakes by comparing each entry with its hero's note lines. The notes are the only source of truth for what changed.

## Note lines

Bebop:
  - [buff] Sticky Bomb: Bebop: Sticky Bomb - Bonus damage on hit increased from 1% to 1.3%
  - [buff] Sticky Bomb: Bebop: Sticky Bomb - Bonus damage on kill increased from 2.5% to 3.25%
The Doorman:
  - [buff] Doorway: Doorman: Doorway - Cooldown reduced from 45s to 30s
Graves:
  - [nerf] Borrowed Decree: Graves: Borrowed Decree - Ghoul health reduced from 180 (+8 per boon) to 135 (+6 per boon)
  - [nerf] Borrowed Decree: Graves: Borrowed Decree - Cooldown increased from 140s to 200s
McGinnis:
  - [neutral] Mini Turret: McGinnis: Mini Turret - Lifetime reduced from 35s to 20s
Mina:
  - [buff] Rake: Mina: Rake - Heal per kill increased from 25 to 50
  - [neutral] Nox Nostra: Mina: Nox Nostra - Starting bat count increased from 75 to 100
Paige:
  - [nerf] Bookwyrm: Paige: Bookwyrm - Radius reduced from 4m to 3m
  - [nerf] Bookwyrm: Paige: Bookwyrm - Burn duration reduced from 3s to 1.5s
Rat King:
  - [nerf] Rat Swarm: Rat King: Rat Swarm - Duration reduced from 6s to 4s
  - [nerf] Rule, Ratannia!: Rat King: Rule, Ratannia! - Cooldown increased from 180s to 200s
  - [nerf] Rule, Ratannia!: Rat King: Rule, Ratannia! - Duration reduced from 9s to 7s
Solomon:
  - [nerf] Setup Bishop: Solomon: Setup Bishop - Move cooldown increased from 3s to 5s
  - [neutral] Setup Bishop: Solomon: Setup Bishop - Tile steps reduced from 2 to 1

## Reader corrections (authoritative)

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


## Entries to check

[
 {
  "hero": "McGinnis",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Mini Turret lifetime 35s to 20s cuts turret uptime in that mode; the main game is untouched."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Street Brawl-only Mini Turret lifetime cut 35s to 20s; main-game turret zoning is untouched and she stays B-tier rising.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Turret lifetime",
    "old": "35s",
    "new": "20s",
    "text": null,
    "effect": "bad",
    "ability": "Mini Turret"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Bebop",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Sticky Bomb bonus damage on hit 1%->1.3% and on kill 2.5%->3.25% \u2014 no main-game effect."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Street Brawl-only Sticky Bomb buff; main-game Bebop unchanged \u2014 still a C-tier hook coin flip.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bonus damage on hit",
    "old": "1%",
    "new": "1.3%",
    "text": null,
    "effect": "good",
    "ability": "Sticky Bomb"
   },
   {
    "label": "Bonus damage on kill",
    "old": "2.5%",
    "new": "3.25%",
    "text": null,
    "effect": "good",
    "ability": "Sticky Bomb"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Mina",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Rake heal per kill 25->50 doubles her skirmish sustain in that mode.",
   "Street Brawl-only: Nox Nostra starting bat count 75->100 gives more opening resource."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Street Brawl-only Rake heal and bat-count buffs; main game still 44.6% D-tier.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Heal per kill",
    "old": "25",
    "new": "50",
    "text": null,
    "effect": "good",
    "ability": "Rake"
   },
   {
    "label": "Starting bats",
    "old": "75",
    "new": "100",
    "text": null,
    "effect": "good",
    "ability": "Nox Nostra"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Paige",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Bookwyrm radius 4m->3m shrinks the zone she wins lane with in that mode.",
   "Street Brawl-only: Bookwyrm burn duration 3s->1.5s halves the damage window."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Street Brawl-only Bookwyrm radius and burn cuts; main game still S-tier at 56.4%.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Radius",
    "old": "4m",
    "new": "3m",
    "text": null,
    "effect": "bad",
    "ability": "Bookwyrm"
   },
   {
    "label": "Burn duration",
    "old": "3s",
    "new": "1.5s",
    "text": null,
    "effect": "bad",
    "ability": "Bookwyrm"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "The Doorman",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Doorway cooldown 45s->30s is a 33% uptime gain on his isolate tool in that mode."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Street Brawl-only Doorway cooldown 45s->30s; main game still 45.5% D-tier.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Cooldown",
    "old": "45s",
    "new": "30s",
    "text": null,
    "effect": "good",
    "ability": "Doorway"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Graves",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.8,
  "direct_reasons": [
   "Street Brawl-only: Borrowed Decree ghoul health 180 (+8 per boon)->135 (+6 per boon) cuts summon durability.",
   "Street Brawl-only: Borrowed Decree cooldown 140s->200s slows her summon cycle."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Street Brawl-only Borrowed Decree ghoul and cooldown nerfs; main game still S-tier at 56.9%.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Ghoul health",
    "old": "180 (+8 per boon)",
    "new": "135 (+6 per boon)",
    "text": null,
    "effect": "bad",
    "ability": "Borrowed Decree"
   },
   {
    "label": "Cooldown",
    "old": "140s",
    "new": "200s",
    "text": null,
    "effect": "bad",
    "ability": "Borrowed Decree"
   }
  ],
  "change_kind": "nerf",
  "change_size": "major"
 },
 {
  "hero": "Rat King",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.88,
  "direct_reasons": [
   "All three lines are Street Brawl-only, so ranked Rat King is untouched.",
   "In that mode Rat Swarm duration 6s->4s and Rule, Ratannia! cooldown 180s->200s with duration 9s->7s cut his banner window and swarm uptime."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Street Brawl only: Rat Swarm and banner ult trimmed; ranked S-tier unchanged at 56% WR.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Swarm duration",
    "old": "6s",
    "new": "4s",
    "text": null,
    "effect": "bad",
    "ability": "Rat Swarm"
   },
   {
    "label": "Ult cooldown",
    "old": "180s",
    "new": "200s",
    "text": null,
    "effect": "bad",
    "ability": "Rule, Ratannia!"
   },
   {
    "label": "Ult duration",
    "old": "9s",
    "new": "7s",
    "text": null,
    "effect": "bad",
    "ability": "Rule, Ratannia!"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Solomon",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.88,
  "direct_reasons": [
   "Both lines are Street Brawl-only, so ranked Solomon is untouched.",
   "In that mode Setup Bishop move cooldown 3s->5s and tile steps 2->1 slow his rook repositioning."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Street Brawl only: Setup Bishop moves slower and shorter; ranked Solomon unchanged at 48.5%.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Move cooldown",
    "old": "3s",
    "new": "5s",
    "text": null,
    "effect": "bad",
    "ability": "Setup Bishop"
   },
   {
    "label": "Tile steps",
    "old": "2",
    "new": "1",
    "text": null,
    "effect": "bad",
    "ability": "Setup Bishop"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 }
]

## What counts as a mistake

- `change_kind` or `change_size` does not match the hero's own lines. They ignore items and systems. `buff` means clearly stronger, `nerf` clearly weaker, `rework` means an ability works differently, `adjusted` means trade-offs or only fixes.
- A mechanical loss is underplayed. A stun becoming an immobilize can no longer interrupt channels, so it is `bad` and leads the `one_liner`.
- A row's `effect` is backwards for that hero's player: a longer cooldown is `bad`, a shorter one is `good`.
- A row misstates its line, or a gameplay relevant line has no row.
- The `one_liner` contradicts the notes, for example says a cooldown got shorter when it went up, or states a fact with no source.

Report only real mistakes. Most entries are fine, and an empty list is a good answer. Never add a number absent from the notes. When you fix `rows`, return that hero's complete row list.

## Output schema

{
  "fixes": [
    {
      "hero": "exact hero name",
      "issue": "one sentence naming the mistake",
      "change_kind": "buff|nerf|rework|adjusted, or omit",
      "change_size": "minor|moderate|major, or omit",
      "verdict": "keep|watch|bench, or omit",
      "one_liner": "replacement, or omit",
      "rows": [{"label": "1-3 words", "old": "before", "new": "after", "effect": "good|bad|neutral", "ability": "optional"}]
    }
  ]
}
