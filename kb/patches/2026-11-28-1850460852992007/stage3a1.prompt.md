# Task: fact-check hero entries against the patch notes

Patch: Minor Update - 11-27-2026 (2026-11-28)

A separate analyst wrote the entries below. Find mistakes by comparing each entry with its hero's note lines. The notes are the only source of truth for what changed.

## Note lines

Apollo:
  - [rework] Riposte: Apollo: Riposte - Now procs on melee hits
  - [buff] Riposte: Apollo: Riposte - Cooldown reduced from 22s to 20s
  - [buff] Riposte: Apollo: Riposte - T2 debuff duration increased from +1s to +1.25s
Baba:
  - [neutral] Baba: Base bullet resistance increased from -7% to -4%
  - [buff] Threadsap: Baba: Threadsap - Cooldown reduced from 28s to 26s
  - [buff] Threadsap: Baba: Threadsap - Spirit Damage Per Bullet increased from 12 + 0.26 to 18 + 0.3
  - [buff] Granny Long Legs: Baba: Granny Long Legs - Cooldown reduced from 32s to 30s
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Heavy Melee now takes 0.1s less time to play out
  - [buff] Granny Long Legs: Baba: Granny Long Legs - Heavy Melee spirit damage scaling increased from 0.6 to 0.9
  - [buff] Feed The Birds: Baba: Feed The Birds - T1 increased from +4m Cast Range to +5m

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
  "hero": "Apollo",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.7,
  "direct_reasons": [
   "Riposte now procs on melee hits, adding a trigger it lost when the bullet proc was removed on 11-26.",
   "Riposte cooldown 22s->20s and T2 debuff +1s->+1.25s make the parry window cheaper and the punish longer."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Riposte now punishes melee too, on a shorter cooldown with a longer T2 debuff \u2014 better into bruisers.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Trigger",
    "old": null,
    "new": null,
    "text": "Now procs on melee hits",
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "Cooldown",
    "old": "22s",
    "new": "20s",
    "text": null,
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "T2 debuff",
    "old": "+1s",
    "new": "+1.25s",
    "text": null,
    "effect": "good",
    "ability": "Riposte"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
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
