# Task: item analysis

Patch: Minor Update - 11-26-2026 (2026-11-26)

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
 "systems_changed": [
  {
   "system": "Health curve and per-boon power",
   "change_summary": "Base HP cut 8% and moved into boons, so everyone is squishier early and roughly whole at max boons; simultaneously bullet damage growth per boon rises 5% for every hero except the dedicated gun carries (Haze, Holliday, Venator, Vindicta, Warden, Wraith).",
   "driving_changes": [
    "Hero base health reduced by 8%. The health is redistributed into boons, so total health at max boons is roughly the same.",
    "Bullet damage growth per boon increased for all heroes by 5% (except for Haze, Holliday, Venator, Vindicta, Warden, Wraith)"
   ],
   "magnitude": "major",
   "effect_on_play": "Lane phase is more lethal and early all-ins pay off, while the late-game gun curve rises for everyone except the pure gun carries — narrowing the gap between dedicated shooters and hybrid/bruiser kits."
  },
  {
   "system": "Early-kill and comeback economy",
   "change_summary": "First blood is worth more, comeback souls are trimmed ~5%, and the redistribution of a leading player's comeback souls now scales from 0% at team average to 80% at 20% above it instead of a flat 70%.",
   "driving_changes": [
    "First kill bonus for each player increased from 125 to 175 souls",
    "Comeback souls from all sources reduced by ~5%",
    "Players above their own team's average net worth have a portion of their comeback souls redirected... scales from 0% at the team average up to 80% at 20% above it (previously a flat 70%...)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Snowballing is cheaper and the trailing team's catch-up is slower; the one buff is that a fed player on a losing team keeps more of their own comeback souls, so the carry recovers rather than the two poorest."
  },
  {
   "system": "Soul orb and healing orb pickup",
   "change_summary": "Troopers drop orbs from 42m instead of 45m and all ground orbs have 7% less pickup range.",
   "driving_changes": [
    "Range for troopers to drop a soul orb reduced from 45m to 42m",
    "Soul orb and healing orbs on the ground now have a 7% reduced pickup range"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Safe max-range farming and last-hit-from-afar are worse; you must stand closer to the wave, which rewards in-wave bruisers and punishes poke/siege farmers and anyone kiting at the edge."
  },
  {
   "system": "Trooper threat",
   "change_summary": "Troopers deal 10% more damage to heroes.",
   "driving_changes": [
    "Trooper damage against heroes increased by 10%"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Diving under a wave and extended trades in lane cost more HP, so wave management and clearing before an all-in matter more; it blunts reckless early dives even as early kills got richer."
  },
  {
   "system": "Crates",
   "change_summary": "Crate souls rescaled to a lower base with a steeper per-minute growth; the crossover is around 25 minutes, so crates pay less early and more late.",
   "driving_changes": [
    "Basic crates souls value rescaled from 23 + 1.8/minute to 18 + 2.0/minute",
    "Heavy crates souls value rescaled from 46 + 3.6/minute to 36 + 4.0/minute"
   ],
   "magnitude": "minor",
   "effect_on_play": "Early crate-farming routes are worth less, so lane and Haunt income dominate the opening; late-game crate sweeps (Heavy Melee access) become a real income line."
  },
  {
   "system": "Health snacks",
   "change_summary": "Floating health snacks respawn 60s faster and have a slightly larger pickup radius.",
   "driving_changes": [
    "Floating health snacks respawn time reduced from 180s to 120s",
    "Floating health snacks pickup range increased from 3m to 3.5m"
   ],
   "magnitude": "minor",
   "effect_on_play": "Lane and jungle sustain is more forgiving, softening the new early lethality for heroes who route through snack spawns."
  },
  {
   "system": "Haunts (jungle)",
   "change_summary": "Haunts pay 5% less but hit 30% harder, gain 5% bullet and 10% spirit resist, and contested Haunt souls secure up to 75% faster when trailing; Sinner's Sacrifice adds 1% max HP damage per hit.",
   "driving_changes": [
    "Haunts bounty reduced by 5%",
    "Haunts abilities now do 30% more damage",
    "Haunts Bullet Resist increased by 5%",
    "Haunts Spirit Resist increased by 10%",
    "Haunted Souls secure rate when trailing increased from up to 50% faster to 75% faster",
    "Sinner's Sacrifice damage per hit increased from 80 to 80 + 1% Max HP"
   ],
   "magnitude": "major",
   "effect_on_play": "Jungle is more dangerous and slightly less rewarding, so squishy one-cycle clearers bleed more HP and sustain/lifesteal clearers gain relative; the trailing secure buff keeps contested camps a comeback lever."
  },
  {
   "system": "Midboss",
   "change_summary": "Midboss HP drops sharply early (15600+234/min to 12500+250/min) but it hits 30% harder, roars at 30%, and fire-rate reductions are half as effective against it.",
   "driving_changes": [
    "Midboss health reduced from 15600 + 234/minute to 12500 + 250/minute",
    "Midboss damage increased by 30%",
    "Midboss global roar threshold increased from 25% to 30%",
    "Midboss Fire Rate reductions now have 50% reduced effectiveness against midboss"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Midboss is takeable earlier by a coordinated group but is far less soloable and harder to cheese with fire-rate slows, pushing it toward a team objective that converts a lead into a Rejuv push sooner."
  },
  {
   "system": "Damage amp and penalty stacking",
   "change_summary": "Amps and penalties (Rebuttal, Inhibitor, Cheat Death, Curse, Eldritch Shot, etc.) now apply to all Weapon, Melee and Spirit damage including flat item/ability damage and weapon-scaling abilities, stack diminishingly across all damage types, and summons inherit the owner's current amps.",
   "driving_changes": [
    "Damage amps and damage penalties on the attacker... now apply to all of their Weapon, Melee and Spirit damage",
    "Multiple damage amps now stack diminishingly for all damage types",
    "Summons now use their owner's current damage amps and penalties rather than the ones active when they were spawned",
    "Outgoing Spirit Damage Reductions... now apply to all Spirit Damage, including flat damage from items"
   ],
   "magnitude": "major",
   "effect_on_play": "Damage-amp items and abilities are stronger and more universal, raising burst ceilings for casters and assassins; stacking multiple amps is less efficient, so one big amp beats two small ones."
  },
  {
   "system": "Permanent buffs (Buff Containers)",
   "change_summary": "Resist, ability range and move-speed tiers from permanent buffs all rise, and the ability-radius bug on tiers 2-3 is fixed.",
   "driving_changes": [
    "Permanent Buffs: Bullet Resist increased from 0.5/0.75/1% to 0.5/1/1.5%",
    "Permanent Buffs: Spirit Resist increased from 0.5/0.75/1% to 0.5/1/1.5%",
    "Permanent Buffs: Ability Range increased from 0.25/0.5/0.75% to 0.5/0.75/1%",
    "Permanent Buffs: Move Speed increased from 0.1/0.2/0.3m to 0.1/0.2/0.4m"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Contesting Buff Containers compounds into a bigger late-game stat edge, rewarding map control and scaling heroes who can afford to detour for them."
  },
  {
   "system": "Unstable Rift",
   "change_summary": "Trailing bonuses now max at a 20% net-worth deficit instead of 15%, so the Rift gives less help at small gaps.",
   "driving_changes": [
    "Unstable Rift: Trailing bonuses (resists, capture speed and trooper count) now reach their max at a 20% net worth deficit instead of 15%"
   ],
   "magnitude": "minor",
   "effect_on_play": "A modestly-behind team gets a weaker Rift swing, so the objective is less of a free comeback button for small deficits."
  },
  {
   "system": "Movement tech",
   "change_summary": "Failed air jumps add escalating air drag to the next ground jump, and heavy melee now resolves immediately when you are immobilized or knocked up mid-swing.",
   "driving_changes": [
    "Failed air jumps will make your next ground jump have increasing air drag for each consecutive failed jump",
    "Heavy Melee: Becoming immobilized during the attack now resolves the punch immediately",
    "Heavy Melee: Being knocked up during the attack now resolves the punch immediately"
   ],
   "magnitude": "minor",
   "effect_on_play": "Bunnyhop macro tech is taxed, and heavy melee (crate access, melee trades) is more reliable under CC."
  },
  {
   "system": "Rejuv crystal",
   "change_summary": "Claiming a rejuv crystal now dispels non-ult debuffs before the heal.",
   "driving_changes": [
    "Claiming a rejuv crystal now also dispels non-ult debuffs on your hero (before the heal)"
   ],
   "magnitude": "minor",
   "effect_on_play": "Rejuv is a stronger reset for a debuffed team, making the post-Midboss push safer."
  }
 ],
 "tempo_shift": {
  "direction": "toward_tempo",
  "confidence": 0.58,
  "why": "First-kill bonus up, comeback souls down ~5%, weaker Rift trailing bonuses and squishier early HP all reward converting an early lead; the counter-currents (per-boon bullet growth, late crate value, stronger permanent buffs) push power later but don't restore the comeback levers."
 },
 "archetype_effects": [
  {
   "archetype": "gun carry",
   "direction": "down",
   "magnitude": "moderate",
   "why": "The +5% bullet damage growth per boon explicitly excludes Haze, Holliday, Venator, Vindicta, Warden and Wraith, and the 7% orb pickup cut punishes their safe ranged farm."
  },
  {
   "archetype": "burst caster",
   "direction": "up",
   "magnitude": "moderate",
   "why": "The damage-amp rework makes amps apply to flat ability and item damage, and 8% lower base HP means burst kills earlier."
  },
  {
   "archetype": "mobile assassin",
   "direction": "up",
   "magnitude": "minor",
   "why": "Richer first blood (175) plus the amp rework raise pick-off value, though the air-jump drag nerf trims escape tech."
  },
  {
   "archetype": "poke/siege",
   "direction": "down",
   "magnitude": "moderate",
   "why": "Reduced orb drop (42m) and pickup range force closer positioning, undoing the safe max-range farm these kits rely on."
  },
  {
   "archetype": "late scaler",
   "direction": "up",
   "magnitude": "minor",
   "why": "Per-boon bullet growth, higher crate value after ~25 min and stronger permanent buffs compound, even as comeback souls were trimmed."
  },
  {
   "archetype": "tank/frontline",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "8% lower base HP hurts early, but Haunt damage +30% makes their safer jungle clear and the resist permanent-buff buffs offset it."
  },
  {
   "archetype": "lane bully",
   "direction": "up",
   "magnitude": "minor",
   "why": "First-kill bonus and squishier early HP reward early pressure, though +10% trooper damage makes dives riskier."
  },
  {
   "archetype": "support/healer",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "Faster health-snack respawns help sustain, but nothing in the systems layer moves heal throughput."
  }
 ],
 "intent_read": "Valve is tightening the early game: squishier bases, richer first blood and trimmed comeback levers push teams to convert leads before the trailing side recovers, while the per-boon bullet growth and stronger permanent buffs keep the late game from flattening. The Haunt and Midboss changes read as making jungle and the central objective riskier, team-oriented commitments rather than solo-farm or solo-cheese lines."
}

## Item changes in this patch (grouped by item)

Express Shot:
  - [nerf] Express Shot: Secondary Fire Weapon Damage growth per boon reduced by ~10%
Sharpshooter:
  - [nerf] Sharpshooter: Falloff range reduced from +20% to +18%
Capacitor:
  - [nerf] Capacitor: Shock damage reduced from 43 to 37
  - [rework] Capacitor: The tooltip now shows which movement abilities it disables for each enemy hero
Spiritual Overflow:
  - [rework] Spiritual Overflow: Now shows a build up icon on the target to indicate progress
Majestic Leap:
  - [fix] Majestic Leap: Fixed being able to reactivate the slam down while Cursed
Healing Nova:
  - [buff] Healing Nova: Spirit scaling increased from 1.1 to 1.25
Dispel Magic:
  - [nerf] Dispel Magic: Cooldown increased from 45s to 52s
Witchmail:
  - [fix] Witchmail: Fixed the cooldown reduction being wasted on Ivy's Air Drop and Calico's Ava while they are locked out from taking damage
Indomitable:
  - [rework] Indomitable: Now blocks the pigeon transformation from Feed The Birds
Rebuttal:
  - [fix] Rebuttal: Fixed blocking an ability with Counterspell granting Rebuttal's damage buff
Cheat Death:
  - [nerf] Cheat Death: Cooldown increased from 90s to 105s
Phantom Strike:
  - [rework] Phantom Strike: The tooltip now shows which flying abilities it interrupts for each enemy hero
Slowing Hex:
  - [rework] Slowing Hex: The tooltip now shows which movement abilities it disables for each enemy hero
Spirit Burn:
  - [nerf] Spirit Burn: Debuff duration reduced from 8s to 7s
Mystic Reverb:
  - [rework] Mystic Reverb: Now correctly accounts for abilities reduced by Spellbreaker (currently reverbs the damage as if it was never reduced by the item)
Scourge:
  - [rework] Scourge: Now shows the instant cast target indicator on the targeted ally
Vortex Web:
  - [rework] Vortex Web: The tooltip now shows which movement abilities it disables for each enemy hero
Restorative Locket:
  - [fix] Restorative Locket: Fixed interaction with the following abilities:
General:
  - [rework] -- Danny Jettison Fuel now grants a charge
  - [rework] -- Danny Strix Salvo now grants a charge
  - [rework] -- Doorman Door Recall no longer grants a charge
  - [rework] -- Mina Sanguine Retreat recast now grants charges
  - [rework] -- Nurse Harrow Healing Needles no longer grants a charge
  - [rework] -- Solomon Move King now grants a charge
  - [rework] -- Solomon Move Piece (Bishop, Knight and Queen moves) now grants a charge
  - [rework] -- Venator Ira Domini now grants a charge
  - [rework] -- Violet Living Ink (draw) now grants a charge
  - [neutral] Applied similar fixes to Spellslinger and Radiant Regeneration for the above list

## Knowledge base: the changed items (who buys them and why)

Capacitor:
  name: Capacitor
  role: CC/utility item
  bought_by:
  - Haze
  - Ivy
  - Wraith
  slot: Weapon
  tier: 3
  notes: "09-16 Plated Armor fix means its on-hit spirit damage is now actually blocked\
    \ \u2014 a small indirect nerf."

Cheat Death: (not in KB yet)
Dispel Magic:
  name: Dispel Magic
  role: cleanse utility item
  bought_by:
  - Abrams
  - Apollo
  - Lash
  - Mina
  - Mirage
  - Pocket
  - Wraith
  slot: Vitality
  tier: 3
  notes: No recent change; near-mandatory sustain/cleanse.

Express Shot:
  name: Express Shot
  role: secondary-fire damage item
  bought_by:
  - Deadman Danny
  - Paradox
  - Viscous
  slot: Weapon
  tier: null
  notes: "10-30: secondary-fire damage -5% and growth trimmed. A pick-damage cut,\
    \ not a DPS cut \u2014 hurts carbine crit burst (Paradox) most."

General: (not in KB yet)
Healing Nova:
  name: Healing Nova
  role: team heal item
  bought_by:
  - Kelvin
  - Rem
  slot: Vitality
  tier: 3
  notes: '10-30 rework: spirit scaling replaces boon scaling (1.1), so it is now a
    spirit-support item and quietly leaves gun-support builds. Ivy''s gun-first build
    should skip it.'

Indomitable:
  name: Indomitable
  role: ''
  bought_by:
  - Deadman Danny
  slot: null
  tier: null
  notes: ''

Majestic Leap:
  name: Majestic Leap
  role: ''
  bought_by:
  - Pocket
  slot: null
  tier: null
  notes: ''

Mystic Reverb:
  name: Mystic Reverb
  role: spirit damage amp
  bought_by:
  - Lady Geist
  - Yamato
  - Mina
  slot: Spirit
  tier: 3
  notes: No recent change.

Phantom Strike:
  name: Phantom Strike
  role: ''
  bought_by:
  - Abrams
  slot: null
  tier: null
  notes: ''

Rebuttal:
  name: Rebuttal
  role: parry item
  bought_by: []
  slot: null
  tier: null
  notes: '10-30: parry cooldown line reads as 1.75->1.25s but is tagged a buff, so
    direction is unresolved. Appears in no KB build; do not price it.'

Restorative Locket:
  name: Restorative Locket
  role: sustain utility item
  bought_by:
  - Apollo
  - Celeste
  slot: Vitality
  tier: 3
  notes: '09-16: heal per boon 0.5->0.45, stack range 35->32m (08-22: spirit resist
    10->8%). Sustain-supports lose throughput alongside the Radiant Regeneration cut.'

Scourge:
  name: Scourge
  role: max-health AoE spirit item
  bought_by:
  - Mo & Krill
  - Mirage
  - Billy
  slot: Spirit
  tier: 3
  notes: '07-28: lost innate debuff resist, active now grants +20%; max-health/s 2.5->2.3%.
    Still the best enabler on tanky AoE heroes and the item ''Scrooge'' refers to.'

Sharpshooter:
  name: Sharpshooter
  role: long-range weapon item
  bought_by:
  - Grey Talon
  - Lash
  - Paradox
  - Vindicta
  slot: Weapon
  tier: 3
  notes: No recent change.

Slowing Hex:
  name: Slowing Hex
  role: CC active
  bought_by:
  - Bebop
  - Billy
  - Paige
  - Paradox
  - Silver
  - The Doorman
  - Wraith
  slot: Spirit
  tier: 3
  notes: '09-16: cooldown 27->29s. Slightly worse uptime, but its slow now bites airborne
    heroes, so it stays a near-every-game pick tool.'

Spirit Burn:
  name: Spirit Burn
  role: spirit DoT item
  bought_by:
  - Mina
  - Pocket
  slot: Spirit
  tier: 3
  notes: '07-28: no longer AoE (single target), target-based cooldown, explosion 110->50.'

Spiritual Overflow:
  name: Spiritual Overflow
  role: spirit proc/steroid item
  bought_by:
  - Baba
  - Infernus
  - Warden
  slot: Spirit
  tier: 3
  notes: '10-30: component spirit power 6->8. A stat-floor patch on an item whose
    on-hit identity was gutted 09-16; does not restore the proc line, and spirit power
    buys Baba less healing than it used to.'

Vortex Web:
  name: Vortex Web
  role: ''
  bought_by:
  - The Doorman
  slot: null
  tier: null
  notes: ''

Witchmail:
  name: Witchmail
  role: tank vitality item
  bought_by:
  - Abrams
  - Billy
  - Celeste
  - Rat King
  - Shiv
  slot: Vitality
  tier: 3
  notes: Core late-game survivability buy that makes fat tanks unkillable.


## Knowledge base: heroes whose core_items or build_variants include a changed item

Infernus:
  name: Infernus
  role: gun/spirit carry
  archetypes:
  - gun carry
  - spirit carry
  - mobile assassin
  - late scaler
  tier: C
  trend: rising
  why: 'Burn carry and one of the patch''s few clean sustain winners: Haunt bounty/growth
    +10% pays a one-cycle burn clear that barely eats the Haunt HP/damage increase,
    and Spirit Lifesteal (+2 spirit/+2%), Toxic Bullets'' 40% heal-cut and Napalm
    T2 lifesteal 15->20% all feed his farm-and-kite shell. He still folds to displacement-plus-burst
    that negates low-HP kiting (Dynamo, Bebop), and the slower comeback economy means
    his late spike now arrives on time more often.'
  core_items:
  - Extra Spirit
  - Improved Spirit
  - Spirit Lifesteal
  - Mystic Vulnerability
  - Healbane
  - Rapid Rounds
  - Swift Striker
  - Toxic Bullets
  - Superior Duration
  - Escalating Exposure
  - Spiritual Overflow
  - Titanic Magazine
  build_variants:
  - Dashfernus (spirit dash)
  - Burn gun carry
  enabled_by:
  - Toxic Bullets scaling buff (09-16)
  - Healbane into healer-heavy comps (77% buy)
  - "Spirit scaling \u2014 Escalating Exposure 54.0% WR leads (Spiritual Overflow\
    \ nerfed 09-16)"
  - 09-16 dash no longer breaking gun cycle time
  countered_by:
  - Decay
  - Healbane
  - Dispel Magic
  - Healing Snacks (heals through burn poke)
  - Buff-Container Spirit Resist rolls
  - Dynamo
  - Bebop
  - Vyper
  - Paradox
  - Yamato
  - Lash
  - tempo/snowball meta
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): Napalm T2 lifesteal 15->20
    and Concussive Combustion T3 +0.4 spirit scaling lift the Dashfernus line; Spirit
    Lifesteal +2 spirit/+2% lifesteal and Toxic Bullets'' 40% heal-cut pay his camp
    route, and Haunt bounty/growth +10% is nearly free for a one-cycle burn clear.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Healing Snacks heal through
    burn and Buff-Container Spirit Resist is permanent and unstrippable, so the camp-AoE
    gain no longer nets out positive; Barrel Mimics punish the crate walks he has
    no heavy melee for.

    Paint the Town (10-16, indirect): grouped Haunt camps suit his burn AoE and Buff
    Containers roll Ability Range/Move Speed for his spirit build; the tempo shift
    still ends games before his late spike.'
  builds:
  - name: Dashfernus (spirit dash)
    damage: spirit
    core_items:
    - Extra Spirit
    - Improved Spirit
    - Healbane
    - Spirit Lifesteal
    - Mystic Vulnerability
    - Rapid Recharge
    - Superior Duration
    - Escalating Exposure
    popularity: primary
    notes: 'Full-spirit mobility build: Flame Dash to kite and re-engage, burn + Mystic
      Vulnerability/Escalating Exposure for damage; posts the higher win rates of
      his two builds and is untouched by 09-16.'
  - name: Burn gun carry
    damage: gun
    core_items:
    - Extra Spirit
    - Improved Spirit
    - Rapid Rounds
    - Swift Striker
    - Extended Magazine
    - Titanic Magazine
    - Toxic Bullets
    popularity: secondary
    notes: "Gun build leaning on burn via Toxic Bullets; Spiritual Overflow was nerfed\
      \ 09-16 (spirit 40->30, fire rate 30->25%, slower buildup) so it is dropped\
      \ for Swift Striker/Titanic Magazine \u2014 still his weaker-performing item\
      \ set."
  matchups:
    beats: []
    loses_to:
    - Lady Geist
    - Ivy
    - Wraith
    - Drifter
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 42%, Ivy 43%, Wraith 44%, Drifter 47%, Abrams 47%.'
  confidence: 0.6
  released_on: null
  provisional: false
Vindicta:
  name: Vindicta
  role: poke/siege carry
  archetypes:
  - poke/siege
  - gun carry
  tier: B
  trend: falling
  why: 'Max-range poke carry whose range guarantee is gone: High-Velocity Rounds velocity
    60->45% means fewer max-range hits land, and air drag 0.35->0.5 slows every airborne
    exit, so she still wants the roofs and telegraphed hub fights but now pays the
    flyer tax twice. Her gun core is intact, so this is a weaker version of the same
    hero rather than a dead one.'
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extra Spirit
  - Extra Charge
  - Improved Spirit
  - Rapid Recharge
  - Long Range
  - Swift Striker
  - Counterspell
  - Sharpshooter
  - Burst Fire
  build_variants:
  - Gun poke
  - Spirit CDR / ult-poke
  enabled_by:
  - tempo economy (super-scaling trimmed)
  - increased 20m respawn timer
  - real early Rift fights (resist 10%+1%/min)
  - new roofs/high ground (lane hold + hub poke)
  - High-Velocity Rounds / Sharpshooter gun-core
  countered_by:
  - Silver (Weighted Bola grounds flyers)
  - High-Velocity Rounds velocity 60->45% (no max-range guarantee)
  - global slows and air drag 0.35->0.5 on airborne exits
  - Lash (mobile initiator)
  - dive/CC comps
  - Yamato (mobile burst assassin)
  last_changed_patch: Minor Update - 08-12-2026
  notes: "Halloween 2026 + Gameplay Update (10-30, indirect): High-Velocity Rounds\
    \ velocity 60->45% removes the max-range guarantee her gun core buys first and\
    \ air drag 0.35->0.5 taxes every airborne exit; the roofs and hub-fight value\
    \ are unchanged, the range is not.\nCity Never Sleeps (09-29, indirect): new roofs/high\
    \ ground and telegraphed Plaza/Bell Tower hub fights favor her max-range poke;\
    \ flyer tax unchanged.\n09-16 (indirect): global slows now bite air drag and Silver's\
    \ Weighted Bola grounds Flight \u2014 anti-flyer tax offsets her tempo gains,\
    \ so she held A."
  builds:
  - name: Gun poke
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Long Range
    - Swift Striker
    - Counterspell
    - Sharpshooter
    - Burst Fire
    popularity: primary
    notes: Range/fire-rate weapon core to out-trade from max range; online by ~4 min
      and scales into Sharpshooter/Burst Fire, with Counterspell as the mandatory
      anti-dive/anti-burst slot.
  - name: Spirit CDR / ult-poke
    damage: spirit
    core_items:
    - Extra Spirit
    - Extra Charge
    - Improved Spirit
    - Rapid Recharge
    popularity: secondary
    notes: Spirit/CDR path to spam Flight and Assassinate and amplify Crow Familiar;
      note Extra Charge (99%) and Rapid Recharge (90%) ride along in almost every
      game even on the gun build.
  matchups:
    beats:
    - Venator
    - Drifter
    - Shiv
    - Yamato
    - Grey Talon
    loses_to:
    - Lady Geist
    - Ivy
    - Kelvin
    - Billy
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    58%, Drifter 56%, Shiv 55%, Yamato 55%, Grey Talon 54%. Worst: Lady Geist 41%,
    Ivy 43%, Kelvin 43%, Billy 45%, Haze 47%.'
  confidence: 0.63
  released_on: null
  provisional: false
Abrams:
  name: Abrams
  role: tank initiator
  archetypes:
  - tank/frontline
  - initiator
  tier: A
  trend: stable
  why: "Melee tank who still owns the routes ranged kits cannot contest \u2014 Tough\
    \ Crates and Barrel Mimics \u2014 and the patch's in-fight props (Torment Pulse\
    \ +4% melee resist, Battle Vest 18->22%, Bullet Lifesteal) suit his brawl better\
    \ than his old aura did. Hunter's Aura's LOS gate is the cost: it no longer shreds\
    \ through walls on the Shoulder Charge approach, so his engage pays one window\
    \ later than it used to."
  core_items:
  - Close Quarters
  - Monster Rounds
  - Melee Lifesteal
  - Stalker
  - Melee Charge
  - Bullet Resist Shredder
  - Hunter's Aura
  - Extra Regen
  - Warp Stone
  - Duration Extender
  - Dispel Magic
  - Superior Duration
  - Phantom Strike
  - Spirit Resilience
  build_variants:
  - Melee brawler (gun)
  - CC/sustain tank (spirit)
  enabled_by:
  - gun-cycle change (dashes/light melee no longer break gun cycle)
  - melee core -> cheap heavy-melee access to Tough Crates (58 souls) and Barrel Mimics,
    which punish squishy clearers but not his Siphon sustain
  - parry-cooldown change makes dives on him riskier
  - Infernal Resilience T3 buff
  - Fortitude max-health regen 2->2.25% (09-16)
  - early-tempo/early-snowball meta
  - core tank items untouched
  - Rem (heal enabler)
  countered_by:
  - Decay / anti-heal stacking
  - kiting mobile gun carries (Vyper, Wraith)
  - spirit burst (Celeste)
  - Shiv (anti-tank bruiser)
  - Ivy (peel/slow)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): base gun damage +5% and
    Siphon Life T3 +18->+22 DPS are small fight-length gains, but the Shoulder Charge
    fix removes his free hold on enemies who never hit a wall; Hunter''s Aura is now
    LOS-gated, so Battle Vest/Bullet Lifesteal (which never turn off) compete for
    the same slot.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Barrel Mimics convert breakable-chaining
    into a sustain check his heavy-melee + Siphon core passes, making the uncontestable
    crate route safer than it is for squishy gun clearers.

    Paint the Town (10-16, indirect): his melee core remains the cheap route into
    the Haunt/crate farm and the objective-parry change keeps dives on him risky;
    frontline up, anti-tank Shiv his real counter.'
  builds:
  - name: Melee brawler (gun)
    damage: gun
    core_items:
    - Close Quarters
    - Monster Rounds
    - Melee Lifesteal
    - Stalker
    - Melee Charge
    - Battle Vest
    - Bullet Resist Shredder
    - Hunter's Aura
    popularity: primary
    notes: "Still the ~80-90% default: cheap Close Quarters/Monster Rounds spike the\
      \ early melee trade, then Battle Vest (18->22% weapon damage) carries the brawl\
      \ while Hunter's Aura is taken later \u2014 its new LOS gate means it no longer\
      \ pays before contact, which is exactly the approach distance he buys tank stats\
      \ to survive."
  - name: CC/sustain tank (spirit)
    damage: spirit
    core_items:
    - Extra Regen
    - Warp Stone
    - Duration Extender
    - Dispel Magic
    - Superior Duration
    - Phantom Strike
    - Spirit Resilience
    popularity: secondary
    notes: Late-game defensive layer (avg buy 17-26m) that extends Seismic Impact/Siphon
      Life with Superior Duration + Duration Extender and blinks him onto targets
      via Warp Stone/Phantom Strike; the answer to being kited and anti-healed.
  matchups:
    beats:
    - Venator
    - Mo & Krill
    - Shiv
    - Grey Talon
    - Paradox
    loses_to:
    - Seven
    - Nurse Harrow
    - Lady Geist
    - Vindicta
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    63%, Mo & Krill 62%, Shiv 58%, Grey Talon 56%, Paradox 55%. Worst: Seven 43%,
    Nurse Harrow 43%, Lady Geist 44%, Vindicta 47%, Holliday 48%.'
  confidence: 0.7
  released_on: null
  provisional: false
Wraith:
  name: Wraith
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: B
  trend: falling
  why: 'Fire-rate gun carry with a high floor and no growth path: the 09-16 spirit
    on-hit gutting pushed her fully onto fire-rate M1, and this patch only trims her
    Card Trick heal 60->45 and Project Mind (46->50s, initial cast 0.75->1s) without
    touching the gun core. Cheap anti-gun defence got better in the same patch (Bullet
    Resilience 30->35%, Return Fire''s 10% bullet resist now on the tooltip), so she
    outclasses no one in her slot.'
  core_items:
  - Monster Rounds
  - Quicksilver Reload
  - Rapid Rounds
  - Extra Spirit
  - Swift Striker
  - Surge of Power
  - Dispel Magic
  - Ricochet
  - Spirit Lifesteal
  build_variants:
  - Spirit on-hit
  - Sustain gun
  enabled_by:
  - Ricochet
  - Quicksilver Reload
  - Abrams
  - Mo & Krill
  countered_by:
  - Plated Armor
  - Yamato
  - Silver
  - Paige
  - Sinclair
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Card Trick heal 60->45\
    \ and Project Mind 46->50s with a slower 0.75->1s initial cast trim the only sustain\
    \ and the repositioning her survival plan runs on; her fire-rate gun core (Monster\
    \ Rounds/Quicksilver Reload/Rapid Rounds/Swift Striker/Ricochet) is untouched.\n\
    09-16: Card Trick heal 75->60, heal scaling 0.75->0.5, resist shred -8->-7% (T3\
    \ -5->-4%), T3 slow +20->+15%; Mercurial Magnum + Spiritual Overflow gutted and\
    \ Plated Armor now blanks Full Auto spirit damage \u2014 on-hit-spirit core weakened,\
    \ lean pure gun.\nCreator-cited Capacitor/Slowing Hex appear in none of the top-15\
    \ item slots; usage says the real core was spirit on-hit (Quicksilver Reload 100%,\
    \ Mercurial Magnum 93%) \u2014 Magnum now weakened."
  builds:
  - name: Gun carry (pure gun)
    damage: gun
    core_items:
    - Monster Rounds
    - Quicksilver Reload
    - Rapid Rounds
    - Swift Striker
    - Surge of Power
    - Ricochet
    popularity: primary
    notes: 'Post-09-16 rebuild: the Mercurial Magnum / on-hit-spirit package is weakened
      (Magnum base 25->20% and scaling 0.49->0.38, Spiritual Overflow nerfed, Plated
      Armor now blanks Full Auto''s spirit damage), so stack fire rate and gun damage
      instead of spirit procs; Quicksilver Reload (100% share) is still the signature
      early buy and Ricochet still turns her into an AoE-delete.'
  - name: Sustain gun
    damage: gun
    core_items:
    - Rapid Rounds
    - Swift Striker
    - Dispel Magic
    - Spirit Lifesteal
    popularity: secondary
    notes: Fire-rate gun line with Dispel Magic (85%) and Spirit Lifesteal (53% item
      WR) to survive being focused; take it when you're the dive target, not when
      you're free-hitting.
  matchups:
    beats:
    - Calico
    - Infernus
    - Paradox
    - Mina
    - Shiv
    loses_to:
    - Baba
    - Apollo
    - Vyper
    - Lady Geist
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Calico
    56%, Infernus 56%, Paradox 56%, Mina 55%, Shiv 53%. Worst: Baba 36%, Apollo 42%,
    Vyper 43%, Lady Geist 44%, Kelvin 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Paradox:
  name: Paradox
  role: pick/sniper initiator
  archetypes:
  - burst caster
  - initiator
  - poke/siege
  tier: D
  trend: stable
  why: 'Carbine pick/sniper who traded pick quality for frequency: Paradoxical Swap
    at 95s buys her an extra pick per fight cycle, but Express Shot -5% secondary
    fire and HVR 60->45% velocity weaken the crit-carbine burst that pick converts.
    The ability-burst line gains relative value over the crit line; anything that
    closes distance still kills her.'
  core_items:
  - Restorative Shot
  - Headshot Booster
  - High-Velocity Rounds
  - Headhunter
  - Long Range
  - Sharpshooter
  - Express Shot
  - Slowing Hex
  - Mystic Burst
  - Tankbuster
  - Compress Cooldown
  build_variants:
  - Carbine sniper
  - Ability burst
  - Echo Shard bomb
  enabled_by:
  - Slowing Hex
  - Time Wall
  - Tankbuster
  - Dynamo
  - Mo & Krill
  - instant casts (carbine->swap combo fires on input, not the next window)
  - Paradoxical Swap cooldown 110->95s
  - new districts/hiding spots (roamer pick setups; ahead of Bebop)
  countered_by:
  - Yamato
  - Lash
  - Holliday
  - cleanse/dispel
  - Veil Walker
  - range denial
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Paradoxical Swap 110->95s\
    \ adds a pick per fight cycle; Express Shot -5% secondary-fire damage and HVR\
    \ velocity 60->45% cut the carbine crit burst \u2014 ability burst (Slowing Hex/Compress\
    \ Cooldown/Tankbuster) now outranks the HVR/Express Shot crit line.\nShh... This\
    \ Won't Hurt a Bit. (10-20, indirect): instant casts tighten her carbine->swap\
    \ combo, and Barrel Mimics leave squishy crate clearers stationary for picks;\
    \ mobile divers still close on her.\nPaint the Town (10-16, indirect): new districts,\
    \ more hiding spots and Steam-Vent invisibility sharpen her roamer pick setups\
    \ and keep her ahead of Bebop in that slot; the sniper line still folds to mobile\
    \ divers."
  builds:
  - name: Carbine sniper
    damage: gun
    core_items:
    - Restorative Shot
    - Headshot Booster
    - High-Velocity Rounds
    - Headhunter
    - Long Range
    - Sharpshooter
    - Express Shot
    popularity: primary
    notes: Stack weapon range and headshot damage and farm picks off Kinetic Carbine
      at max range; Headhunter/Express Shot reward carbine crits.
  - name: Ability burst
    damage: spirit
    core_items:
    - Slowing Hex
    - Mystic Burst
    - Tankbuster
    - Compress Cooldown
    popularity: secondary
    notes: Pulse Grenade + carbine spirit burst, Compress Cooldown to cycle Time Wall/Swap,
      Tankbuster for %HP damage into tanks; Slowing Hex sets up picks and peels dives.
  - name: Echo Shard bomb
    damage: hybrid
    core_items:
    - Echo Shard
    popularity: niche
    notes: The old double-bomb/swap combo build; usage data no longer shows Echo Shard
      in the top 15, so treat this as a personal-choice line, not the mainstream path.
  matchups:
    beats:
    - Pocket
    - Grey Talon
    - Infernus
    - Venator
    - Vindicta
    loses_to:
    - Baba
    - Kelvin
    - Seven
    - Graves
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    54%, Grey Talon 53%, Infernus 53%, Venator 53%, Vindicta 53%. Worst: Baba 38%,
    Kelvin 39%, Seven 40%, Graves 42%, Lady Geist 42%.'
  confidence: 0.72
  released_on: null
  provisional: false
Haze:
  name: Haze
  role: gun carry
  archetypes:
  - gun carry
  tier: S
  trend: stable
  why: "Tempo gun carry whose own damage is untouched \u2014 Fixation still decides\
    \ her games \u2014 but the answers to it got cheaper: Return Fire now returns\
    \ Fixation damage on frontline tanks who already bought it, Bullet Resilience\
    \ is 30->35%, and Smoke Bomb T3 no longer dispels undispellable debuffs. Same\
    \ carry, one fewer escape and a real counter-slot on the enemy front line."
  core_items:
  - Extra Spirit
  - Rapid Rounds
  - Active Reload
  - Swift Striker
  - Surge of Power
  - Tesla Bullets
  - Ricochet
  - Burst Fire
  - Capacitor
  build_variants:
  - Gun carry (Fixation)
  - Ricochet AoE / late pivot
  enabled_by:
  - Fixation buff (headshot stacks 2->3, higher T3 weapon scaling)
  - tempo meta (comeback souls gutted, lane win converts)
  - gun-cycle smoothing (dash/light melee no longer break gun cycle)
  - Ricochet farm
  countered_by:
  - Plated Armor (gun resist)
  - CC lockdown
  - mobile dive (Holliday, Calico, Yamato)
  - lane bullies (Paige, Apollo)
  - Celeste burst
  - weak T4 gun items (Ricochet/Capacitor)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Smoke Bomb T3 no longer\
    \ dispels undispellable debuffs (e.g. Specter Crash), and Return Fire now returns\
    \ Fixation damage plus shows its 10% bullet resist on the tooltip, handing frontline\
    \ tanks the anti-Haze slot they were already buying; Bullet Resilience 30->35%\
    \ adds a second cheap answer.\n09-16 (indirect): Plated Armor's on-hit fix now\
    \ blanks Tesla Bullets spirit damage, weakening her Ricochet/Tesla late pivot.\n\
    Role reframed per reader: farm-carry is meta-dependent, not her identity \u2014\
    \ historically a Smoke Bomb roamer/ganker on isolated targets, and T4 weakness\
    \ gates the late-scaler label."
  builds:
  - name: Gun carry (Fixation)
    damage: gun
    core_items:
    - Extra Spirit
    - Rapid Rounds
    - Active Reload
    - Swift Striker
    - Surge of Power
    - Burst Fire
    popularity: primary
    notes: "Default build: cheap early attack speed/reload items (buy_min 3.6-8.3)\
      \ land Fixation headshots faster, then Surge of Power/Burst Fire convert a lane\
      \ lead into single-target kills \u2014 pick it from a winning or even lane."
  - name: Ricochet AoE / late pivot
    damage: gun
    core_items:
    - Tesla Bullets
    - Ricochet
    - Capacitor
    popularity: secondary
    notes: Late waveclear/clustered-fight pivot (buy_min 17-22, ~55% Ricochet share);
      it farms well but lives on the weak T4 gun items that stop her scaling, so it
      is a fallback when the game stretches, not a win condition.
  matchups:
    beats:
    - Shiv
    - Calico
    - Silver
    - Victor
    - Pocket
    loses_to:
    - Lady Geist
    - Baba
    - Vyper
    - Nurse Harrow
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 56%,
    Calico 56%, Silver 56%, Victor 55%, Pocket 55%. Worst: Lady Geist 41%, Baba 43%,
    Vyper 45%, Nurse Harrow 46%, Kelvin 47%.'
  confidence: 0.68
  released_on: null
  provisional: false
Bebop:
  name: Bebop
  role: hook initiator
  archetypes:
  - initiator
  - burst caster
  tier: C
  trend: falling
  why: "Single-target hook initiator whose one job \u2014 punishing a body standing\
    \ in lane \u2014 is worth less every patch: souls sit in spread corridors, Steam\
    \ Vents hand hooked targets a disengage his combo cannot chase, and Paradox owns\
    \ the roamer slot. His Veil Walker is still stripped and the farm economy gives\
    \ a hook nothing to punish."
  core_items:
  - Headshot Booster
  - Spirit Strike
  - Slowing Hex
  - Veil Walker
  - Headhunter
  - Spirit Snatch
  - Stalker
  - Fleetfoot
  - Siphon Bullets
  build_variants:
  - Hook combo
  - Gun
  - Beam/spirit burst
  enabled_by:
  - hook pick potential
  - Slowing Hex
  - Spirit Snatch
  - Veil Walker
  - tempo/early-snowball meta
  countered_by:
  - Billy
  - Kelvin
  - Dynamo
  - burst-proof tanks (Abrams, Mo & Krill)
  - cleanse/dispel items
  last_changed_patch: null
  notes: 'Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give every
    hooked target a free disengage he cannot chase, and a spread corridor farm offers
    a single-target hook nothing to punish.

    Paint the Town (10-16, indirect): a single-target hook cannot punish Haunt/crate
    routing, contested Soul Bags only partly extend his fights, and the roamer slot
    has tilted to Paradox.

    City Never Sleeps: no direct line; the farm/sustain economy plus Paradox''s rise
    down-rank him in the roamer slot.'
  builds:
  - name: Hook combo
    damage: hybrid
    core_items:
    - Headshot Booster
    - Spirit Strike
    - Slowing Hex
    - Veil Walker
    - Headhunter
    - Spirit Snatch
    popularity: primary
    notes: 'The default Bebop: hook into Slowing Hex, then Sticky Bomb/uppercut burst
      while Veil Walker covers the dive; buys a gun T1 (Headshot Booster) in lane
      but the pick tools are spirit-tagged.'
  - name: Gun
    damage: gun
    core_items:
    - Headshot Booster
    - Stalker
    - Headhunter
    - Fleetfoot
    - Siphon Bullets
    popularity: secondary
    notes: Right-click DPS behind hook lockdown; creators call it the strongest build,
      but only Headshot Booster/Headhunter reach the share of the combo core, so the
      data ranks it second.
  - name: Beam/spirit burst
    damage: spirit
    core_items:
    - Spirit Strike
    - Slowing Hex
    - Spirit Snatch
    - Siphon Bullets
    popularity: niche
    notes: Hyper Beam-focused spirit burst; creators flag it as easily counterable,
      and it only scales late off Siphon Bullets (28.5 min), so few commit to it.
  matchups:
    beats:
    - Mo & Krill
    - Pocket
    - Venator
    - Mina
    - Apollo
    loses_to:
    - Lady Geist
    - Nurse Harrow
    - Paige
    - Kelvin
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mo & Krill
    58%, Pocket 55%, Venator 53%, Mina 53%, Apollo 52%. Worst: Lady Geist 39%, Nurse
    Harrow 44%, Paige 45%, Kelvin 46%, Seven 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Grey Talon:
  name: Grey Talon
  role: poke/siege carry
  archetypes:
  - poke/siege
  - gun carry
  tier: C
  trend: falling
  why: 'Sub-50% poke carry with no camp or crate route: Steam Vents give divers free
    invisibility onto an immobile flyer, and Healing Snacks blunt the chip he converts
    into lane leads. Air-drag and Silver''s bola are unchanged, so C holds.'
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Mystic Burst
  - Extra Charge
  - Long Range
  - Sharpshooter
  - Improved Spirit
  - Boundless Spirit
  - Tankbuster
  - Rapid Recharge
  build_variants:
  - "Hybrid owl (gun lane \u2192 spirit execute)"
  - Spirit charge/burst
  - Gun carry
  enabled_by:
  - Sharpshooter (weapon scaling)
  - Extra Charge + Rapid Recharge (Rain of Arrows/charge uptime)
  - long-range poke teammates (Vindicta, McGinnis)
  countered_by:
  - Lash
  - Wraith
  - Paradox
  - Haze
  - Silver (Weighted Bola anti-air)
  - air-drag slows (09-16)
  last_changed_patch: null
  notes: "Shh... This Won't Hurt a Bit. (10-20, indirect): Steam Vents give roamers\
    \ a free approach on an immobile flyer, and Healing Snacks blunt the poke he turns\
    \ into lane leads; no camp or crate route suits him.\nPaint the Town (10-16, indirect):\
    \ flyer tax unchanged (air-drag slows, Silver's Weighted Bola) and rising Lash\
    \ (36% for Grey Talon) is his worst lane \u2014 stays C.\nFlyer penalty applied\
    \ per reader correction \u2014 09-16 air-drag slow and Silver's Weighted Bola\
    \ both count against him."
  builds:
  - name: "Hybrid owl (gun lane \u2192 spirit execute)"
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Mystic Burst
    - Long Range
    - Extra Charge
    - Sharpshooter
    - Improved Spirit
    - Boundless Spirit
    popularity: primary
    notes: "Opens with cheap weapon items to win lane, then stacks spirit/charge to\
      \ scale Rain of Arrows and the Guided Owl execute \u2014 the standard line,\
      \ and what vegas described."
  - name: Spirit charge/burst
    damage: spirit
    core_items:
    - Mystic Burst
    - Extra Charge
    - Improved Spirit
    - Extra Spirit
    - Compress Cooldown
    - Rapid Recharge
    - Tankbuster
    - Boundless Spirit
    popularity: secondary
    notes: "Charge-reset spam (Extra Charge, Rapid Recharge, Compress Cooldown) maximizes\
      \ Rain of Arrows/snare uptime and burst \u2014 best into grouped or tanky teams,\
      \ worst when dove."
  - name: Gun carry
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Long Range
    - Sharpshooter
    - Swift Striker
    popularity: niche
    notes: Pure weapon scaling with no charge investment; only correct if the lane
      is free and the enemy can't close distance, which is rare at high rank.
  matchups:
    beats:
    - Venator
    - Shiv
    loses_to:
    - Lady Geist
    - Ivy
    - Abrams
    - Holliday
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    53%, Shiv 51%. Worst: Lady Geist 40%, Ivy 41%, Abrams 44%, Holliday 44%, Kelvin
    44%.'
  confidence: 0.55
  released_on: null
  provisional: false
Ivy:
  name: Ivy
  role: support/healer
  archetypes:
  - support/healer
  tier: A
  trend: stable
  why: "Still the best peel in the game (Stone Form i-frame/stun) and a 53.7% WR support;\
    \ the 10-30 anti-heal stack that crushed tethers is capped (4-stack 82.2%->72%),\
    \ so her heal path isn't dead \u2014 but Healing Booster/Healing Nova nerfs remain\
    \ and Mo & Krill's buffs make displacement harder to heal through, so the gun\
    \ core is still the build to fund."
  core_items:
  - Monster Rounds
  - Extended Magazine
  - Titanic Magazine
  - Tesla Bullets
  - Active Reload
  - Capacitor
  - Extra Regen
  - Healbane
  - Healing Booster
  build_variants:
  - Gun Ivy (stat-check carry-support)
  - Heal / anti-heal support
  - Spirit AoE / control utility
  enabled_by:
  - frontline tanks (Abrams, Billy, Victor)
  - gun item core (Titanic Magazine, Tesla Bullets)
  - team sustain / tether
  - Air Drop map control
  - dive partners (Drifter, Venator) she can heal-tether
  countered_by:
  - anti-heal (Healbane)
  - mobile burst (Vyper, Yamato, Lash, Holliday)
  - displacement (Dynamo, Mo & Krill)
  - silence
  - grounding / air-drag slow (hits Air Drop)
  last_changed_patch: Minor Update - 09-16-2026
  notes: "Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ and 2-stack 57.8%->54.7% partially reverse the 10-30 tether-heal crush; one\
    \ Healbane on the team is now the right amount. Mo & Krill's Scorn/Burrow buffs\
    \ make his displacement harder to heal through.\nHalloween 2026 (indirect, item-driven):\
    \ Healbane now stacks across sources \u2014 the worst system change for tether\
    \ healing \u2014 Healing Booster lost its Extra Regen upgrade and +3 flat regen,\
    \ and Healing Nova moved to spirit scaling off her gun-first build. Skip the heal\
    \ package.\nShh... This Won't Hurt a Bit. (10-20, indirect): Healing Snacks plus\
    \ spread corridors cut the value of a grouped healer; districts pull her team\
    \ apart, so tether a frontline bruiser sweeping corridors instead of a lane partner."
  builds:
  - name: Gun Ivy (stat-check carry-support)
    damage: gun
    core_items:
    - Monster Rounds
    - Extended Magazine
    - Titanic Magazine
    - Tesla Bullets
    - Active Reload
    - Capacitor
    popularity: primary
    notes: 'Default slot: early mag/regen into Titanic + Tesla for sustained gun DPS,
      Capacitor late for the stun/utility spike.'
  - name: Heal / anti-heal support
    damage: hybrid
    core_items:
    - Extra Regen
    - Healbane
    - Healing Booster
    popularity: secondary
    notes: "Sustain package layered on the gun core \u2014 Healing Booster to amplify\
      \ her tether heals, Healbane to cut enemy healing; run when the enemy team has\
      \ real sustain or burst you can't out-trade."
  - name: Spirit AoE / control utility
    damage: spirit
    core_items:
    - Mystic Expansion
    - Bullet Resist Shredder
    - Superior Duration
    - Greater Expansion
    popularity: niche
    notes: Late pickups that widen Stone Form/Entangling Thorns and stretch the tether/ult;
      buy only when fights are clumped and you already have the gun core.
  matchups:
    beats:
    - Grey Talon
    - Drifter
    - Vindicta
    - Paige
    - Paradox
    loses_to:
    - Seven
    - Kelvin
    - Holliday
    - Nurse Harrow
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    59%, Drifter 58%, Vindicta 57%, Paige 57%, Paradox 57%. Worst: Seven 47%, Kelvin
    48%, Holliday 48%, Nurse Harrow 48%, Abrams 48%.'
  confidence: 0.62
  released_on: null
  provisional: false
Yamato:
  name: Yamato
  role: mobile burst assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: D
  trend: stable
  why: Still the camp-clear and objective-path champion, but Flying Slash 26->23m
    and Shadow Transformation at T2/160s cap her engage reach; Celeste's nerfs open
    one lane while Mo & Krill's Scorn/Burrow buffs keep the sustain tank that outlasts
    her burst.
  core_items:
  - Spirit Strike
  - Spirit Snatch
  - Mystic Shot
  - Restorative Shot
  - Healbane
  - Tankbuster
  - Mystic Reverb
  - Torment Pulse
  - Hunter's Aura
  build_variants:
  - on-hit spirit proc
  - late spirit burst
  - Refresher unstoppable
  enabled_by:
  - tempo meta
  - 09-16 buffs
  - Refresher
  - Spirit Snatch
  - Tankbuster + Mystic Reverb burst
  countered_by:
  - Counterspell
  - Dispel Magic
  - Abrams
  - Mo & Krill
  - Celeste
  - anti-heal (Healbane buyers)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '11-04: no direct change; Celeste''s silence/range/ult nerfs soften her worst
    lane, but Mo & Krill''s Scorn/Burrow buffs keep the sustain tank that outlasts
    her burst.

    Halloween 2026: Flying Slash 26->23m (T3 +15->+8m) with the mark visible on cast,
    Shadow Transformation 150->160s and moved to T2, Power Slash +6% spirit scaling.
    Hunter''s Aura LOS gate and Healbane kill-heal 275->170 trim her late spirit line;
    Torment Pulse +4% melee resist helps her commit.

    Shh... This Won''t Hurt a Bit. (10-20): Flying Strike creates paths against solid
    targets (turrets, Shrines, objectives) for extra mobility/objective access; parry
    no longer resets on objectives, so her Shrine/Walker dive is one-shot.'
  builds:
  - name: on-hit spirit proc
    damage: hybrid
    core_items:
    - Spirit Strike
    - Restorative Shot
    - Mystic Shot
    - Healbane
    - Spirit Snatch
    popularity: primary
    notes: 'The 82-93%-share backbone: spirit procs (Spirit Strike, Spirit Snatch)
      layered with weapon on-hits (Mystic Shot, Restorative Shot) that fire off her
      melee/ability weaving, with Healbane to cut bruiser sustain.'
  - name: late spirit burst
    damage: spirit
    core_items:
    - Spirit Snatch
    - Tankbuster
    - Mystic Reverb
    - Torment Pulse
    - Hunter's Aura
    popularity: secondary
    notes: "Post-20m spike: Tankbuster+Reverb turns her point-click into a 1,000+\
      \ delete; Torment Pulse/Hunter's Aura add shred and AoE. Luxury tier \u2014\
      \ Tankbuster's 39% share lands at a 25m average buy."
  - name: Refresher unstoppable
    damage: spirit
    core_items:
    - Refresher
    - Mystic Reverb
    - Tankbuster
    popularity: niche
    notes: 'Creator-favoured win-more package: Refresher into Unstoppable gives a
      long unstoppable window for urn/Rift fights, but it sits under the usage cutoff,
      so treat it as situational, not standard.'
  matchups:
    beats:
    - Shiv
    - Venator
    - Bebop
    - Mina
    - Paradox
    loses_to:
    - Vindicta
    - Lady Geist
    - Ivy
    - Holliday
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 57%,
    Venator 55%, Bebop 53%, Mina 52%, Paradox 52%. Worst: Vindicta 45%, Lady Geist
    45%, Ivy 46%, Holliday 47%, Abrams 47%.'
  confidence: 0.62
  released_on: null
  provisional: false
Lash:
  name: Lash
  role: mobile initiator
  archetypes:
  - mobile assassin
  - initiator
  tier: A
  trend: rising
  why: "Highest-pick S-tier initiator: his spirit stomp core is untouched, Grapple\
    \ T3 now adds +4m jump velocity, and Steam Vents now add +150% stamina regen \u2014\
    \ the dive-and-re-enter loop he wins on got more fuel. Silver and air-drag slows\
    \ remain the counter."
  core_items:
  - Mystic Burst
  - Extra Charge
  - Quicksilver Reload
  - Bullet Resist Shredder
  - Tankbuster
  - Headshot Booster
  - Recharging Rush
  - Headhunter
  - Sharpshooter
  build_variants:
  - Stomp spirit
  - Gun Lash
  - Bruiser flex
  enabled_by:
  - Ground Strike T3 scaling + per-meter damage buffs
  - Tempo meta (comeback souls gutted, early leads stick)
  - Mobility + CC kit (Grapple, Death Slam, Flog)
  - Extra Charge (near-mandatory spirit T1)
  countered_by:
  - Silver (Weighted Bola grounds/interrupts airborne engage)
  - Air-drag slows (new global slow-vs-air change)
  - 'Zone/anti-dive control: Dynamo, McGinnis, Seven'
  - Flog heal nerf + healing-item trims (Radiant Regeneration, Restorative Locket)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026: Grapple T3 adds +4m jump velocity; Steam Vents now add +150%\
    \ stamina regen, which feeds his dash-and-re-enter pattern. Spirit stomp core\
    \ untouched.\nShh... This Won't Hurt a Bit. (10-20, indirect): districts and Steam\
    \ Vents extend his dive routes beyond three lanes, and hub fights at Bell Tower/Sunken\
    \ Plaza concentrate teams into Ground Strike; objective parries no longer reset.\n\
    Paint the Town: no direct change; new districts/Steam Vents extend his dive routes\
    \ and the green-lane roof/tree keeps permanent lane high ground \u2014 still S."
  builds:
  - name: Stomp spirit
    damage: spirit
    core_items:
    - Mystic Burst
    - Extra Charge
    - Quicksilver Reload
    - Bullet Resist Shredder
    - Tankbuster
    popularity: primary
    notes: "Ground-Strike spam; the 09-16 T3 scaling/per-meter buffs made this the\
      \ best Lash \u2014 dump the stomp on a grouped team, reset with Grapple."
  - name: Gun Lash
    damage: gun
    core_items:
    - Headshot Booster
    - Recharging Rush
    - Headhunter
    - Sharpshooter
    popularity: secondary
    notes: The old standard (Recharging Rush -> Headhunter); nerfed for him on 09-16
      and called 'killed' by the newest creator, yet still near half of 30-day games.
  - name: Bruiser flex
    damage: hybrid
    core_items:
    - Extra Stamina
    - Stamina Mastery
    - Siphon Bullets
    - Dispel Magic
    popularity: niche
    notes: Stamina plus late Siphon Bullets turn him into a sustained dive bruiser;
      a shared defensive layer over either damage path, not a standalone build.
  matchups:
    beats:
    - Mina
    - Venator
    - Drifter
    - Grey Talon
    - Paige
    loses_to:
    - Lady Geist
    - Kelvin
    - Ivy
    - Bebop
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 58%,
    Venator 56%, Drifter 56%, Grey Talon 55%, Paige 55%. Worst: Lady Geist 40%, Kelvin
    48%, Ivy 48%, Bebop 49%, Seven 50%.'
  confidence: 0.6
  released_on: null
  provisional: false
Viscous:
  name: Viscous
  role: tank/enabler
  archetypes:
  - tank/frontline
  - support/healer
  tier: D
  trend: falling
  why: Splatter T1 and alt-fire growth give his lane poke real numbers, and Cube rescue
    gains from scheduled hub fights, but Mo & Krill's Scorn/Burrow/Combo buffs harden
    the frontline he already loses to and no post-patch win rate proves the 09-16
    cooldown/Cube trims are absorbed.
  core_items:
  - High-Velocity Rounds
  - Mystic Burst
  - Mystic Shot
  - Express Shot
  - Spirit Strike
  - Mystic Expansion
  - Spirit Snatch
  - Tankbuster
  - Superior Cooldown
  build_variants:
  - Spirit-hybrid Splatter/Punch
  - Cooldown Cube support
  enabled_by:
  - Cube rescue
  - Goo Ball T3 spirit scaling
  - Rem
  - Paige
  - tank-frontline comps (Billy, Apollo)
  countered_by:
  - Lash
  - Mo & Krill
  - Drifter
  - Silver (Weighted Bola)
  - tempo snowball meta
  - global slows (slow-as-CC)
  last_changed_patch: Minor Update - 09-16-2026
  notes: '11-04: no direct change; Mo & Krill''s Scorn 1.2x->1.3x, Burrow radius +0.5m
    and Combo HP 40->50 harden the frontline he already loses to.

    Halloween 2026: Splatter T1 +36->+45 damage and +5% alt-fire damage growth per
    boon, Goo Ball melee/Ethereal Shift exploit during cast delay fixed; Express Shot
    secondary-fire -5% sits in his core. Tier holds B.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Bell Tower''s spread vaults
    and four corridors suit Goo Ball traversal, and harder camps plus forced hub fights
    raise Cube rescue value.'
  builds:
  - name: Spirit-hybrid Splatter/Punch
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Mystic Burst
    - Mystic Shot
    - Express Shot
    - Spirit Strike
    - Mystic Expansion
    - Spirit Snatch
    - Tankbuster
    popularity: primary
    notes: Spirit-scaling Splatter and Puddle Punch poke carried by spirit-hybrid
      weapon items; his default lane-and-skirmish shell.
  - name: Cooldown Cube support
    damage: spirit
    core_items:
    - Sprint Boots
    - Veil Walker
    - Improved Spirit
    - Compress Cooldown
    - Superior Cooldown
    - Greater Expansion
    popularity: secondary
    notes: Cooldown-stacking enabler shell that maximizes Cube uptime and Goo Ball
      resets for coordinated rescue plays.
  matchups:
    beats: []
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 49%.'
  confidence: 0.55
  released_on: null
  provisional: false
Pocket:
  name: Pocket
  role: spirit carry
  archetypes:
  - spirit carry
  - burst caster
  - late scaler
  - mobile assassin
  tier: D
  trend: rising
  why: 'The economy flipped in his favour: comeback gold and deficit-scaled secure
    fund the slow Affliction ramp. Celeste''s silence/range/ult nerfs soften his worst
    lane, but he still folds to anything that out-ranges or sticks to a low-HP caster.'
  core_items:
  - Mystic Burst
  - Monster Rounds
  - Cold Front
  - Cultist Sacrifice
  - Dispel Magic
  - Majestic Leap
  - Mystic Expansion
  - Tankbuster
  - Superior Cooldown
  - Spirit Burn
  - Superior Duration
  - Greater Expansion
  build_variants:
  - Affliction spirit burst
  - Cloak skirmish
  enabled_by:
  - Affliction (win-condition DoT)
  - sidelane wave clear
  - Majestic Leap (engage/escape)
  - mobility cloak
  countered_by:
  - Counterspell (removes Affliction)
  - tempo comps (close the game before he scales)
  - roots/lockdown (Warden, Viscous slows)
  - burst that out-ranges him (Celeste)
  last_changed_patch: Minor Update - 07-28-2026
  notes: "11-04: no direct change; Celeste's silence T3 +1.25->+0.75s, Radiant Daggers\
    \ 30->25m and Shining Wonder 160->170s soften his worst lane.\nHalloween 2026\
    \ (indirect): the comeback levers (non-hero comeback cap 26->30%, tick souls to\
    \ the two poorest, deficit-scaled secure speed) reverse the premise of his B-falling\
    \ read \u2014 the farm bail-out now arrives before his Affliction spike. No core\
    \ item moved.\nChangelog: 09-16 - no direct line; 30-day usage shows no gun build\
    \ (Monster Rounds 92%, Cultist Sacrifice 93%), so the spirit stack stands."
  builds:
  - name: Affliction spirit burst
    damage: spirit
    core_items:
    - Mystic Burst
    - Cold Front
    - Tankbuster
    - Superior Cooldown
    - Spirit Burn
    - Superior Duration
    - Greater Expansion
    popularity: primary
    notes: "The default ranked build \u2014 burst plus duration to maximize Affliction's\
      \ DoT and Barrage; buy order Mystic Burst/Cold Front early, Tankbuster\u2192\
      Spirit Burn\u2192Superior Duration late (99% Mystic Burst, 95% Tankbuster)."
  - name: Cloak skirmish
    damage: hybrid
    core_items:
    - Monster Rounds
    - Cultist Sacrifice
    - Majestic Leap
    - Mystic Expansion
    - Dispel Magic
    popularity: secondary
    notes: "Farm-speed plus mobility/survivability splash \u2014 Monster Rounds/Cultist\
      \ Sacrifice to clear camps, Majestic Leap and Dispel Magic to engage or bail\
      \ out; taken when the enemy comp punishes the all-in."
  matchups:
    beats: []
    loses_to:
    - Kelvin
    - Lady Geist
    - Venator
    - Shiv
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Kelvin 33%, Lady Geist 37%, Venator 43%, Shiv 43%, Haze 45%.'
  confidence: 0.58
  released_on: null
  provisional: false
Mirage:
  name: Mirage
  role: split-push hybrid carry
  archetypes:
  - gun carry
  - split pusher
  - late scaler
  tier: D
  trend: falling
  why: 'Split-push hybrid the patch buried: souls moved off lanes into corridors and
    shared objectives, so sidelane pressure converts to less income, and Mo & Krill''s
    Scorn/Burrow/Combo buffs strengthen the silence-lock tank he already loses to.
    Farm corridors instead; Djinn''s Mark picks isolated camp clearers.'
  core_items:
  - Mystic Regeneration
  - Healbane
  - Compress Cooldown
  - Dispel Magic
  - Mystic Vulnerability
  - Toxic Bullets
  - Escalating Exposure
  - Monster Rounds
  - Kinetic Dash
  - Titanic Magazine
  - Ricochet
  build_variants:
  - Spirit-amp hybrid
  - Attack-speed gun
  - Echo Shard tornado
  enabled_by:
  - spirit-amp item core (Mystic Vulnerability, Escalating Exposure)
  - Dust Devil knock-up / untargetable
  - split-push map pressure
  countered_by:
  - CC/pick comps (Mo & Krill silence, Lash)
  - mobile bruisers and assassins (Yamato, Silver, Holliday)
  - ranged gun carries (Warden)
  - tempo/snowball meta
  last_changed_patch: Minor Update - 07-28-2026
  notes: "11-04: no direct change; Mo & Krill's Scorn/Burrow/Combo buffs strengthen\
    \ the silence-lock tank he already loses to; keep one Healbane, not two.\nShh...\
    \ This Won't Hurt a Bit. (10-20, indirect): souls moved off the lanes into corridors\
    \ and shared objectives, so split-push converts to less income; Steam Vents give\
    \ roamers a free approach on his map-play.\nPaint the Town: no direct change;\
    \ contested Soul Bags and earlier hub objectives worsen a slow split-pusher, and\
    \ rising M&K/Lash dive him off his map-play \u2014 beaten by the meta, not the\
    \ notes."
  builds:
  - name: Spirit-amp hybrid
    damage: hybrid
    core_items:
    - Mystic Regeneration
    - Healbane
    - Compress Cooldown
    - Dispel Magic
    - Mystic Vulnerability
    - Toxic Bullets
    - Escalating Exposure
    popularity: primary
    notes: 'The near-universal high-rank core (80-96% share): Mystic Regen + Healbane
      sustain into Compress Cooldown/Mystic Vulnerability spirit-amp on Fire Scarabs
      and Djinn''s Mark, with Toxic Bullets for gun; Escalating Exposure is the late
      capstone and correlates with his best item WR (50.8%).'
  - name: Attack-speed gun
    damage: gun
    core_items:
    - Monster Rounds
    - Kinetic Dash
    - Titanic Magazine
    - Ricochet
    popularity: secondary
    notes: "Gun/spread package at ~40-80% share (Ricochet 80%) for players leaning\
      \ on his gun and animation-cancel \u2014 late-scaling and therefore the half\
      \ of the kit the tempo meta punishes hardest."
  - name: Echo Shard tornado
    damage: spirit
    core_items:
    - Echo Shard
    - Scourge
    popularity: niche
    notes: The summer-2026 S-tier double-tornado build; 30-day high-rank usage shows
      it near-zero, so treat it as historical rather than a live option.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.6
  released_on: null
  provisional: false
Mina:
  name: Mina
  role: mobile spirit assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: D
  trend: stable
  why: 'Mobile burst assassin with good farm shape, but her single-target rotation
    still cannot kill the tank front line, and both worst matchups got harder: Mo
    & Krill''s Scorn/Burrow buffs and Ivy''s rebound from the anti-heal cap. Yamato
    still owns the mobile-burst niche.'
  core_items:
  - Extra Spirit
  - Mystic Burst
  - Quicksilver Reload
  - Mystic Expansion
  - Improved Spirit
  - Extra Stamina
  - Dispel Magic
  - Stamina Mastery
  - Tankbuster
  - Boundless Spirit
  - Spirit Shredder Bullets
  - Spirit Burn
  build_variants:
  - Spirit burst
  - Gun-weave shred
  enabled_by:
  - tempo/snowball meta (early mobile kills)
  - mobility + burst damage kit
  - spirit burst item curve (Mystic Burst, Boundless Spirit)
  - ult silence
  countered_by:
  - CC/lockdown (Mo & Krill, Billy, Victor)
  - sustain/healing (Ivy)
  - tank/bruiser frontline that survives her burst
  - Yamato (owns the mobile-assassin niche)
  last_changed_patch: Minor Update - 07-28-2026
  notes: '11-04: no direct change; Mo & Krill''s Scorn/Burrow buffs and Ivy''s rebound
    from the anti-heal stack cut harden her two worst matchups.

    10-20 Shh...: no direct change; grouped Haunt camps and new districts suit her
    AoE clear and dive routes, but the tank frontline she cannot kill got better.

    09-29 City Never Sleeps: no direct change; camp/uptime patch rewards grouped-camp
    AoE clear and new-district mobility, but her damage gap is unchanged.'
  builds:
  - name: Spirit burst
    damage: spirit
    core_items:
    - Extra Spirit
    - Mystic Burst
    - Quicksilver Reload
    - Mystic Expansion
    - Improved Spirit
    - Extra Stamina
    - Dispel Magic
    - Stamina Mastery
    - Tankbuster
    - Boundless Spirit
    popularity: primary
    notes: "Spirit-power burst with a near-universal stamina/dispel backbone (all\
      \ ~96-100% share) \u2014 dive a squishy carry and delete them before they react,\
      \ using Quicksilver Reload to cycle abilities through reloads and Dispel Magic\
      \ to clear the CC that otherwise ends her."
  - name: Gun-weave shred
    damage: hybrid
    core_items:
    - Quicksilver Reload
    - Spirit Shredder Bullets
    - Spirit Burn
    popularity: secondary
    notes: Adds spirit-shred and %HP burn so gun autos keep damage up between cooldowns;
      the minority path (~66% share) players take when the enemy stacks tank, though
      it still loses the tank matchup.
  matchups:
    beats:
    - Pocket
    - Grey Talon
    - Venator
    - Silver
    - Infernus
    loses_to:
    - Lady Geist
    - Seven
    - Apollo
    - Lash
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    55%, Grey Talon 53%, Venator 53%, Silver 51%, Infernus 51%. Worst: Lady Geist
    41%, Seven 41%, Apollo 42%, Lash 42%, Ivy 44%.'
  confidence: 0.7
  released_on: null
  provisional: false
Paige:
  name: Paige
  role: lane-winning support
  archetypes:
  - support/healer
  - lane bully
  tier: S
  trend: stable
  why: Still the best lane-winning support, but base bullet 35->32 is roughly a 9%
    lane cut and the comeback economy rescues the carry she used to snowball past.
    Healbane's multi-source cut weakens the stacked anti-heal teams used to answer
    her heals, so the conversion is less punished than on 10-30.
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extra Charge
  - Slowing Hex
  - Mystic Expansion
  - Knockdown
  - Superior Cooldown
  - Greater Expansion
  build_variants:
  - Tempo support
  - CC lockdown
  enabled_by:
  - 09-16 buffs (heavy melee spirit scaling; Captivating Read talents)
  - tempo / lane-wins meta
  - anti-flyer shifts (air-drag slows, Silver's Weighted Bola)
  - Billy/Abrams frontline partners
  - guaranteed crate routes from ~2:30 + Healing Snacks
  countered_by:
  - burst assassins (Yamato, Lash, Holliday)
  - Rem
  - Ivy
  - anti-heal (single-source Healbane, Toxic Bullets 40%, Crippling Headshot 40%)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-04: no direct change; multi-source Healbane cut (2-stack 57.8->54.7%,\
    \ 4-stack 82.2->72%) weakens the anti-heal answer to her heal shell.\n10-30 Halloween\
    \ + Gameplay Update: base bullet 35->32 (~9% lane cut; growth 0.52->0.61 pays\
    \ back later); HVR velocity 60->45 weakens her 1.2-min buy \u2014 Opening Rounds\
    \ before HVR is now the safer opener, and comeback gold blunts the lead she converts.\n\
    10-20 Shh...: no direct change; Healing Snacks let her lane pressure stick instead\
    \ of resetting on a recall, and lane-adjacent crate routes from ~2:30 pay the\
    \ lane winner immediately \u2014 S held."
  builds:
  - name: Tempo support
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Extra Charge
    - Slowing Hex
    - Mystic Expansion
    - Superior Cooldown
    - Greater Expansion
    popularity: primary
    notes: Cheap weapon T1/T2 win the lane (HVR 1.2m, Opening Rounds 4.6m), then spirit
      charges/cooldown/range spam Captivating Read and Plot Armor to snowball a carry.
  - name: CC lockdown
    damage: spirit
    core_items:
    - Slowing Hex
    - Knockdown
    popularity: secondary
    notes: Adds anti-mobility lockdown for pick comps; creator-flagged 'CC-slop,'
      and Knockdown's 50.8% WR (below her 52.7%) marks it as the weaker path.
  matchups:
    beats:
    - Bebop
    - Shiv
    - Billy
    - Mina
    - Wraith
    loses_to:
    - Ivy
    - Lash
    - Lady Geist
    - Holliday
    - Drifter
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    55%, Shiv 54%, Billy 54%, Mina 54%, Wraith 53%. Worst: Ivy 43%, Lash 45%, Lady
    Geist 46%, Holliday 48%, Drifter 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
The Doorman:
  name: The Doorman
  role: utility initiator
  archetypes:
  - initiator
  - burst caster
  tier: D
  trend: stable
  why: Popular but not-winning setup initiator (46.5% WR) whose Call Bell damage is
    fine but whose engage still arrives late; Luggage Cart T2 wall impact 75->90 gives
    the Bell Tower rope-kidnap real damage, yet tempo dive reaches him before the
    door is placed.
  core_items:
  - Mystic Burst
  - Extra Charge
  - Mystic Expansion
  - Rapid Recharge
  - Tankbuster
  - Boundless Spirit
  - Vortex Web
  - Slowing Hex
  - Veil Walker
  build_variants:
  - Bell carry (AoE spirit)
  - Kidnap / utility (Doorway pick)
  enabled_by:
  - Doorway isolate (answers Silver by removing the carry from a fight)
  - Bell Tower single rope + ~280 souls (Doorway kidnap)
  - AoE/charge spirit items (Mystic Expansion, Greater Expansion, Extra Charge)
  - high pick rate keeps a large coordinated-player base
  countered_by:
  - dive tempo (Yamato, Lash, Apollo, Holliday)
  - Doorway range cut 70->65m (08-12)
  - 'tempo meta: early snowball beats his delayed payoff'
  - Vortex Web/Slowing Hex being low-WR bait items
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "10-30 Halloween + Gameplay Update: Luggage Cart T2 wall impact 75->90 is\
    \ a real engage buff (T3 is tagged nerf while the number moves -15s->-18s \u2014\
    \ direction unclear, treat as neutral); Shadow Weave's 6s pre-stealth wind-up\
    \ slows the invis-kidnap line and does not help his setup.\n10-20 Shh...: no direct\
    \ change; Bell Tower's single rope + ~280 souls keeps the Doorway kidnap real\
    \ \u2014 pre-place the door at the base before roping up.\nPaint the Town: no\
    \ direct change; Bell Tower's single rope and ~280-soul payout give his Doorway\
    \ a real kidnap objective play, but tempo dive still beats his setup."
  builds:
  - name: Bell carry (AoE spirit)
    damage: spirit
    core_items:
    - Mystic Burst
    - Extra Charge
    - Mystic Expansion
    - Rapid Recharge
    - Tankbuster
    - Boundless Spirit
    popularity: primary
    notes: Extra charges + AoE expansion + cooldown turn Call Bell into the 50-70k
      damage build creators call the real one; highest-WR staples (Tankbuster 51.2%,
      Boundless Spirit 57.4%).
  - name: Kidnap / utility (Doorway pick)
    damage: spirit
    core_items:
    - Vortex Web
    - Slowing Hex
    - Veil Walker
    - Improved Spirit
    - Greater Expansion
    popularity: secondary
    notes: Doorway-isolate pick build; hit by the 09-16 Veil Walker rework (lost Sprint
      Boots + movespeed-on-break, weakening the escape). Its staples were already
      his worst-WR buys (Vortex Web 45.1%, Slowing Hex 45.3%), matching the creator
      'kidnap build is the noob trap' claim; Shadow Weave is the nominal invis replacement
      but he gains far less from it than a gun carry.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.55
  released_on: null
  provisional: false
Billy:
  name: Billy
  role: tank/frontline
  archetypes:
  - tank/frontline
  - lane bully
  tier: C
  trend: stable
  why: Lane-bully frontline whose all-in got a longer, bigger durability window (Rising
    Ram T3 +10%->+15% max HP for 16s->20s) plus a 25s Blasted cooldown, and the melee-front
    archetype is up on Torment Pulse's +4% melee resist; he still bleeds to anti-tank
    Shiv and to ranged kiting, and the new tick-soul economy trims the lane lead he
    snowballs.
  core_items:
  - Spirit Snatch
  - Stalker
  - Close Quarters
  - Monster Rounds
  - Grit
  - Spirit Shielding
  - Spirit Strike
  - Bullet Resist Shredder
  - Slowing Hex
  build_variants:
  - Melee-range hybrid bruiser
  - Spirit shred/slow bruiser
  enabled_by:
  - 09-16 tempo patch (lane leads snowball)
  - Spirit Snatch
  - untouched core tank/Vitality items
  - lane-bully meta
  - Torment Pulse +4% melee resist (AoE aura gains in exactly the corridor/melee fights
    he starts)
  - anti-tank counter Shiv hit by Radiant Regeneration's in-combat gate and Healbane
    kill-heal 275->170
  - Lifestrike melee-heal + flyer-dragging slow buff (low confidence - item sits outside
    his top-15 30-day buys)
  - Fortitude regen buff
  countered_by:
  - "anti-tank bruisers (Shiv \u2014 softened by the Radiant Regeneration trim)"
  - stacking anti-heal (multi-source Healbane, Toxic Bullets 40%)
  - kiting / sustained ranged gun (Seven; Warden's HVR velocity 60->45 and Shadow
    Weave rework make that lane softer)
  - sustain-peel (Ivy)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '10-30 Halloween + Gameplay Update: Rising Ram T3 +10%->+15% max HP for 16s->20s
    and Blasted 27->25s; Torment Pulse +4% melee resist plus the Radiant Regeneration/Healbane
    trims on Shiv help, but tick souls to the two poorest blunt the lane lead he converts
    and Spirit Shielding''s -3% spirit resist taxes his shred build.

    10-20 Shh...: no direct change; harder Haunt camps reward sustained frontline
    presence, but Mo & Krill still owns the front-line slot and ranged corridor clear
    beats his all-in.

    10-16 Paint the Town: no direct change; behavior-varied Haunt camps and contested
    soul sources reward sustained presence, so his lane-bully all-in fits the economy
    less.'
  builds:
  - name: Melee-range hybrid bruiser
    damage: hybrid
    core_items:
    - Close Quarters
    - Monster Rounds
    - Grit
    - Stalker
    - Spirit Snatch
    popularity: primary
    notes: Closes distance early and brawls with point-blank gun + melee, then Spirit
      Snatch (95% buy) converts lane kills into the HP buffer that lets him front-line.
  - name: Spirit shred/slow bruiser
    damage: spirit
    core_items:
    - Spirit Shielding
    - Spirit Strike
    - Bullet Resist Shredder
    - Slowing Hex
    - Spirit Snatch
    popularity: secondary
    notes: Spirit-damage variant that shreds and slows to stay glued to squishy carries;
      pick it when the enemy frontline, not their backline, is the problem.
  matchups:
    beats:
    - Venator
    - Vindicta
    - Drifter
    - Shiv
    - Grey Talon
    loses_to:
    - Kelvin
    - Seven
    - Lash
    - Paige
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    57%, Vindicta 55%, Drifter 55%, Shiv 54%, Grey Talon 54%. Worst: Kelvin 45%, Seven
    46%, Lash 46%, Paige 46%, Holliday 47%.'
  confidence: 0.58
  released_on: null
  provisional: false
Apollo:
  name: Apollo
  role: lane bully initiator
  archetypes:
  - lane bully
  - initiator
  - tank/frontline
  tier: B
  trend: rising
  why: Riposte now disarms gun carries and holds 0.1s longer, so his parry punish
    converts picks instead of just interrupting; Itani Lo Sahn T3 +60% adds burst.
    Still an immobilize, not a stun, so channeled ults do not break.
  core_items:
  - Extra Regen
  - Mystic Burst
  - Extra Spirit
  - Mystic Expansion
  - Spirit Strike
  - Improved Spirit
  - Spirit Snatch
  - Boundless Spirit
  - Tankbuster
  - Restorative Locket
  - Healbane
  - Dispel Magic
  build_variants:
  - Spirit bruiser
  - Spirit support/utility
  - Cooldown scaling
  enabled_by:
  - economy/tempo patch (09-16)
  - comeback-soul gutting
  - early-Rift resist nerf
  - Riposte reliability + 1.5s disable (dash fixes, CC refunds)
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04: Riposte Pommel Hit adds a disarm, T2 +0.6->+0.7s; Itani Lo Sahn T3\
    \ +50->+60%; Pummel ends the target's preexisting parry (wording unclear). Still\
    \ an immobilize, not a stun.\n10-30 Halloween + Gameplay Update: Riposte Pommel\
    \ Hit is now an immobilize + parry disable, not a stun \u2014 0.8->1.5s (T2 +0.4->+0.6s)\
    \ with dash reliability fixes and CC refunds on Flawless Advance/Itani Lo Sahn.\
    \ He loses the channel interrupt (Seven/Bebop/Harrow ults) and Healing Booster's\
    \ gutting thins his sustain; S held, trend rising -> stable.\n10-20 Shh...: no\
    \ direct change; lane pressure converts into lane-adjacent crate routes and Healing\
    \ Snacks, but the objective-parry change makes the Guardian dive a one-shot decision\
    \ \u2014 S held."
  builds:
  - name: Spirit bruiser
    damage: spirit
    core_items:
    - Extra Regen
    - Mystic Burst
    - Extra Spirit
    - Mystic Expansion
    - Spirit Strike
    - Improved Spirit
    - Restorative Locket
    - Spirit Snatch
    - Boundless Spirit
    - Tankbuster
    popularity: primary
    notes: Lane-phase spirit poke into flat spirit burst; Healing Booster is out of
      the shell now that it lost Extra Regen and its +3 flat regen, so Restorative
      Locket carries the sustain instead. Boundless Spirit and Tankbuster are late-game
      luxuries (buy_min 22+), not lane items.
  - name: Spirit support/utility
    damage: spirit
    core_items:
    - Restorative Locket
    - Healbane
    - Dispel Magic
    popularity: secondary
    notes: Team-fight sustain and debuff-clear package that matches the older 'unkillable
      with Locket + Dispel' read; buy when fights are extended or the enemy has debuffs/heal
      to answer.
  - name: Cooldown scaling
    damage: spirit
    core_items:
    - Compress Cooldown
    - Superior Cooldown
    popularity: niche
    notes: Late CDR pivot; these have the best item WRs on the board (Superior Cooldown
      55.6%) but low share, so it is a win-more when games run long.
  matchups:
    beats:
    - Mina
    - Wraith
    loses_to:
    - Lady Geist
    - Holliday
    - Haze
    - Drifter
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 58%,
    Wraith 58%. Worst: Lady Geist 36%, Holliday 44%, Haze 46%, Drifter 46%, Lash 47%.'
  confidence: 0.6
  released_on: null
  provisional: false
Silver:
  name: Silver
  role: gun tank carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: D
  trend: stable
  why: Front-line gun tank still carried by tempo and Weighted Bola anti-air, but
    Hunter's Aura now needs line of sight and Spirit Shielding lost 3% resist, so
    her clumped-fight shred and defensive layer are both thinner; Point Blank is now
    a real damage slot because Go For The Throat counts it.
  core_items:
  - Restorative Shot
  - Melee Lifesteal
  - Stalker
  - Grit
  - Point Blank
  - Hunter's Aura
  - Spirit Shielding
  - Cold Front
  - Slowing Hex
  - Mystic Burst
  - Tankbuster
  - Unstoppable
  build_variants:
  - Gun tank
  - Utility/anti-CC bruiser
  enabled_by:
  - frontline/tank archetype up (Heavy-Melee Cauldrons, Healing Snacks 10->14%)
  - Weighted Bola grounded interrupt (anti-air)
  - gun-cycle smoothing (dash/light melee don't break cycle)
  - health/boon and sprint buffs
  - front-line initiators who start fights for her (Dynamo, Apollo, Lash)
  countered_by:
  - CC/debuff spam (Mo & Krill, Bebop, Paradox, The Doorman)
  - kiting and slows
  - anti-heal stacking (Decay -55%, Toxic Bullets 40%, Healbane) vs her Melee Lifesteal/Restorative
    Shot sustain
  - anti-tank bruisers (Shiv) and enemy Tankbuster buyers
  - Hunter's Aura no longer shreds through walls; Spirit Shielding 18->15%
  - matches up badly vs Lash and Drifter
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '10-30 Halloween + Gameplay Update: S -> A. Hunter''s Aura now requires line
    of sight (no through-wall shred) and Spirit Shielding 18->15% trim her core slots;
    anti-heal stacking attacks her Melee Lifesteal/Restorative Shot. Offsets: Go For
    The Throat now counts Point Blank/Opening Rounds, Point Blank slow 2->2.5s, Bola
    grounding fixes, and Rat King''s nerf eases her worst matchup.

    10-16 Paint the Town: no direct change; the contested, earlier soul economy rewards
    her front-line tempo and Weighted Bola anti-air, so tier S holds.

    09-29 City Never Sleeps: no direct change; the frontline/tank archetype is up,
    but the move from lane tempo to farm-route tempo is roughly neutral for a lane-fight
    gun tank, and heavy-melee crate routes need a heavy melee she does not build toward
    (peercontent, low confidence).'
  builds:
  - name: Gun tank
    damage: gun
    core_items:
    - Restorative Shot
    - Melee Lifesteal
    - Stalker
    - Grit
    - Point Blank
    - Hunter's Aura
    - Spirit Shielding
    popularity: primary
    notes: "The default shell \u2014 lane-sustain bruiser (97% Stalker, 96% Melee\
      \ Lifesteal, 90% Restorative Shot) that scales into a front-line DPS tank. Point\
      \ Blank is now a core slot: its slow extends to 2.5s and its weapon damage feeds\
      \ Go For The Throat. Delay Hunter's Aura \u2014 it no longer shreds through\
      \ walls, so it is an LOS-fight item only."
  - name: Utility/anti-CC bruiser
    damage: hybrid
    core_items:
    - Cold Front
    - Slowing Hex
    - Mystic Burst
    - Tankbuster
    - Unstoppable
    popularity: secondary
    notes: "Splashes spirit chip and CC between gun cycles and stacks anti-CC when\
      \ you must survive the frontline \u2014 Unstoppable (42% share, 49.5% WR) and\
      \ Debuff Reducer are the highest-WR items on her."
  matchups:
    beats:
    - Drifter
    - Wraith
    - Paradox
    loses_to:
    - Lady Geist
    - Haze
    - Holliday
    - Mina
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    54%, Wraith 52%, Paradox 51%. Worst: Lady Geist 37%, Haze 44%, Holliday 45%, Mina
    49%, Bebop 49%.'
  confidence: 0.62
  released_on: null
  provisional: false
Celeste:
  name: Celeste
  role: spirit burst carry
  archetypes:
  - spirit carry
  - burst caster
  - mobile assassin
  - late scaler
  tier: D
  trend: falling
  why: "Flying spirit burster whose pick tools all shrank \u2014 silence T3 +1.25->+0.75s,\
    \ Radiant Daggers 30->25m, Shining Wonder slow/cooldown/bounce/damage down \u2014\
    \ on top of the 10-30 sustain-shell gutting, so she has neither a safe angle nor\
    \ a reliable pick window."
  core_items:
  - Extra Regen
  - High-Velocity Rounds
  - Mystic Regeneration
  - Mystic Expansion
  - Restorative Locket
  - Torment Pulse
  - Greater Expansion
  - Witchmail
  - Spirit Shielding
  - Grit
  - Spirit Lifesteal
  build_variants:
  - Spirit sustain-burst carrier
  - Anti-CC / anti-debuff tech
  enabled_by:
  - High base power + overloaded kit (mobility, four abilities)
  - Torment Pulse + Greater Expansion AoE around her ult
  - Ult damage in Mid Boss / Rift fights
  - Torment Pulse 18->22% melee resist + Spirit Lifesteal 13->15% as the replacement
    sustain layer
  countered_by:
  - "Silver \u2014 Weighted Bola grounds flyers like her"
  - Slows now bleed air drag (system)
  - "Radiant Regeneration and Healing Booster gutted \u2014 her sustain shell is gone"
  - Anti-heal stacking (Decay -55%, Toxic Bullets 40%, Healbane) vs regen/lifesteal
    flyers
  - "Scaling/comeback nerfs \u2014 late-scaler into a tempo meta"
  - "Ivy \u2014 out-sustains her burst window"
  - "Lash / Calico \u2014 mobile initiators that close and survive"
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: measured C -> B post-patch. Dazzling Trick T3 silence +1.25->+0.75s,\
    \ Radiant Daggers 30->25m and 7->6% spirit amp, Shining Wonder slow -32->-28%,\
    \ cooldown 160->170s, bounce 15.5->15m, T2 +90->+80 \u2014 every pick tool shrank\
    \ at once.\n\n10-30 Halloween + Gameplay Update: B -> C. Shining Wonder 140->125\
    \ is the note; the real hit is Radiant Regeneration (0.35->0.25 spirit regen scaling,\
    \ heal-on-cast 65->40, in-combat only) plus Healing Booster losing Extra Regen\
    \ and +3 flat regen, into buffed Decay/Toxic Bullets/stacking Healbane. Spirit\
    \ Shielding 18->15%, HVR 60->45% velocity and Metal Skin's +20% gravity compound\
    \ it; pivot to Spirit Lifesteal + Torment Pulse.\n\n10-20 Shh...: no direct change;\
    \ the off-lane/corridor economy gives her no camp or crate income route, and Barrel\
    \ Mimics tax a low-HP clearer, so the tempo patch keeps her B/falling."
  builds:
  - name: Spirit sustain-burst carrier
    damage: spirit
    core_items:
    - Extra Regen
    - High-Velocity Rounds
    - Mystic Regeneration
    - Mystic Expansion
    - Restorative Locket
    - Torment Pulse
    - Greater Expansion
    - Spirit Lifesteal
    popularity: primary
    notes: "Radiant Regeneration and Healing Booster are out of the shell \u2014 Spirit\
      \ Lifesteal (6->8 spirit, 13->15%) plus Torment Pulse (18->22% melee resist)\
      \ is the new sustain layer. HVR's 60->45% velocity makes the early poke weaker,\
      \ so upgrade it faster or skip it."
  - name: Anti-CC / anti-debuff tech
    damage: hybrid
    core_items:
    - Witchmail
    - Spirit Shielding
    - Grit
    popularity: secondary
    notes: "Witchmail is her highest-WR item (60.6%, bought ~24m) \u2014 the answer\
      \ into heavy slow/CC comps, which matter more now that slows bleed air drag.\
      \ Spirit Shielding 18->15% makes this shell thinner than it was."
  matchups:
    beats:
    - Paradox
    - Shiv
    - Haze
    - Mina
    - Bebop
    loses_to:
    - Lady Geist
    - Lash
    - Ivy
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    56%, Shiv 52%, Haze 52%, Mina 52%, Bebop 51%. Worst: Lady Geist 40%, Lash 48%,
    Ivy 48%, Holliday 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
Deadman Danny:
  name: Deadman Danny
  role: Flying spirit marksman / dive-pick
  archetypes:
  - spirit carry
  - mobile assassin
  - burst caster
  tier: S
  trend: falling
  why: "Spirit mark-burster whose dive-pick identity got taxed again \u2014 Close\
    \ The Deal execute +75->+55%, Strix Salvo spirit scaling -8%, Chimera Mk1 T2 heal\
    \ 150->125 \u2014 on a 730-HP flyer who must commit; the mark no longer finishes\
    \ targets above half HP."
  core_items:
  - High-Velocity Rounds
  - Extra Spirit
  - Mystic Burst
  - Improved Spirit
  - Mystic Expansion
  - Reactive Barrier
  - Tankbuster
  - Greater Expansion
  - Opening Rounds
  - Express Shot
  build_variants:
  - Spirit mark burst
  - Hybrid charged-shot
  enabled_by:
  - Grouped hub fights (Sunken Plaza ~5-8 min, Bell Tower 8+) that reward mark-then-AoE-dive
    on stacked targets
  - "Spirit AoE (Mystic Burst, Mystic Expansion, Greater Expansion) into grouped,\
    \ chasing Haunt camps \u2014 the meta's fastest income route"
  - 'Anchor initiators who hold targets for Strix Salvo marks and Close The Deal:
    Dynamo, Mo & Krill, Abrams (all A/rising)'
  - "Shadow Weave is now the only invis-engage tool \u2014 pick angles must be bought,\
    \ not found"
  countered_by:
  - "Silver's Weighted Bola \u2014 S-tier anti-air that grounds him in addition to\
    \ out-trading his gun"
  - Slows now cut jetpack impulse directly, and harder under movement-ability silence
  - Silence/knockdown (Silencing Hex, Knockdown) plus Bebop hook catching a committed
    dive
  - Plated Armor vs HV Rounds/Opening Rounds poke; Debuff Reducer vs his marks and
    fading slow
  - "His own whiffed-dive self-stun against the 38s respawn timer at 20 min \u2014\
    \ a single bad dive is a lost fight"
  - 'Late payoff vs tempo: Boundless Spirit''s ~47-min average buy arrives after the
    game usually ends'
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: measured B -> S post-patch. Close The Deal execute +75->+55%,\
    \ Strix Salvo spirit scaling -8%, Chimera Mk1 T2 heal 150->125 and heal scaling\
    \ 2.0->1.7 \u2014 the dive-pick pays less and the mark no longer finishes targets\
    \ above half HP.\n\n10-30 Halloween + Gameplay Update: Chimera Mk1 nerfed across\
    \ the board \u2014 jetpack unusable while cursed, slows now cut jetpack impulse\
    \ harder (worse under movement-ability silence), grounding pulls land more reliably.\
    \ HVR 60->45% velocity hits his lone weapon staple; the Close The Deal damage\
    \ fix is the only gain. C held, trend rising -> stable.\n\n7-day check-in (2026-10-20):\
    \ tier C -> C, WR 45%, PR 69% over 446352 matches. Corrected: the usage data kills\
    \ the 'shred/mark gun' identity - Bullet Resist Shredder does not appear at all,\
    \ and the real build is spirit (Extra/Improved Spirit, Mystic Burst at 79-90%)\
    \ with HV Rounds as the lone weapon staple. The old beats list was inverted -\
    \ Celeste (33%) and Graves (32%) are among his worst lanes, not wins. PR 69.1%\
    \ is a new-hero novelty spike (previously 0.2% on a two-day sample), so read WR\
    \ 38.5% and ignore pick rate. Held C/rising: the build finally consolidated and\
    \ WR gained ~3.6 points, but nothing clears 49% head-to-head and the flyer tax\
    \ is intact; upgrade only on ~45%+ WR, drop to D if the spirit capstone stays\
    \ a post-30-min luxury."
  builds:
  - name: Spirit mark burst
    damage: spirit
    core_items:
    - High-Velocity Rounds
    - Extra Spirit
    - Mystic Burst
    - Improved Spirit
    - Mystic Expansion
    - Reactive Barrier
    - Tankbuster
    - Greater Expansion
    - Boundless Spirit
    popularity: primary
    notes: Spirit stacking amplifies Strix Salvo marks (1.1 spirit scaling) and the
      75% Close The Deal execute while Mystic Burst/Expansion give the overheat-dive
      AoE; Compress and Superior Cooldown are the late luxuries and Boundless Spirit
      lands ~47 min, after most games are decided.
  - name: Hybrid charged-shot
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Grit
    - Extra Health
    - Express Shot
    popularity: secondary
    notes: "The surviving gun skeleton \u2014 HV Rounds into Opening Rounds keeps\
      \ lane poke and the mark-consume hit relevant while spirit items carry the burst;\
      \ Grit, Extra Health and Reactive Barrier are near-universal defensive glue\
      \ across both builds, not a separate archetype."
  matchups:
    beats: []
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 41%.'
  confidence: 0.55
  released_on: '2026-10-13'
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
