# Task: fact-check hero entries against the patch notes

Patch: Minor Update - 11-26-2026 (2026-11-26)

A separate analyst wrote the entries below. Find mistakes by comparing each entry with its hero's note lines. The notes are the only source of truth for what changed.

## Note lines

Abrams:
  - [fix] Shoulder Charge: Abrams: Shoulder Charge - Fixed enemies stunned by the charge not being slowed
  - [fix] Shoulder Charge: Abrams: Shoulder Charge - Fixed targets being pulled out of the charge by Hex-Lined Snap Trap
  - [fix] Seismic Impact: Abrams: Seismic Impact - Fixed Paradox's Kinetic Carbine causing the slam to go off in mid-air
  - [fix] Seismic Impact: Abrams: Seismic Impact - Fixed Bebop's Grapple Arm causing the slam to go off in mid-air when hooked during the dive
Bebop:
  - [fix] Grapple Arm: Bebop: Grapple Arm - Fixed not counting as a Light Melee for items like Spirit Strike, Spirit Snatch, Melee Lifesteal and Lifestrike (it was getting their full Heavy Melee value)
Calico:
  - [rework] Leaping Slash: Calico: Leaping Slash - Now stops and slashes as soon as it reaches an enemy hero in its path (rather than right after the target)
  - [buff] Leaping Slash: Calico: Leaping Slash - T3 increased from +90 Damage to +100
  - [neutral] Leaping Slash: Calico: Leaping Slash - T3 increased from 50% CD Reduction on Hero Hit to 60%
Holliday:
  - [nerf] Holliday: Ammo reduced from 10 to 8
  - [nerf] Holliday: Bullet damage per boon reduced from 1.144 to 1.05
  - [nerf] Crackshot: Holliday: Crackshot spirit scaling reduced from 1.116 to 0.9
Infernus:
  - [fix] Napalm: Infernus: Napalm - Initial radius increased from 0.5m to 0.75m to help fix some cases where it misses (radius at max range unchanged at 5.5m)
Kelvin:
  - [rework] Ice Path: Kelvin: Ice Path - Heroes that break a path piece now also break the adjacent pieces
  - [rework] Ice Path: Kelvin: Ice Path - Knocked down heroes now break the path pieces they are on
  - [neutral] Ice Path: Kelvin: Ice Path - T3 reduced from 35% Spirit to 30%
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - Cooldown increased from 28s to 29s
  - [neutral] Arctic Beam: Kelvin: Arctic Beam - Time to max debuff increased from 2s to 2.5s
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - Spirit scaling reduced from 0.38 to 0.32
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - T2 reduced from +0.6 spirit scaling to +0.5
  - [fix] Frozen Shelter: Kelvin: Frozen Shelter - Fixed Ricochet triggering when shooting the dome or sloped ground inside it
Lady Geist:
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - Spirit scaling reduced from 1.35 to 1.3
  - [neutral] Essence Bomb: Lady Geist: Essence Bomb - Arm time increased from 0.65s to 0.8s
  - [buff] Essence Bomb: Lady Geist: Essence Bomb - Self damage increased from 30% to 50%
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - Damage reduced from 90 to 85
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - T2 reduced from +50 Damage to +45
McGinnis:
  - [fix] Medicinal Specter: McGinnis: Medicinal Specter - Fixed a recent regression where it could block bullets from dealing damage
Mo & Krill:
  - [buff] Mo & Krill: Ammo increased from 20 to 25
  - [fix] Scorn: Mo & Krill: Scorn - Fixed healing from bonus damage triggered by Scorn not counting damage absorbed by barriers
  - [rework] Burrow: Mo & Krill: Burrow - Now passes under Doorman's Luggage Cart
  - [fix] Combo: Mo & Krill: Combo - Fixed Mo & Krill being flung away when using Combo on a tethered enemy or an enemy on a rope
Paradox:
  - [nerf] Kinetic Carbine: Paradox: Kinetic Carbine - Max damage reduced from 125% to 110%
  - [nerf] Kinetic Carbine: Paradox: Kinetic Carbine - T3 Max damage reduced from +55% to +40%
Shiv:
  - [fix] Slice and Dice: Shiv: Slice and Dice - Fixed Paradox's Kinetic Carbine ending the dash early
  - [neutral] Slice and Dice: Shiv: Slice and Dice - T2's "-4% Spirit Resist" and T3's "+50 Impact Damage" have been swapped
  - [fix] Bloodletting: Shiv: Bloodletting - Fixed bug allowing damage blocked by both Plated Armor and Spellbreaker being added to deferred damage on block
  - [nerf] Killing Blow: Shiv: Killing Blow - T3 Enemy Health Threshold reduced from 10% to 8%
Wraith:
  - [nerf] Wraith: Health regen reduced from 2 to 1
  - [nerf] Wraith: Move speed reduced from 7.2m to 6.8m
  - [nerf] Wraith: Sprint speed reduced from 1.6m to 1.2m (still scales with spirit power)
  - [nerf] Card Trick: Wraith: Card Trick - Card generation speed reduced by 20%
  - [fix] Card Trick: Wraith: Card Trick - Fixed cards flying off into the sky when targeting a dropped Patron (and various issues targeting near a Patron)
  - [fix] Card Trick: Wraith: Card Trick - Fixed cards flying over knocked down heroes instead of hitting them (e.g. after a parry)
  - [nerf] Full Auto: Wraith: Full Auto - T3 spirit scaling reduced from +0.045 to +0.03
  - [rework] Telekinesis: Wraith: Telekinesis - The tooltip now shows which movement abilities it disables for each enemy hero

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
  "hero": "Infernus",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Burn carry quietly gains from the amp rework and per-boon gun growth; still a C-tier kiter.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Lady Geist",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.62,
  "direct_reasons": [
   "Essence Bomb damage 90->85 and spirit scaling 1.35->1.3 cut her main nuke.",
   "Essence Bomb self damage 30%->50% raises the HP cost of her own poke.",
   "Arm time 0.65s->0.8s makes the bomb easier to walk out of, and T2 +50->+45 trims the talent."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Bomb nerfed on every axis, but the 56.5% win rate and regen shell survive.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Damage",
    "old": "90",
    "new": "85",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Spirit scaling",
    "old": "1.35",
    "new": "1.3",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Arm time",
    "old": "0.65s",
    "new": "0.8s",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Self damage",
    "old": "30%",
    "new": "50%",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "T2",
    "old": "+50 Damage",
    "new": "+45 Damage",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Abrams",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [
   "Shoulder Charge now actually slows the enemies it stuns \u2014 a real fix to his engage.",
   "Seismic Impact no longer fires mid-air off Paradox's Kinetic Carbine or Bebop's Grapple Arm."
  ],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Fixes only, and the Dispel nerf is the one real cost \u2014 Abrams holds A.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Stun slow",
    "old": null,
    "new": null,
    "text": "Stunned targets now slowed",
    "effect": "good",
    "ability": "Shoulder Charge"
   },
   {
    "label": "Snap Trap",
    "old": null,
    "new": null,
    "text": "No longer pulled out of charge",
    "effect": "good",
    "ability": "Shoulder Charge"
   },
   {
    "label": "Mid-air slam",
    "old": null,
    "new": null,
    "text": "Fixed Carbine/Grapple mid-air slam",
    "effect": "good",
    "ability": "Seismic Impact"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Wraith",
  "in_notes": true,
  "direction": "down",
  "magnitude": "major",
  "confidence": 0.68,
  "direct_reasons": [
   "Move speed 7.2m->6.8m and sprint 1.6m->1.2m gut the kiting her fire-rate gun plan runs on.",
   "Health regen 2->1 removes her lane sustain.",
   "Card Trick card generation -20% cuts her signature damage uptime.",
   "Full Auto T3 spirit scaling 0.045->0.03 trims her late scaling."
  ],
  "tier_before": "B",
  "tier_after": "C",
  "one_liner": "Lost move speed, regen, card gen and her cleanse window in one patch \u2014 Wraith is benched.",
  "verdict": "bench",
  "rows": [
   {
    "label": "Move speed",
    "old": "7.2m",
    "new": "6.8m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Sprint speed",
    "old": "1.6m",
    "new": "1.2m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Health regen",
    "old": "2",
    "new": "1",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Card generation",
    "old": null,
    "new": null,
    "text": "Reduced by 20%",
    "effect": "bad",
    "ability": "Card Trick"
   },
   {
    "label": "Full Auto T3",
    "old": "+0.045 spirit",
    "new": "+0.03 spirit",
    "text": null,
    "effect": "bad",
    "ability": "Full Auto"
   }
  ],
  "change_kind": "nerf",
  "change_size": "major"
 },
 {
  "hero": "McGinnis",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Medicinal Specter bullet-blocking regression fixed \u2014 a pure fix, no power change."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Turret zoning untouched, and the amp rework quietly helps her spirit line.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bullet block",
    "old": null,
    "new": null,
    "text": "Fixed regression blocking bullets",
    "effect": "neutral",
    "ability": "Medicinal Specter"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Paradox",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Kinetic Carbine max damage 125%->110% and T3 +55%->+40% cut the burst her picks convert."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Carbine burst trimmed on top of her item nerfs; ability-burst is the only line left.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Max damage",
    "old": "125%",
    "new": "110%",
    "text": null,
    "effect": "bad",
    "ability": "Kinetic Carbine"
   },
   {
    "label": "T3",
    "old": "+55% max damage",
    "new": "+40% max damage",
    "text": null,
    "effect": "bad",
    "ability": "Kinetic Carbine"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Kelvin",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [
   "Arctic Beam spirit scaling 0.38->0.32, T2 +0.6->+0.5, cooldown 28->29s and slower max debuff (2->2.5s) all trim his damage/slow tool.",
   "Ice Path T3 35%->30% spirit is a small nerf; the adjacent-piece break is a wash."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Arctic Beam trimmed, but Healing Nova and the sustain meta keep him strong.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Spirit scaling",
    "old": "0.38",
    "new": "0.32",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "T2",
    "old": "+0.6 spirit",
    "new": "+0.5 spirit",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Cooldown",
    "old": "28s",
    "new": "29s",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Max debuff",
    "old": "2s",
    "new": "2.5s",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Ice Path T3",
    "old": "35% Spirit",
    "new": "30% Spirit",
    "text": null,
    "effect": "bad",
    "ability": "Ice Path"
   },
   {
    "label": "Ice Path",
    "old": null,
    "new": null,
    "text": "Adjacent pieces break together",
    "effect": "neutral",
    "ability": "Ice Path"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Holliday",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Ammo 10->8 is roughly a 20% magazine cut on a gun-hybrid.",
   "Bullet damage per boon 1.144->1.05 lowers her sustained gun damage.",
   "Crackshot spirit scaling 1.116->0.9 trims her pick burst."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Magazine and per-boon gun damage both cut; her pick burst is thinner.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Ammo",
    "old": "10",
    "new": "8",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Bullet per boon",
    "old": "1.144",
    "new": "1.05",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Crackshot scaling",
    "old": "1.116",
    "new": "0.9",
    "text": null,
    "effect": "bad",
    "ability": "Crackshot"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Bebop",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [
   "Grapple Arm now counts as a Light Melee for Spirit Strike, Spirit Snatch, Melee Lifesteal and Lifestrike instead of granting their full Heavy Melee value, so the hook combo's item procs lose damage."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Hook procs drop to light-melee value, though the closer orb range feeds him targets.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Grapple melee",
    "old": null,
    "new": null,
    "text": "Grapple counts as Light Melee for items",
    "effect": "bad",
    "ability": "Grapple Arm"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Calico",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Leaping Slash now slashes on contact with the first hero in its path instead of after passing them, so the burst hit lands reliably.",
   "Leaping Slash T3 +90->+100 damage and 50->60% cooldown reduction on hero hit sharpen both the burst and the reset."
  ],
  "tier_before": "C",
  "tier_after": "B",
  "one_liner": "Leaping Slash lands on contact and hits harder, and three of her worst lanes got nerfed.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Hit timing",
    "old": null,
    "new": null,
    "text": "Slashes on contact with the first hero hit",
    "effect": "good",
    "ability": "Leaping Slash"
   },
   {
    "label": "T3 damage",
    "old": "+90",
    "new": "+100",
    "text": null,
    "effect": "good",
    "ability": "Leaping Slash"
   },
   {
    "label": "T3 CDR",
    "old": "50%",
    "new": "60%",
    "text": null,
    "effect": "good",
    "ability": "Leaping Slash"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Mo & Krill",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [
   "Ammo 20->25 extends his gun cycle by a fifth.",
   "Scorn now counts barrier-absorbed damage when converting bonus damage into healing.",
   "Combo no longer flings him away from tethered or roped targets, and Burrow passes under the Luggage Cart."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Free ammo, a Scorn heal fix and two nerfed counters \u2014 small but all in the right direction.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Ammo",
    "old": "20",
    "new": "25",
    "text": null,
    "effect": "good",
    "ability": null
   },
   {
    "label": "Scorn healing",
    "old": null,
    "new": null,
    "text": "Counts damage absorbed by barriers",
    "effect": "good",
    "ability": "Scorn"
   },
   {
    "label": "Combo",
    "old": null,
    "new": null,
    "text": "No longer flung off tethered or roped targets",
    "effect": "good",
    "ability": "Combo"
   },
   {
    "label": "Burrow",
    "old": null,
    "new": null,
    "text": "Passes under Doorman's Luggage Cart",
    "effect": "good",
    "ability": "Burrow"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Shiv",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Killing Blow T3 enemy health threshold 10%->8% narrows his execute.",
   "Bloodletting no longer adds Plated Armor/Spellbreaker-blocked damage to deferred damage, a real survivability fix.",
   "Slice and Dice's T2 spirit resist shred and T3 impact damage swapped tiers."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "A tighter execute, but a Bloodletting fix and four nerfed counters keep him roughly where he was.",
  "verdict": "watch",
  "rows": [
   {
    "label": "T3 threshold",
    "old": "10%",
    "new": "8%",
    "text": null,
    "effect": "bad",
    "ability": "Killing Blow"
   },
   {
    "label": "Blocked damage",
    "old": null,
    "new": null,
    "text": "Blocked damage no longer added to deferred damage",
    "effect": "good",
    "ability": "Bloodletting"
   },
   {
    "label": "Talent swap",
    "old": null,
    "new": null,
    "text": "T2 and T3 effects swapped",
    "effect": "neutral",
    "ability": "Slice and Dice"
   }
  ],
  "change_kind": "adjusted",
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
