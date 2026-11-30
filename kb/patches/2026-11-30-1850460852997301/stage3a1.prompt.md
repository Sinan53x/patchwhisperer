# Task: fact-check hero entries against the patch notes

Patch: Minor Update - 11-29-2026 (2026-11-30)

A separate analyst wrote the entries below. Find mistakes by comparing each entry with its hero's note lines. The notes are the only source of truth for what changed.

## Note lines

Apollo:
  - [neutral] Riposte: Apollo: Riposte - Reduced horizontal distance of the knockback (airtime unchanged)
Baba:
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Light melee now also does spirit damage (26+0.32 spirit scaling, which is 35% of the value of the heavy melee)
  - [rework] Feed The Birds: Baba: Feed The Birds - Can now melee while casting this
Kelvin:
  - [nerf] Kelvin: Move speed reduced from 6.7m to 6.5m
  - [neutral] Arctic Beam: Kelvin: Arctic Beam - DPS now also scales up to max after 2.5s (ramps up from 25% to 100% DPS at 2.5s)
  - [rework] Arctic Beam: Kelvin: Arctic Beam - Move Speed slow and Fire Rate slow now start at 25% of their full value on first hit and ramp up to 100% over 2.5s of beam contact (previously they were bugged and starting out much higher than tooltip described, especially before getting the T1)
Warden:
  - [nerf] Warden: Stamina cooldown increased from 4.5s to 5.25s
  - [nerf] Last Stand: Warden: Last Stand - Range reduced from 12m to 11m
  - [neutral] Last Stand: Warden: Last Stand - DPS reduced from 70 to 65
  - [nerf] Last Stand: Warden: Last Stand - Hero Lifesteal reduced from 90% to 70%
  - [rework] Last Stand: Warden: Last Stand - T2 now also provides +20% Hero Lifesteal
  - [neutral] Last Stand: Warden: Last Stand - T2 DPS reduced from +50 to +40
Wraith:
  - [rework] Card Trick: Wraith: Card Trick - T3 now also increases card generation rate by 8%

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
  "hero": "Wraith",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Card Trick T3 now also adds +8% card generation rate, a late-game buff to her ability cycle."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "A token Card Trick T3 buff doesn't undo the 11-26 gutting; still a weaker carry.",
  "verdict": "watch",
  "rows": [
   {
    "label": "T3",
    "old": null,
    "new": null,
    "text": "+8% card generation rate",
    "effect": "good",
    "ability": "Card Trick"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Kelvin",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [
   "Move speed 6.7m->6.5m slows his rotations.",
   "Arctic Beam slow and fire-rate slow now start at 25% and ramp over 2.5s, fixing a bug that had them starting far higher \u2014 a real nerf to first-contact slow.",
   "Arctic Beam DPS now ramps 25%->100% over 2.5s, rewarding a held beam."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Beam slow now starts weak and he's slower, but the dome and jungle value hold him at S.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Move speed",
    "old": "6.7m",
    "new": "6.5m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "DPS ramp",
    "old": null,
    "new": null,
    "text": "Ramps 25%->100% over 2.5s",
    "effect": "good",
    "ability": "Arctic Beam"
   },
   {
    "label": "Slow ramp",
    "old": null,
    "new": null,
    "text": "Starts at 25%, ramps over 2.5s",
    "effect": "bad",
    "ability": "Arctic Beam"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Warden",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.62,
  "direct_reasons": [
   "Last Stand hero lifesteal 90% -> 70% removes the fight-sustain that made him A-tier rising on 11-26; T2's new +20% only buys the old value back after the talent.",
   "Last Stand range 12m -> 11m, base DPS 70 -> 65 and T2 DPS +50 -> +40 all shorten the ult's kill window in the same patch.",
   "Stamina cooldown 4.5s -> 5.25s is a ~17% slower regen on the kiting resource his no-gap-closer kit survives on."
  ],
  "tier_before": "A",
  "tier_after": "B",
  "one_liner": "Last Stand lifesteal 90->70% and 1m shorter: T2 is now mandatory for the ult to tank anything.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Stamina cooldown",
    "old": "4.5s",
    "new": "5.25s",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Ult range",
    "old": "12m",
    "new": "11m",
    "text": null,
    "effect": "bad",
    "ability": "Last Stand"
   },
   {
    "label": "Ult DPS",
    "old": "70",
    "new": "65",
    "text": null,
    "effect": "bad",
    "ability": "Last Stand"
   },
   {
    "label": "Hero lifesteal",
    "old": "90%",
    "new": "70%",
    "text": null,
    "effect": "bad",
    "ability": "Last Stand"
   },
   {
    "label": "T2 lifesteal",
    "old": null,
    "new": null,
    "text": "+20% hero lifesteal added",
    "effect": "good",
    "ability": "Last Stand"
   },
   {
    "label": "T2 DPS",
    "old": "+50",
    "new": "+40",
    "text": null,
    "effect": "bad",
    "ability": "Last Stand"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Apollo",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [
   "Riposte's knockback loses horizontal distance with airtime unchanged, so the parry buys the same time but displaces the parried target less."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Riposte pushes less horizontally for the same airtime; a small trim on his lane tool.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Knockback",
    "old": null,
    "new": null,
    "text": "Less horizontal distance, airtime unchanged",
    "effect": "bad",
    "ability": "Riposte"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Baba",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.7,
  "direct_reasons": [
   "Granny Long Legs light melee now deals 26+0.32 spirit damage, 35% of the heavy-melee value, adding spirit damage to every melee trade and crate clear.",
   "Feed The Birds can be cast while meleeing, removing the window where she had to stand still mid-channel."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Light melee adds spirit damage and she can melee during Feed The Birds \u2014 the S-tier tank trades better.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Light melee",
    "old": null,
    "new": null,
    "text": "Now also deals spirit damage (35% of heavy)",
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Cast freedom",
    "old": null,
    "new": null,
    "text": "Can melee while casting",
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
