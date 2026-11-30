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
  "hero": "Infernus",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Late-scaler archetype is down: the lead-scaled Rejuvenator delay (up to 9s) and the trailing team's Unstable Rift resists both got removed, and his burn build is a slow-fight, buy-time plan.",
   "He is not on any note line and no item moved, so this is a relative slip only \u2014 the Dashfernus and burn-gun cores are untouched."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched, but the two comeback levers he leaned on are gone \u2014 a small relative trim on an already sub-50% hero.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Abrams",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "He is both the initiator and tank/frontline archetypes the patch favours: the crystal now drops on 6.5s regardless of net-worth lead, so the side that starts the pit gets paid before a late rotating enemy arrives.",
   "Unstable Rift no longer gives the trailing team resists, so contested Rifts resolve toward the stronger frontline \u2014 his Siphon brawl is that frontline."
  ],
  "build_changes": [
   "Commit to the Mid-Boss pit rather than slow-playing it; there is no longer a longer crystal window to stall out, and Siphon sustain is what holds the pit."
  ],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Quiet winner of the objective changes: start the pit, convert in 6.5s, and Rift fights now go to the beefier front.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Wraith",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Late-scaler archetype is down \u2014 the lead-scaled crystal delay and the trailing team's Rift resists were both stalling tools, and a 49% fire-rate carry has the least slack to lose them.",
   "No note line and no item change; her 11-26 kiting cuts and gun-scaling exclusion still define her, so this is a relative drift only."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Nothing hit her directly; she just drifts a hair further behind as the objective layer gets less forgiving for scalers.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "McGinnis",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline archetype up: turret and wall zoning is precisely what wins a pit fight that now converts on a flat, faster 6.5s timer instead of a lead-scaled one.",
   "With trailing-team Rift resists gone, contested Rifts resolve to the side with bodies in the zone \u2014 her turret stack supplies that."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Turret zone at the objective is worth a touch more now that whoever starts the pit converts faster.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Dynamo",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Initiator archetype up: the Mid-Boss crystal now drops on a flat 6.5s with no lead penalty, so the team that sets the pit first converts and the enemy has one less second to arrive \u2014 Singularity is that setup.",
   "Removing the trailing team's Unstable Rift resists means a behind team can no longer brawl even at the objective, so his AoE engage on a Rift contest converts more often."
  ],
  "build_changes": [
   "Objective-fight setup items (Unstoppable/Debuff Reducer on the channel, Refresher) tick up in value: the crystal window is now fixed, so a clean Singularity on the pit is the whole play."
  ],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "The patch turned objectives into commitment checks, and a clean channel on the pit now converts on a flat 6.5s.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Haze",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "The tempo read is toward_tempo: with the lead-scaled crystal delay and the trailing team's Rift resists gone, an ahead team converts objectives faster \u2014 that is the lane-lead conversion her tempo gun-carry pattern lives on.",
   "No direct or item change; the 11-26 per-boon and 11-29 base-gun exclusions that hold her scaling back are still in place."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Leads stick a little harder this patch, which is the one thing a tempo gun carry wants; her scaling problems are untouched.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Bebop",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Initiator archetype gains from the Mid-Boss Rejuvenator crystal now dropping on a fixed 6.5s that no longer reads the gold graph \u2014 the team that sets the pit first converts and the enemy has less collapse time, which is exactly what a hook-first engage buys.",
   "Tempo shift toward tempo (comeback levers trimmed at objectives) suits a pick hero who converts a single hook into a numbers advantage rather than a scaling race."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Hook picks into a faster, deterministic Mid-Boss pit get a little better; still a C-tier coin flip.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mo & Krill",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Both his archetypes move up: tank/frontline is favored by the fixed, 1s-faster Rejuvenator drop because pit fights reward bodies already committed to the Mid-Boss rather than a late rotation, and initiator gets the same benefit.",
   "Removed trailing-team Rift resists make contested Rifts resolve toward the stronger frontline more often \u2014 the side he is standing on."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Objective fights now reward committed frontline bodies; a small tailwind for a C-tier tank.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Warden",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Late scaler archetype is flagged down: both stalling tools \u2014 the lead-extended crystal delay and the trailing-team Rift resists \u2014 are gone, so an ahead team's Mid-Boss converts into a push with fewer ways for his slow curve to buy time.",
   "That compounds his own 11-29 Last Stand and stamina nerfs; a falling A-tier gun carry loses the stall half of its plan."
  ],
  "build_changes": [
   "Value repositioning over stalling: Fleetfoot/Warp Stone class engage tools matter more when there is no long objective delay to play around."
  ],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Two patches into a nerf run, the systems just deleted the stalling his late curve lived on.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Yamato",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.35,
  "direct_reasons": [],
  "indirect_reasons": [
   "Mobile assassin archetype is flagged down \u2014 the shrunken contest window at Rift and Mid-Boss removes the steal-and-pick route roamers use to convert a losing game.",
   "No camp or item change here offsets it; the 11-29 Haunt payout she was profiting from is a prior patch, not this one."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "The objective-steal window she lives in got a little smaller; still D without new income.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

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
  why: Burn carry whose DoT amplifies flat burn and item damage and who sits outside
    the gun exclusion list, so he takes the full +4% base gun and +25 HP; the richer
    Haunt cycle (85 souls, faster respawn, 1.5%/min growth) pays his one-cycle burn
    clear again. Still folds to displacement-plus-burst that negates low-HP kiting,
    and the broadened 0-20% respawn tax prices his late deaths as a farm leader.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-29-2026 (indirect): Medium Haunt bounty 71->85 with 10-15s
    faster respawns and 1.5%/min growth refunds the 11-26 camp-clear tax; he is off
    the +4% base-gun exclusion list (+4% gun, +25 HP).

    Minor Update - 11-26-2026 (direct): Napalm initial radius 0.5->0.75m; the amp
    rework raises his flat burn/item damage ceiling and he is not on the excluded
    gun list (+5% bullet growth per boon), while Haunt spirit resist +10% and 8% lower
    base HP trim his one-cycle clear.

    Halloween 2026 + Gameplay Update (10-30, direct): Napalm T2 lifesteal 15->20 and
    Concussive Combustion T3 +0.4 spirit scaling lift Dashfernus; Spirit Lifesteal
    and Toxic Bullets'' heal-cut pay his camp route.'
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
    beats:
    - Lash
    loses_to:
    - Billy
    - Ivy
    - Lady Geist
    - Bebop
    - Mina
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Lash 51%.
    Worst: Billy 40%, Ivy 43%, Lady Geist 43%, Bebop 46%, Mina 47%.'
  confidence: 0.6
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
  why: "Melee tank who owns the routes ranged kits cannot contest \u2014 Tough Crates\
    \ and Barrel Mimics \u2014 and now gets them on a 165s respawn while the richer\
    \ Haunt cycle pays his Siphon sustain clear. He is on the +4% base-gun exclusion\
    \ list, so his damage relative to gun heroes slips, and Hunter's Aura's LOS gate\
    \ plus Apollo's melee-proc Riposte still cost him a window on the engage."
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
  notes: 'Minor Update - 11-29-2026 (indirect): crates 180->165s densify the heavy-melee
    crate route only melee tanks can sweep, and the richer Haunt cycle feeds his Siphon
    clear; he is excluded from the +4% base gun.

    Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee hits
    (20s cd, longer T2 debuff), so his brawl into a lane Apollo already wins 51% costs
    more.

    Halloween 2026 + Gameplay Update (10-30, direct): base gun damage +5% and Siphon
    Life T3 +18->+22 DPS; the Shoulder Charge fix removes his free hold on enemies
    who never hit a wall and Hunter''s Aura is now LOS-gated.'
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
    - Grey Talon
    - Venator
    - Shiv
    - Mo & Krill
    - Paradox
    loses_to:
    - Nurse Harrow
    - Seven
    - Kelvin
    - Lady Geist
    - Billy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    63%, Venator 61%, Shiv 58%, Mo & Krill 56%, Paradox 54%. Worst: Nurse Harrow 41%,
    Seven 44%, Kelvin 46%, Lady Geist 47%, Billy 48%.'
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
  why: "Fire-rate gun carry still living with the 11-26 kiting gut \u2014 move speed,\
    \ sprint, regen and Card Trick generation all cut \u2014 and excluded from the\
    \ +4% base gun while lane opponents gained it. The new Card Trick T3 (+8% generation)\
    \ refunds a fraction of the generation nerf but costs a late talent point, so\
    \ her fight pattern is unchanged."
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
  last_changed_patch: Minor Update - 11-29-2026
  notes: "Minor Update - 11-29-2026 (direct): Card Trick T3 now also adds +8% card\
    \ generation rate \u2014 a partial refund of the 11-26 -20% generation cut that\
    \ costs T3. Indirectly she is excluded from the +4% base gun while lane opponents\
    \ gain it plus +25 HP.\nMinor Update - 11-27-2026 (indirect): Apollo, who beats\
    \ her 58%, got Riposte cooldown 22->20s and a longer T2 debuff.\nMinor Update\
    \ - 11-26-2026 (direct): move speed 7.2m->6.8m, sprint 1.6m->1.2m, health regen\
    \ 2->1, Card Trick generation -20% and Full Auto T3 spirit 0.045->0.03; also excluded\
    \ from the +5% per-boon bullet growth and Dispel Magic 45->52s cuts her sustain\
    \ slot to one cleanse per fight."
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
    - Paradox
    - Mina
    - Grey Talon
    - Shiv
    - Pocket
    loses_to:
    - Lady Geist
    - Warden
    - Vyper
    - Celeste
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    57%, Mina 53%, Grey Talon 53%, Shiv 52%, Pocket 52%. Worst: Lady Geist 42%, Warden
    42%, Vyper 43%, Celeste 43%, Kelvin 43%.'
  confidence: 0.6
  released_on: null
  provisional: false
McGinnis:
  name: McGinnis
  role: poke/siege controller
  archetypes:
  - poke/siege
  - tank/frontline
  tier: B
  trend: rising
  why: Turret zone controller who clears camps from cover and pays little of the Haunt
    damage, while the +4% base gun lifts the gun-turret line and the 40% nearby objective
    share plus trooper siege pay her for standing at structure kills. Mobile burst
    divers that jump the wall still delete her turrets.
  core_items:
  - Intensifying Magazine
  - Monster Rounds
  - Heroic Aura
  - Extra Charge
  - Mystic Vulnerability
  - Escalating Exposure
  - Rapid Recharge
  build_variants:
  - Gun turret
  - Spirit turret/ult
  - Zoning utility
  enabled_by:
  - frontline tanks (Abrams, Dynamo, Billy) who hold space for turret and Medicinal
    Specter setups
  - telegraphed Plaza/Bell Tower hub fights (turret/wall zoning)
  - turrets clear grouped Haunt camps
  - parry-cooldown change punishes dives into her zone
  - "tempo/objective meta \u2014 Guardian bounty +10% rewards her lane siege"
  - Mini Turret HP buffs (08-12) and Medicinal Specter resist
  countered_by:
  - mobile burst divers (Yamato, Holliday, Silver) that jump the wall and delete turrets
  - AoE spirit burst (Lady Geist, Celeste, Dynamo) that clears turret stacks
  - global -20% slow nerf, which weakens her wall/Suppressor zoning
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-29-2026 (indirect): not on the gun exclusion list, so\
    \ the gun-turret line takes the +4% base gun and +25 HP; richer Haunts suit cover-clear,\
    \ and trooper siege damage plus the 40% nearby objective share reward her presence\
    \ at structure kills.\nMinor Update - 11-26-2026 (direct): Medicinal Specter's\
    \ bullet-blocking regression is fixed \u2014 a pure fix, no power change. Indirectly\
    \ the +5% per-boon bullet growth lifts the gun-turret line and the amp rework\
    \ makes Escalating Exposure a better mid-game buy; turrets clear grouped Haunts\
    \ from cover without eating the +30% Haunt damage.\nHalloween 2026 + Gameplay\
    \ Update (10-30, direct): Mini Turret damage vs troopers 50->65% and health per\
    \ boon 9->10 speed her lane farm and turret uptime, and Haunt bounty/growth +10%\
    \ rewards a kit that clears grouped camps from cover."
  builds:
  - name: Gun turret
    damage: gun
    core_items:
    - Monster Rounds
    - Intensifying Magazine
    - Heroic Aura
    popularity: primary
    notes: "Highest-share core (Intensifying Magazine 77%, Monster Rounds 62%) \u2014\
      \ ramp fire rate behind turret cover, Monster Rounds for lane farm, Heroic Aura\
      \ to buff team fights."
  - name: Spirit turret/ult
    damage: spirit
    core_items:
    - Extra Charge
    - Mystic Vulnerability
    - Escalating Exposure
    - Rapid Recharge
    popularity: secondary
    notes: Extra Charge+Rapid Recharge for turret uptime, Mystic Vulnerability+Escalating
      Exposure to amp turret and Heavy Barrage damage into mid-game fights.
  - name: Zoning utility
    damage: hybrid
    core_items:
    - Healbane
    - Enduring Speed
    - Extra Stamina
    - Enchanter's Emblem
    - Suppressor
    popularity: niche
    notes: Defensive/support fillers (39-47% each) that keep her alive and zoning;
      Suppressor applies her slow, Medicinal Specter covers extended fights.
  matchups:
    beats:
    - Shiv
    - Haze
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 58%,
    Haze 52%. Worst: .'
  confidence: 0.55
  released_on: null
  provisional: false
Dynamo:
  name: Dynamo
  role: initiator/support
  archetypes:
  - initiator
  - support/healer
  tier: A
  trend: rising
  why: "Tempo initiator whose Singularity wins the now pre-announced hub fights \u2014\
    \ fights are scheduled at Bell Tower and Sunken Plaza, so setup is planned rather\
    \ than opportunistic. 11-04 makes one of his worst walls taller: Mo & Krill's\
    \ Scorn heal 1.2x->1.3x, Burrow radius +0.5m and Combo HP per kill 40->50 let\
    \ the tank survive Singularity longer."
  core_items:
  - Extra Charge
  - Arcane Surge
  - Mystic Expansion
  - Compress Cooldown
  - Duration Extender
  - Warp Stone
  - Refresher
  - Superior Cooldown
  - Unstoppable
  - Debuff Reducer
  build_variants:
  - Spirit AoE initiator
  - Refresher double-ult
  enabled_by:
  - tempo conversion
  - telegraphed Plaza/Bell Tower hub fights (Singularity setup)
  - AoE dispel (Quantum Entanglement)
  - Refresher
  - Singularity pickoff
  - Diviner's Kevlar +10% ultimate CDR (09-16)
  - core tank items untouched
  countered_by:
  - durable frontline (Billy, Mo & Krill, Abrams)
  - Unstoppable buyers
  - long-range CC/silence on the channel
  - anti-heal vs Rejuvenating Aurora
  - Paige lane pressure
  last_changed_patch: Minor Update - 07-28-2026
  notes: "Minor Update - 11-29-2026 (indirect): objective nearby bounty 25->40% pays\
    \ the initiator who is actually at the structure kill, he takes the +4% base gun\
    \ and +25 HP, and the 0-20% respawn ramp barely touches a support sitting below\
    \ average net worth.\nMinor Update - 11-04-2026 (indirect): Mo & Krill \u2014\
    \ his worst listed loss \u2014 got Scorn heal 1.2x->1.3x, Burrow radius +0.5m\
    \ and Combo HP per kill 40->50, so the durable frontline that eats Singularity\
    \ is better at exactly that.\nShh... This Won't Hurt a Bit. (10-20, indirect):\
    \ hub contests are pre-announced, so his setup windows are planned rather than\
    \ opportunistic \u2014 raising the value of Unstoppable/Refresher on the channel."
  builds:
  - name: Spirit AoE initiator
    damage: spirit
    core_items:
    - Extra Charge
    - Arcane Surge
    - Mystic Expansion
    - Compress Cooldown
    - Duration Extender
    - Warp Stone
    popularity: primary
    notes: "Every-game spine: cheaper, larger and more frequent Singularity/Rejuvenating\
      \ Aurora, with Warp Stone to reposition into the ult or escape after it \u2014\
      \ all high-share (74-78%) and early buys."
  - name: Refresher double-ult
    damage: spirit
    core_items:
    - Refresher
    - Superior Cooldown
    - Unstoppable
    - Debuff Reducer
    popularity: secondary
    notes: "Late spike for a second Black Hole; self-Unstoppable/Debuff Reducer make\
      \ the channel uninterruptible \u2014 these are his highest-WR items (Refresher\
      \ 57.2%, Superior Cooldown 56.6%)."
  matchups:
    beats:
    - Bebop
    - Drifter
    loses_to:
    - Lady Geist
    - Haze
    - Wraith
    - Abrams
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    56%, Drifter 53%. Worst: Lady Geist 42%, Haze 46%, Wraith 49%, Abrams 49%, Ivy
    50%.'
  confidence: 0.72
  released_on: null
  provisional: false
Haze:
  name: Haze
  role: gun carry
  archetypes:
  - gun carry
  tier: S
  trend: falling
  why: Tempo gun carry whose Fixation burst is intact but who is now two patches running
    outside carry gun scaling (+5% per-boon on 11-26, +4% base gun here), so every
    lane opponent's baseline rises while hers holds. A richer Haunt cycle and trooper
    siege also pay farming and pushing more than the pick-and-farm-carry line she
    leans on.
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
  notes: "Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun damage\
    \ a second patch running, so lane opponents gained 4% base damage and she did\
    \ not; +25 base HP is a small buffer on a low-HP carry and the 40% nearby objective\
    \ share devalues the farm-while-the-team-pushes pattern.\nMinor Update - 11-26-2026\
    \ (indirect): excluded from the +5% per-boon bullet growth, orb drop 45->42m with\
    \ 7% less pickup range, Capacitor shock 43->37 and Cheat Death 90->105s \u2014\
    \ stay on the Fixation single-target core longer instead of pivoting to Ricochet/Capacitor.\n\
    Halloween 2026 + Gameplay Update (10-30, direct): Smoke Bomb T3 no longer dispels\
    \ undispellable debuffs (e.g. Specter Crash), and Return Fire now returns Fixation\
    \ damage plus shows its 10% bullet resist on the tooltip, handing frontline tanks\
    \ the anti-Haze slot they were already buying; Bullet Resilience 30->35% adds\
    \ a second cheap answer.\nRole reframed per reader: farm-carry is meta-dependent,\
    \ not her identity \u2014 historically a Smoke Bomb roamer/ganker on isolated\
    \ targets, and T4 weakness gates the late-scaler label."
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
    - Victor
    - Calico
    - Shiv
    - Silver
    - Yamato
    loses_to:
    - Lady Geist
    - Billy
    - Nurse Harrow
    - Violet
    - Vyper
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Victor
    59%, Calico 57%, Shiv 56%, Silver 55%, Yamato 55%. Worst: Lady Geist 42%, Billy
    47%, Nurse Harrow 47%, Violet 48%, Vyper 48%.'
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
  trend: stable
  why: 'Single-target hook initiator who now wins the level-1 trade for free (+4%
    base gun, not on the exclusion list) and whose Kelvin lane got softer with the
    move-speed and Arctic Beam changes. His real problems are untouched: souls sit
    in spread corridors, Steam Vents hand hooked targets a disengage, and the hook
    combo still procs Light Melee value.'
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-29-2026 (indirect): not on the 11-hero exclusion list,
    so the +4% base gun is a free lane-trade and gun-build gain, and Kelvin (47%,
    one of his worst lanes) lost 0.2m move speed plus Arctic Beam''s slow starting
    at 25% and ramping over 2.5s; the hook''s spirit procs still pay Light Melee value
    and spread-corridor farm is untouched.

    Minor Update - 11-26-2026 (direct): Grapple Arm counts as Light Melee for Spirit
    Strike/Spirit Snatch/Melee Lifesteal/Lifestrike instead of full Heavy Melee value,
    thinning the hook combo''s item damage; orb drop 45m->42m and 7% smaller pickup
    range push laners into hook range, a partial offset.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give every hooked
    target a free disengage he cannot chase, and a spread corridor farm offers a single-target
    hook nothing to punish.'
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
    - Wraith
    - Infernus
    - Pocket
    - Venator
    - Celeste
    loses_to:
    - Lady Geist
    - Seven
    - Calico
    - Dynamo
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    54%, Infernus 54%, Pocket 54%, Venator 54%, Celeste 53%. Worst: Lady Geist 42%,
    Seven 43%, Calico 43%, Dynamo 44%, Kelvin 47%.'
  confidence: 0.6
  released_on: null
  provisional: false
Mo & Krill:
  name: Mo & Krill
  role: spirit tank initiator
  archetypes:
  - tank/frontline
  - initiator
  tier: C
  trend: stable
  why: "Default sustained front line \u2014 Scorn/Burrow, Torment Pulse melee resist\
    \ and Combo lockdown \u2014 now with 25 ammo and a Scorn heal that counts barrier-absorbed\
    \ damage, so his sustain is real rather than nominal. Spirit per boon 0.6 still\
    \ means he holds targets without threatening them."
  core_items:
  - Mystic Burst
  - Quicksilver Reload
  - Extra Spirit
  - Torment Pulse
  - Cold Front
  - Trophy Collector
  - Sprint Boots
  - Healbane
  - Superior Duration
  - Superior Cooldown
  - Tankbuster
  build_variants:
  - Spirit bruiser
  - Extended-lockdown tank
  enabled_by:
  - early tempo/brawl meta (09-16)
  - core tank items untouched
  - Quicksilver Reload/Mystic Burst early spike
  - Burrow cooldown starts immediately (07-28)
  countered_by:
  - poke/siege kiting (Vindicta, Celeste)
  - anti-heal (his Scorn sustain)
  - anti-tank bruisers (Billy, Shiv)
  - long-range gun carries (Vyper)
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-26-2026 (direct): Ammo 20->25, Scorn counts barrier-absorbed\
    \ damage toward its heal, Combo no longer flings him off tethered/roped targets,\
    \ Burrow passes under the Luggage Cart; two listed losses (Holliday ammo 10->8,\
    \ Lady Geist Essence Bomb 90->85) took direct hits.\nMinor Update - 11-04-2026\
    \ (direct): Scorn heal from heroes 1.2x->1.3x, Burrow damage radius +0.5m, Combo\
    \ HP per kill 40->50; Sand Blast T2 slow/dash retuned to -28% (from -24%/-26%),\
    \ a small buff on both axes. Healbane stack ceiling 82.2%->72% indirectly helps\
    \ Scorn sustain.\nHalloween 2026: spirit per boon 1.1->0.6 and -10% spirit damage\
    \ on every ability; Combo untouched, bullet per boon +4% \u2014 move one slot\
    \ to gun (Bullet Lifesteal/Battle Vest). Torment Pulse +4% melee resist up; Decay's\
    \ deeper self-heal penalty and Healbane heal-on-kill 275->170 down."
  builds:
  - name: Spirit bruiser
    damage: spirit
    core_items:
    - Mystic Burst
    - Quicksilver Reload
    - Extra Spirit
    - Torment Pulse
    - Cold Front
    - Trophy Collector
    - Sprint Boots
    - Healbane
    popularity: primary
    notes: 'Spirit-damage front line: Scorn/Burrow plus Torment Pulse and Cold Front
      brawl and zone, Trophy Collector/Sprint Boots buy early tempo, Healbane for
      self-sustain.'
  - name: Extended-lockdown tank
    damage: spirit
    core_items:
    - Superior Duration
    - Superior Cooldown
    - Tankbuster
    - Duration Extender
    - Compress Cooldown
    popularity: secondary
    notes: 'Late-game utility add-on: Duration/Cooldown keep Burrow and Combo up in
      fights, Tankbuster shreds enemy fronts; luxuries that only pay once the game
      is won on tempo.'
  matchups:
    beats: []
    loses_to:
    - Lash
    - Abrams
    - Bebop
    - Shiv
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lash 43%, Abrams 44%, Bebop 47%, Shiv 49%, Haze 49%.'
  confidence: 0.7
  released_on: null
  provisional: false
Warden:
  name: Warden
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: A
  trend: falling
  why: 'Gun carry whose ult no longer tanks a fight: Last Stand at 70% hero lifesteal,
    11m range and 65 DPS means the T2 lifesteal talent is mandatory before he can
    frontline. He is also two patches off carry gun scaling (excluded from the +4%
    base gun) and pays a 5.25s stamina cooldown on the resource his no-gap-closer
    kit survives on.'
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extended Magazine
  - Swift Striker
  - Extra Stamina
  - Titanic Magazine
  - Quicksilver Reload
  - Fleetfoot
  - Shadow Weave
  - Spirit Lifesteal
  build_variants:
  - Gun carry
  - Cage bruiser
  enabled_by:
  - silence cage (Willpower)
  - fast farm
  - Venator / Mirage (out-stats fellow gun carries)
  - Pocket (cage shuts ability carry)
  countered_by:
  - tempo comps (Paige, Apollo, Yamato, Lash, Silver)
  - Ivy (sustain through his damage)
  - Mo & Krill / Victor (tank the cage, win the frontline)
  - Veil Walker nerf (lost Sprint Boots + movespeed-on-break)
  - weak T4 gun items (Mercurial Magnum / Spiritual Overflow class)
  last_changed_patch: Minor Update - 11-29-2026
  notes: "Minor Update - 11-29-2026 (direct): Last Stand hero lifesteal 90->70% with\
    \ T2 adding +20% back, range 12->11m, DPS 70->65 and T2 DPS +50->+40; stamina\
    \ cooldown 4.5->5.25s. Excluded from the +4% base gun a second straight patch.\
    \ Take Last Stand T2 before any other talent, and treat the ult as an 11m threat\
    \ radius \u2014 he must commit further in before popping it, so Warp Stone/Fleetfoot\
    \ repositioning carries the engage.\nMinor Update - 11-26-2026 (direct): Health\
    \ per boon +8% offsets the global base-HP shift, Willpower T1 adds +50 barrier,\
    \ Last Stand hero lifesteal 75%->90% and non-hero 10%->15%; excluded from the\
    \ +5% per-boon bullet growth, a relative loss on a gun carry.\nHalloween 2026:\
    \ flask 40% faster travel (weapon damage -30% from -25%), Willpower +15->+20%\
    \ speed, Last Stand T2 +40.5->50 DPS with -40s cooldown; Shadow Weave reworked\
    \ into a 6s pre-stealth ambush item and HVR velocity 60->45% \u2014 kit up, items\
    \ down, tier holds C."
  builds:
  - name: Gun carry
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Extended Magazine
    - Swift Striker
    - Extra Stamina
    - Titanic Magazine
    - Quicksilver Reload
    - Fleetfoot
    popularity: primary
    notes: Stack weapon tiers to farm fast and stat-check into the mid-game spike.
      Extra Stamina moves into the core because base stamina cooldown went 4.5->5.25s
      and his kiting window is one dash shorter; HVR stays a cheap stat-stick at 45%
      velocity, not poke.
  - name: Cage bruiser
    damage: hybrid
    core_items:
    - Shadow Weave
    - Spirit Lifesteal
    - Enduring Speed
    - Sprint Boots
    popularity: secondary
    notes: "Shadow Weave is a setup item: +50% ambush weapon damage only reaches full\
      \ power after 6s of stealth and the fire rate is gone, so pre-commit the stealth\
      \ before walking to the cage. Take Last Stand T2 first in this shell \u2014\
      \ the +20% hero lifesteal is the 90% he no longer has by default \u2014 and\
      \ pair with Battle Vest/Bullet Lifesteal, which never turn off."
  matchups:
    beats:
    - Drifter
    - Billy
    - Wraith
    - Mina
    - Venator
    loses_to:
    - Seven
    - Lash
    - Holliday
    - Lady Geist
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    59%, Billy 59%, Wraith 58%, Mina 57%, Venator 55%. Worst: Seven 46%, Lash 47%,
    Holliday 47%, Lady Geist 49%, Haze 49%.'
  confidence: 0.6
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
  why: 'Camp-clear and objective-path champion who is finally paid for that identity:
    Medium Haunt 71->85 with 10-15s faster respawns and 1.5%/min growth is the best
    income on the map for a one-cycle clearer. Engage reach is still capped by Flying
    Slash 23m and Shadow Transformation at T2/160s.'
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-29-2026 (indirect): Medium Haunt bounty 71->85 with 1.5%/min
    growth and 10-15s faster respawns pay her camp-clear identity and +4% base gun
    (not excluded) feeds her on-hit weave; the respawn ramp now starting at 0% net
    worth taxes the early kill gold she banks, and Flying Slash is still 23m.

    Minor Update - 11-26-2026 (direct): Shadow Transformation no longer wastes stamina
    or an air dash and no longer breaks her other abilities as it ends; Mystic Reverb
    now counts Spellbreaker''s reduction, cutting the post-20m Tankbuster/Reverb capstone
    against Spellbreaker buyers.

    Halloween 2026: Flying Slash 26->23m (T3 +15->+8m) with the mark visible on cast,
    Shadow Transformation 150->160s and moved to T2, Power Slash +6% spirit scaling.
    Hunter''s Aura LOS gate and Healbane kill-heal 275->170 trim her late spirit line;
    Torment Pulse +4% melee resist helps her commit.'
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
    - Grey Talon
    - Mina
    - Wraith
    - Venator
    - Bebop
    loses_to:
    - Lady Geist
    - Haze
    - Billy
    - Ivy
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    62%, Mina 55%, Wraith 53%, Venator 53%, Bebop 53%. Worst: Lady Geist 43%, Haze
    45%, Billy 46%, Ivy 47%, Holliday 47%.'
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
