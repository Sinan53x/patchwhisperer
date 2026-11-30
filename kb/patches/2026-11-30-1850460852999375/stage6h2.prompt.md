# Task: update hero knowledge-base entries after this patch

Patch: Minor Update - 11-30-2026 (2026-11-30)

## Synthesis

{
 "patch_size": "minor",
 "size_why": "Three lines, all systems: the lead-scaled Rejuvenator crystal becomes a flat 6.5s drop and the trailing team loses Unstable Rift resists. No hero or item touched, and the raw delta is one second plus one resist grant, so this is relative drift between objective-first and farm-then-scale comps rather than a new way to play.",
 "headline": "Both comeback brakes at objectives are gone: whoever starts the Mid-Boss converts in 6.5s no matter the gold graph.",
 "meta_thesis": {
  "previous": "Souls have moved out of hero contact into PvE and structures, with conversion capped by two brakes — a 0-20% respawn tax and a Mid-Boss that handicaps the leading team.",
  "new": "The Mid-Boss brake is deleted: the crystal drops in a flat 6.5s regardless of lead, so an ahead team's pit converts deterministically, and the trailing team can no longer win the Rift fight on free resists. Comeback now runs almost entirely through souls and positioning, not through objective contests.",
  "relationship": "shift",
  "why": "The lead-scaled crystal (7.5-9s) and the Unstable Rift resists were the two levers that let a behind team get value for arriving at an objective; removing both moves the entire comeback burden onto souls while conversion gets faster and symmetric."
 },
 "winners": [
  {
   "hero": "Victor",
   "why": "Untouched S-tier sustain frontline: a pit he already holds now pays out on a flat 6.5s instead of waiting out a lead penalty.",
   "indirect": true
  },
  {
   "hero": "Baba",
   "why": "Regen wall plus AoE hex/silence is built to stand in the pit, and Rift contests now resolve on bodies rather than a defensive stat grant.",
   "indirect": true
  },
  {
   "hero": "Rat King",
   "why": "His banner already forces the hub fight at Sunken Plaza and Bell Tower, and the crystal now converts entirely inside that window.",
   "indirect": true
  },
  {
   "hero": "Dynamo",
   "why": "A clean Singularity on a fixed 6.5s drop is the whole play now that the enemy gets one less second and no lead-scaled delay.",
   "indirect": true
  },
  {
   "hero": "Abrams",
   "why": "Siphon sustain holds the pit fight the patch rewards, and contested Rifts go to the beefier front.",
   "indirect": true
  }
 ],
 "losers": [
  {
   "hero": "Celeste",
   "why": "Flagged late scaler and mobile assassin while both stalling levers vanish — less time for her ramp and no free-resist brawl to flip a losing Rift.",
   "indirect": true
  },
  {
   "hero": "Warden",
   "why": "Two patches into his 11-29 Last Stand and stamina nerfs, the systems just deleted the stalling his slow curve played around.",
   "indirect": true
  },
  {
   "hero": "Graves",
   "why": "Still the top win rate, but a ~25-minute split-push comp loses both ways of buying time against an ahead Mid-Boss.",
   "indirect": true
  },
  {
   "hero": "Sinclair",
   "why": "His copy kit needs the late window, and the Rift resists were the one lever that let a low-HP burst caster contest an objective while behind.",
   "indirect": true
  },
  {
   "hero": "Deadman Danny",
   "why": "Committed dives still pay, but the trailing-side steal-and-pick route at objectives is exactly what this patch shrank.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The Mid-Boss line is bigger than 'one second faster' — a team ahead 15% used to wait up to 9s and now waits 6.5s, so the ahead team gains 2.5s of collapse denial, not 1s.",
   "why": "The old timer scaled with the killing team's net-worth lead; flattening it removes the rubber band entirely rather than trimming it.",
   "confidence": 0.65
  },
  {
   "claim": "Removing Rift resists hurts zone controllers who pre-position (McGinnis turrets, Solomon rooks) less than it helps them — the fight is decided by who arrived set up.",
   "why": "No defensive stat grant means the trailing team must win on bodies and positioning, which is precisely a setup kit's shape.",
   "confidence": 0.5
  },
  {
   "claim": "Graves at 57% stays a top pick despite the late-scaler down-tag; this patch changed the stall around her comp pattern, not her numbers.",
   "why": "No hero or item line touches her — treat the direction as relative drift, and keep flagging the KB/snapshot win-rate conflict.",
   "confidence": 0.45
  },
  {
   "claim": "The real loser is the objective-steal playbook, not dive in general: roamer picks still convert, only the Rift/Mid-Boss flip got worse.",
   "why": "Both changes touch defensive and timing levers at objectives, while kill gold, camp payouts and pick tools are untouched.",
   "confidence": 0.55
  }
 ],
 "uncertainties": [
  "Whether one second and one resist grant actually move Mid-Boss contest and Rift flip rates, or are felt only by teams already losing.",
  "Whether the Rift resists were load-bearing for specific comps (low-HP casters) rather than a general trailing-team crutch.",
  "Whether the tempo read holds given the soul-based comeback levers (0-20% respawn tax, deficit-scaled secure, tick souls) were left fully intact.",
  "The Graves 57% snapshot still conflicts with the KB's 48.5% / 21% — unresolved and it colours the loser list."
 ],
 "what_to_watch": [
  "Mid-Boss kill-to-contest rate and how often the pit is started before the enemy rotates — does the flat 6.5s actually force earlier commits?",
  "Trailing-team win rate on contested Unstable Rifts — a clean test of whether the resists mattered.",
  "Victor, Baba and Rat King win/pick rates — confirmation that frontline pit-holders are the structural winners.",
  "Warden's tier after a third consecutive negative patch — does his talent order shift away from stalling tools?",
  "Split-push heroes (Graves, Mirage, Silver) win rates — if they hold, trooper siege still outweighs the lost stall."
 ],
 "biggest_changes": [
  {
   "kind": "system",
   "subject": "Mid-Boss",
   "title": "Rejuvenator crystal always drops in 6.5 seconds",
   "why": "The drop no longer scales with net-worth lead, so a team ahead 15% converts 2.5s faster than the old 9s window.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Unstable Rift",
   "title": "Trailing team no longer gets resists at Rift",
   "why": "A behind team keeps the bigger payout but can no longer brawl even at the objective.",
   "effect": "down"
  },
  {
   "kind": "hero",
   "subject": "Victor",
   "title": "Best sustain front line in a pit-fight patch",
   "why": "Untouched, and a 6.5s flat crystal converts the grind-down lead his frontline already builds.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Warden",
   "title": "Third straight patch against his late-game plan",
   "why": "On top of 11-29's Last Stand cuts, the stalling he scaled into no longer exists.",
   "effect": "down"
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
  "hero": "Viscous",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.3,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline archetype gets the minor lift from committed pit fights and Rift contests resolving toward the stronger body.",
   "It is a tailwind on an unchanged kit at 45.6% \u2014 not enough to move a D-tier."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Small frontline tailwind, no kit help \u2014 still D and still outlasted by real tanks.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Pocket",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.35,
  "direct_reasons": [],
  "indirect_reasons": [
   "Both his carry archetypes are tagged down: late scaler loses the two stalling tools (lead-scaled crystal delay, trailing Rift resists) and mobile assassin loses the contest window.",
   "At 44.3% the tempo shift is the wrong direction for a hero whose whole plan is reaching an Affliction window."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "A slow-scaling caster in a patch that just made objectives convert faster: wrong direction.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mirage",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.3,
  "direct_reasons": [],
  "indirect_reasons": [
   "Late scaler down-tag: with the crystal delay and Rift resists gone, the ahead team ends games faster and there are fewer long split-push games for his sidelane plan to mature in.",
   "Unchanged kit and items; nothing new supports the D-tier read."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Faster objective conversion means fewer long split-push games; the tailwind he needed did not come.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Sinclair",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.35,
  "direct_reasons": [],
  "indirect_reasons": [
   "Mid-Boss Rejuvenator is now a fixed 6.5s drop (from 7.5s, no net-worth-lead scaling), so an ahead team converts the pit before his stolen-kit value lands.",
   "Unstable Rift no longer gives the trailing team resists, removing the one defensive lever that let a low-HP burst caster contest an objective while behind."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No lines of his own; the faster, deterministic Mid-Boss just squeezes the late window his copy kit needs.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Venator",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline ticks up: the deterministic, 1s-faster Rejuvenator drop favours the front-loaded stat-check fights his gun-bruiser shell wants at Mid-Boss.",
   "Rift resists are gone for the trailing team, so contested objective fights resolve toward the side that can stand in them \u2014 his one clear strength."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No changes; the fixed Mid-Boss timer slightly favours his body-on-objective stat-check, nothing more.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Victor",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline and initiator both tick up: with the lead-scaled crystal delay gone and the drop cut to 6.5s, a sustain frontline that already holds the pit converts its lead faster.",
   "Removing trailing-team Rift resists means contested objective fights go to the side that can outlast them, which is exactly his regen/Torment Pulse shell."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched and still the best sustain front line \u2014 the deterministic Mid-Boss converts his grind-down leads faster.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Billy",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline ticks up: the fixed, 1s-faster Rejuvenator drop (7.5->6.5s, no lead scaling) rewards the team already committed to the pit, and lane-bully leads now convert without the old leader brake.",
   "No trailing-team Rift resists means the behind side cannot brawl even at the objective, so his early lead is harder to flip."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched; the front-loaded Mid-Boss pit suits the lane-bully frontline he already plays.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Graves",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Late scaler ticks down: the Rejuvenator crystal now drops on a fixed 6.5s instead of stretching with the killer's net-worth lead, so a lead no longer buys the trailing comp the extra collapse window it used to.",
   "With no trailing-team Rift resists, an ahead team's Midnight objective fight resolves toward the stronger side, one fewer stall for a ~25-minute split-push comp."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No kit change, but two of the stalling levers she leaned on are gone \u2014 still the top win rate at 57%.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Apollo",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Initiator and tank/frontline both tick up: the fixed 6.5s Rejuvenator drop rewards starting the Mid-Boss pit first, which his lane-bully engage does.",
   "Trailing-team Rift resists are gone, so the behind side wins fewer objective brawls \u2014 the fights his spirit frontline wants."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No direct change; initiator and frontline both nudged up with the deterministic Mid-Boss, so his brawl gains a hair.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Silver",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Mid-Boss Rejuvenator now drops on a flat 6.5s with no net-worth scaling, so the team that commits bodies to the pit converts first \u2014 that is a frontline tank's job, not a roamer's.",
   "Trailing teams no longer get resists at Unstable Rift, which removes the comeback-fight lever and rewards the side that already stands on the objective.",
   "She carries no late-scaler tag, so the two deleted stalling tools cost her nothing while they cost farm-then-scale comps time."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct change; the flat 6.5s Mid-Boss crystal and lost Rift resists favour the frontline body that starts the pit.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

Viscous:
  name: Viscous
  role: tank/enabler
  archetypes:
  - tank/frontline
  - support/healer
  tier: D
  trend: falling
  why: Tank/enabler whose Cube rescue and Splatter poke are intact, with +4% base
    gun thickening the weapon half of the hybrid shell and +25 base HP a small frontline
    buffer. Mo & Krill's sustain frontline still outlasts him and none of his listed
    counters (Lash, Mo & Krill, Drifter, Silver) moved.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-29-2026 (indirect): not on the exclusion list, so the
    +4% base gun slightly thickens the weapon half of the Splatter/Punch shell, and
    +25 base HP is a marginal frontline gain; none of his listed counters (Lash, Mo
    & Krill, Drifter, Silver) changed, and the richer Haunt cycle does nothing for
    a hero who doesn''t route camps.

    Minor Update - 11-26-2026 (direct): 10% headshot resist, Puddle Punch hits under
    low ceilings and in Steam Vents, Goo Ball/Splatter no longer bounce off curbs
    and small ledges; alt-fire ammo 5->4 and Express Shot secondary-fire growth -10%
    trim the weapon half of his hybrid shell.

    Halloween 2026: Splatter T1 +36->+45 damage and +5% alt-fire damage growth per
    boon, Goo Ball melee/Ethereal Shift exploit during cast delay fixed; Express Shot
    secondary-fire -5% sits in his core. Tier holds B.'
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
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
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
  trend: falling
  why: 'Spirit carry with a slow Affliction ramp whose worst lane (Kelvin, 38%) just
    got softer: -0.2m move speed and Arctic Beam''s slow/DPS now starting at 25% and
    ramping over 2.5s. He still folds to anything that out-ranges or sticks to a low-HP
    caster, and his splash clear captures only a fraction of the new Haunt income.'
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
  notes: 'Minor Update - 11-29-2026 (indirect): Kelvin (his 38% lane) lost 0.2m move
    speed and had Arctic Beam''s slow/DPS reworked to start at 25% and ramp over 2.5s,
    and +4% base gun plus +25 HP are worth more on a low-HP caster; his clear is Monster
    Rounds/Cultist Sacrifice splash, not a one-cycle camp engine, so the richer Haunt
    cycle pays him a fraction of Seven''s gain.

    Minor Update - 11-26-2026 (indirect): Dispel Magic 45->52s removes the second
    cleanse from the cloak-skirmish shell, Majestic Leap can no longer be reactivated
    while Cursed, Spirit Burn 8->7s trims the Affliction late slot, and comeback souls
    -5% with a richer first kill erodes the slow-economy ramp.

    11-04: no direct change; Celeste''s silence T3 +1.25->+0.75s, Radiant Daggers
    30->25m and Shining Wonder 160->170s soften his worst lane.'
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
    beats:
    - Vindicta
    loses_to:
    - Kelvin
    - Lady Geist
    - Mina
    - Drifter
    - Paradox
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Vindicta
    51%. Worst: Kelvin 38%, Lady Geist 38%, Mina 44%, Drifter 44%, Paradox 45%.'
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
  trend: stable
  why: 'Split-push hybrid whose sidelane pressure finally converts: after 10 minutes
    his crashing waves chip structures on their own and the 40% nearby objective share
    pays him directly for soloing a Walker. He still folds to silence-lock tanks and
    mobile assassins, and Dispel Magic at 52s leaves one cleanse per fight.'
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-29-2026 (indirect): the split-push identity finally converts\
    \ \u2014 troopers ramp from +0% at 10m to +25% objective damage at 30m, and the\
    \ nearby objective share rose 25->40%, so the solo finisher keeps far more of\
    \ a Guardian or Walker kill. Push waves one crash earlier and rotate instead of\
    \ holding the lane; +4% base gun (not excluded) helps the attack-speed variant.\n\
    Minor Update - 11-26-2026: Dust Devil cooldown now starts immediately and resumes\
    \ after Kinetic Carbine, Traveler alt-cast targets his healing area (uptime QoL);\
    \ Dispel Magic 45->52s costs his near-universal core a cleanse, and base HP -8%\
    \ hurts a thin body.\nShh... This Won't Hurt a Bit. (10-20, indirect): souls moved\
    \ off the lanes into corridors and shared objectives, so split-push converts to\
    \ less income; Steam Vents give roamers a free approach on his map-play."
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
Sinclair:
  name: Sinclair
  role: burst cast/steal
  archetypes:
  - burst caster
  - mobile assassin
  tier: D
  trend: stable
  why: Burst caster whose Vexing Bolt does full objective damage again and now gets
    free structure pressure from post-10m trooper siege, on a low-HP frame that collected
    the +4% base gun and +25 HP; the copy-duration 12->9s and copied-kit CD 40%->60%
    caps still bind him and none of his diver counters lost anything.
  core_items:
  - Greater Expansion
  - Superior Duration
  - Mystic Expansion
  - Duration Extender
  - Rapid Recharge
  - Extra Charge
  - High-Velocity Rounds
  - Opening Rounds
  - Monster Rounds
  build_variants:
  - Spirit Duration
  - Lane Gun-Hybrid
  enabled_by:
  - kit stealing
  - parry/bolt utility
  - urn value
  - strong enemy S-tier kits to steal (Yamato, Lash, Apollo)
  countered_by:
  - no draft (cannot force a favourable matchup)
  - mobile divers and bruisers (Lash, Yamato, Holliday, Calico, Drifter)
  - Bebop hook
  - low base survivability
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-29: no direct change; not on the base gun exclusion list, so his ~79%\
    \ HVR/Opening Rounds lane opener gains the full +4% plus +25 HP on a frame that\
    \ dies to one burst rotation, and trooper siege after 10m backs Vexing Bolt's\
    \ full structure damage. The faster clock still works against a late-arriving\
    \ engage.\n\n11-26: Vexing Bolt no longer does reduced damage to objectives (his\
    \ only structure pressure is back); the amp rework and base HP -8% raise his burst,\
    \ but Dispel Magic 45->52s thins the CC answer he needs and his counters were\
    \ untouched.\n\n10-05: broad trim \u2014 HP regen 2->1, gun falloff 25-61->20-60\
    \ (also on Spectral Assistant), bullet 17.76->16.5, Rabbit Hex radius 6.5->6m\
    \ / T3 +3->+2m, Audience Participation copy 12->9s and copied-kit CD 40%->60%,\
    \ Vexing Bolt halved vs objectives."
  builds:
  - name: Spirit Duration
    damage: spirit
    core_items:
    - Mystic Expansion
    - Rapid Recharge
    - Extra Charge
    - Duration Extender
    - Superior Duration
    - Greater Expansion
    popularity: primary
    notes: Stacks ability/Hex duration and cooldown (Superior Duration + Greater Expansion
      ~80% share) to keep Rabbit Hex and stolen-kit CC on target; the actual zero-variance
      path, not Echo Shard.
  - name: Lane Gun-Hybrid
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Monster Rounds
    - Opening Rounds
    popularity: secondary
    notes: Near-universal early weapon package (buy_min 1.5-4.3) for lane pressure
      and gun-cycle smoothing before pivoting to spirit; ~79% open with HVR/Opening
      Rounds.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.42
  released_on: null
  provisional: false
Venator:
  name: Venator
  role: gun carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: D
  trend: stable
  why: Gun-bruiser whose undestroyable Snap Trap and boon-Bullet-Resist shell still
    hold their 11-26 gains, but he has now missed carry gun scaling two patches running
    (per-boon growth 11-26, base gun +4% on 11-29) with an empty item list for compensation,
    so his lane damage falls behind the carries he trades with; long-range poke still
    out-ranges him.
  core_items:
  - Restorative Shot
  - Close Quarters
  - Monster Rounds
  - Weakening Headshot
  - Battle Vest
  - Bullet Lifesteal
  - Fleetfoot
  - Berserker
  - Extra Charge
  - Rapid Recharge
  build_variants:
  - Gun bruiser
  - Grenade pivot
  enabled_by:
  - 09-16 Ira Domini + Ricochet/Split Shot buff
  - huge HP/base stats
  - vitality items untouched this patch
  - built-in anti-heal (grenade) into a sustain/tank meta
  countered_by:
  - mobile initiators (Lash, Yamato)
  - gap-closing tanks (Abrams)
  - CC and kiting comps
  - poke that out-ranges him (Vindicta)
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-29: no direct change; second straight patch excluded from carry gun scaling\
    \ with no item compensation \u2014 lean the lane on Weakening Headshot and Battle\
    \ Vest rather than bullet baseline. Nearby objective bounty 25->40% slightly helps\
    \ his grenade/zone push; the respawn tax now starting at 0% net worth lead taxes\
    \ a well-farming front-liner.\n\n11-26: Snap Trap not destructible before arming\
    \ and immune to weapon-damage abilities (the Graves counter is gone), T3 amplifies\
    \ pure damage, Melee Resist now includes boon Bullet Resist, Gutshot 23->20s,\
    \ grenade/trap no longer snag on curbs; Rejuv bounty now splits team-wide (personal\
    \ income cut).\n\n10-20 Shh...: Graves' gun destroys his traps \u2014 the pre-placed\
    \ lane-vision/zoning habit now has a popular counter; tier A->B. Against a Graves,\
    \ hold traps for fight setup instead of pre-placing them."
  builds:
  - name: Gun bruiser
    damage: gun
    core_items:
    - Restorative Shot
    - Close Quarters
    - Monster Rounds
    - Intensifying Magazine
    - Weakening Headshot
    - Battle Vest
    - Bullet Lifesteal
    - Fleetfoot
    - Berserker
    popularity: primary
    notes: Frontline M1 build that stacks health, lifesteal and fire-rate so he can
      stand in melee range; Monster Rounds + Weakening Headshot win lane, Battle Vest/Bullet
      Lifesteal/Berserker turn him into an unkillable bruiser.
  - name: Grenade pivot
    damage: hybrid
    core_items:
    - Extra Charge
    - Spirit Resilience
    - Rapid Recharge
    popularity: secondary
    notes: Late re-buy (~20-23 min) into grenade charges and cooldown; the creators'
      anti-tank finisher that drops a Consecrating Grenade on Mid Boss/urn and shreds
      Metal Skin.
  matchups:
    beats:
    - Calico
    - Pocket
    - Wraith
    loses_to:
    - Lady Geist
    - Abrams
    - Drifter
    - Lash
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Calico
    53%, Pocket 53%, Wraith 51%. Worst: Lady Geist 39%, Abrams 39%, Drifter 42%, Lash
    42%, Ivy 43%.'
  confidence: 0.6
  released_on: null
  provisional: false
Victor:
  name: Victor
  role: tank/frontline
  archetypes:
  - tank/frontline
  tier: S
  trend: rising
  why: 'Sustain frontline the patch keeps feeding: a 71->85 Haunt bounty on a faster
    cycle is near-free income for a shell that clears camps at full HP off Torment
    Pulse and Escalating Exposure, and Healbane''s stacked ceiling stays cut at 72%;
    only the Mid-Boss handicap and Healing Booster''s reworked early curve work against
    him.'
  core_items:
  - High-Velocity Rounds
  - Extra Regen
  - Extra Spirit
  - Opening Rounds
  - Torment Pulse
  - Healing Booster
  - Enduring Speed
  - Spirit Lifesteal
  - Mystic Vulnerability
  - Infuser
  - Escalating Exposure
  build_variants:
  - Spirit sustain bruiser
  - Weapon-tempo start
  enabled_by:
  - harder Haunt camps reward regen/sustain
  - Spirit Lifesteal + Healing Booster sustain stack
  - melee-diver meta he outlasts (Mina, Calico, Lash)
  countered_by:
  - burst vs low HP-per-boon (Yamato, Holliday)
  - anti-heal and trimmed healing items
  - ranged poke / flyers (Vindicta)
  - tank stat-checks (Abrams, Mo & Krill)
  - CC
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-29: no direct change; Medium Haunt 71->85 with 1.5%/min growth and 10-15s\
    \ faster respawns pay a frontline that clears camps without backing, and he takes\
    \ the +4% base gun on his HVR/Opening Rounds start. Mid-Boss now roars at 60%\
    \ HP when ahead 15% with a 9s crystal timer \u2014 a small brake on the leads\
    \ his grind-down shell builds.\n\n11-04: no direct change; Healbane's 4-stack\
    \ ceiling 82.2->72% weakens the stacked anti-heal that counters his sustain shell.\n\
    \n10-20 Shh...: no direct change; harder Haunt camps, longer PvE routes and Buff\
    \ Container Bullet/Spirit Resist rolls feed his sustain stack \u2014 A held."
  builds:
  - name: Spirit sustain bruiser
    damage: spirit
    core_items:
    - Extra Regen
    - Extra Spirit
    - Torment Pulse
    - Healing Booster
    - Enduring Speed
    - Spirit Lifesteal
    - Mystic Vulnerability
    - Infuser
    - Escalating Exposure
    popularity: primary
    notes: 'Default build: stack regen through lane, then spirit DoT (Torment Pulse,
      Mystic Vulnerability, Escalating Exposure) to grind fights down while outlasting
      them.'
  - name: Weapon-tempo start
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    popularity: secondary
    notes: Very early weapon items (~2.4 and 5.1 min) to win the lane last-hit/deny
      war before pivoting into the spirit build; 40% share and the best WR of any
      cluster item.
  matchups:
    beats: []
    loses_to:
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Haze 41%.'
  confidence: 0.6
  released_on: null
  provisional: false
Billy:
  name: Billy
  role: tank/frontline
  archetypes:
  - tank/frontline
  - lane bully
  tier: C
  trend: rising
  why: Lane-bully frontline whose Blasted amp lands on every bullet and against barriers,
    backed by the Rising Ram max-HP window and the 25s Blasted cooldown; the 11-29
    base gun exclusion narrows his point-blank right-click trade, but Warden and Kelvin,
    his two worst lanes, were both nerfed.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: '11-29: no direct change; on the base gun exclusion list, so the +4% goes
    to his lane opponents (Paige 47%, Lady Geist 47%) and the free right-click trade
    narrows. Warden (41%) and Kelvin (40%), his two worst lanes, both lost range/slow/DPS,
    and 165s crates feed his heavy-melee route; the respawn tax now starts at 0% net
    worth lead.


    Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee hits
    (20s cd, longer T2 debuff), a small tax on Billy''s Spirit Snatch/Close Quarters
    brawl into that lane.


    11-26: Blasted bullet amp now applies vs barriers and no longer skips every other
    bullet at low weapon damage, Bashdown resolves faster when immobilised, Rising
    Ram resumes after Kinetic Carbine Time-Stop; he also gains the +5% per-boon bullet
    growth (not on the exclusion list) against Buff Container Bullet Resist rises.'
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
    - Infernus
    - Drifter
    - Vindicta
    - Yamato
    - Silver
    loses_to:
    - Kelvin
    - Warden
    - Seven
    - Lady Geist
    - Paige
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Infernus
    60%, Drifter 55%, Vindicta 54%, Yamato 54%, Silver 54%. Worst: Kelvin 40%, Warden
    41%, Seven 46%, Lady Geist 47%, Paige 47%.'
  confidence: 0.58
  released_on: null
  provisional: false
Graves:
  name: Graves
  role: gun carry/summoner split pusher
  archetypes:
  - gun carry
  - split pusher
  - late scaler
  tier: S
  trend: stable
  why: "Best gun-summoner split pusher and a direct beneficiary of 11-29's structural\
    \ income \u2014 post-10m trooper siege plus the 25->40% nearby objective share\
    \ pay the solo Walker she takes with Jar of Dead, partly refunding her 11-26 ghoul\
    \ cut; the 5% slower cycle rate, 6.5m move speed and a respawn tax that now starts\
    \ at 0% net worth lead still cap her ~25-minute window."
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
  notes: "11-29: no direct change; not on the base gun exclusion list (+4%), and the\
    \ 25->40% nearby objective share plus trooper siege pay her solo split push directly,\
    \ partly refunding the 11-26 ghoul -25% objective damage. The respawn ramp now\
    \ starting at 0% net worth lead charges the richest carry on the winning team\
    \ the longest timer, and none of her mobile-assassin counters were weakened.\n\
    \n11-26: 5% slower cycle rate, move speed 6.7->6.5m, ghouls -25% damage to objectives,\
    \ Split Shot multi-hero bonus now actually applies; trap-clearing into Venator\
    \ is dead (traps immune to weapon damage before arming), and the snapshot's 57.5%\
    \ WR still conflicts with the KB's 48.5%/21% \u2014 recheck before re-tiering.\n\
    \n10-30 Halloween + Gameplay Update: move speed 7->6.7, bullet damage per boon\
    \ -4%, Grasping Hands deploy 0.6->0.8s and easier to double-jump, Borrowed Decree\
    \ spawn-time cut moved T2->T3; Echo Shard post-cast 0.5->0.2s offsets for the\
    \ summoner core."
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
    - Paradox
    - Mina
    - Ivy
    - Shiv
    - Bebop
    loses_to:
    - Drifter
    - Lady Geist
    - Haze
    - Lash
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    57%, Mina 54%, Ivy 53%, Shiv 52%, Bebop 52%. Worst: Drifter 45%, Lady Geist 45%,
    Haze 47%, Lash 48%, Abrams 48%.'
  confidence: 0.6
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
  why: 'Lane-bully initiator whose Riposte is a melee-trade tool again: it procs on
    melee hits on a 20s cooldown with a longer T2 debuff, so bruisers cannot brawl
    him for free, while it still deflects ability damage and ignores bullets. Flawless
    Advance at 30s and the spirit-damage Pommel Hit keep him a spirit-leaning lane
    bully; gun carries still shoot into Riposte freely.'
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
  - Riposte procs on melee hits (20s cd, T2 debuff +1.25s) and still deflects ability
    damage; Pommel Hit 100 + 1.5 spirit flat damage scales with the new amp rules
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - gun carries that can now shoot into Riposte freely (no bullet trigger, no disarm)
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-27-2026
  notes: "Minor Update - 11-27-2026 (direct): Riposte now procs on melee hits, cooldown\
    \ 22->20s and T2 debuff +1->+1.25s \u2014 the parry is a lane tool against bruisers\
    \ again; the bullet trigger stays removed.\nMinor Update - 11-26-2026 (direct):\
    \ Riposte no longer triggers off bullets but deflects ability damage; Pommel Hit\
    \ is knockup + 50% slow + 2s stamina lock with 100+1.5 spirit damage, losing disarm\
    \ and melee-resist shred; Flawless Advance 26->30s, Riposte T1 -9s, Disengaging\
    \ Sigil 11s.\nMinor Update - 11-04-2026 (direct): Riposte Pommel Hit adds a disarm,\
    \ T2 +0.6->+0.7s; Itani Lo Sahn T3 +50->+60%; Pummel ends the target's preexisting\
    \ parry (wording unclear). Still an immobilize, not a stun."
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
    - Wraith
    - Venator
    - Abrams
    - Paradox
    loses_to:
    - Lady Geist
    - Drifter
    - Holliday
    - Lash
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    55%, Venator 54%, Abrams 51%, Paradox 50%. Worst: Lady Geist 43%, Drifter 43%,
    Holliday 43%, Lash 46%, Haze 47%.'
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
  trend: rising
  why: 'Front-line gun tank who now wins the level-1 trade outright: she takes the
    full +4% base gun while four of her five listed losing lanes (Lady Geist, Holliday,
    Haze, Abrams) sit on the exclusion list, and 165s crate respawns feed her heavy-melee
    sustain route. She still loses the attrition lane to Lady Geist and folds to anti-heal
    stacking.'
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
  - base gun +4% applies to her while four listed losing lanes (Lady Geist, Holliday,
    Haze, Abrams) are excluded
  - Tough Crate respawn 180->165s on her Melee Lifesteal route
  countered_by:
  - CC/debuff spam (Mo & Krill, Bebop, Paradox, The Doorman)
  - kiting and slows
  - anti-heal stacking (Decay -55%, Toxic Bullets 40%, Healbane) vs her Melee Lifesteal/Restorative
    Shot sustain
  - anti-tank bruisers (Shiv) and enemy Tankbuster buyers
  - Hunter's Aura no longer shreds through walls; Spirit Shielding 18->15%
  - matches up badly vs Lash and Drifter
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-29 Minor: no direct change; not on the base gun exclusion list so she\
    \ takes the full +4% while Lady Geist, Holliday, Haze and Abrams gain nothing,\
    \ crate respawn 180->165s raises Tough Crate uptime on her heavy-melee route,\
    \ and nearby objective share 25->40% pays the body on the structure. D -> C, trend\
    \ held rising.\nMinor Update - 11-27-2026 (indirect): Apollo's Riposte now procs\
    \ on melee hits (20s cd, longer T2 debuff), making Silver's heavy-melee trades\
    \ into him riskier.\n11-26 Minor: fix-driven up. Lycan Claws and Go For The Throat\
    \ now hit invisible enemies, Tail Whack hits targets in Steam Vents, Boot Kick\
    \ resumes after Kinetic Carbine. She is not on the excluded gun-carry list, so\
    \ she gets the +5% bullet damage growth per boon, and three listed losing lanes\
    \ (Lady Geist, Holliday, Mina) took direct nerfs \u2014 held D, trend stable ->\
    \ rising."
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
    - Shiv
    - Paradox
    - Lash
    loses_to:
    - Lady Geist
    - Holliday
    - Haze
    - Billy
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    55%, Wraith 55%, Shiv 52%, Paradox 51%, Lash 51%. Worst: Lady Geist 38%, Holliday
    39%, Haze 45%, Billy 46%, Abrams 46%.'
  confidence: 0.62
  released_on: null
  provisional: false


## What to do

Produce the post-patch knowledge base state for the heroes in this batch. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **hero_updates**: for each mover, the fields that changed. Allowed fields: role, archetypes, trend, why, core_items, builds (full replacement list of {name, damage, core_items, popularity, notes}), enabled_by, countered_by, notes. When an item change kills or creates a build, update `builds`, not just `notes`. Set `last_changed_patch` to "Minor Update - 11-30-2026" for heroes that had direct changes. `why` is 1-2 sentences of present-tense state ("strong because X; weak to Y"), not a changelog. `notes` may hold a short changelog line (keep the last 3 lines, newest first). Do not write `tier`, `matchups` or `matchup_notes`: they come from measured match data. Do not touch heroes not in this batch.

   For each hero, output only the fields whose value actually changes. Omit any field that stays the same — omitted fields are kept as-is in the KB. Include `builds` only if at least one build is created, killed, or its core items change; when you include it, it is a full replacement list. Include `matchups` only if a matchup changes.
2. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "hero_updates": {"Hero Name": {"trend": "falling", "why": "...", "core_items": ["..."], "last_changed_patch": "...", "notes": "..."}},
  "change_log": ["Hero Name: trend stable -> falling (Card Trick heal nerfs + Veil Walker loss)", "..."]
}
