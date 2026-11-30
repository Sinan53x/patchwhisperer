# Task: update hero knowledge-base entries after this patch

Patch: Minor Update - 11-29-2026 (2026-11-30)

## Synthesis

{
 "patch_size": "significant",
 "size_why": "No map or objective rework, but the soul economy moves: Medium Haunt bounty 71->85 with faster respawns and 1.5%/min growth, objective bounty share 25->40%, troopers sieging structures after 10m, plus a broadened respawn tax and a net-worth-scaled Mid-Boss. That is a change in where souls come from and how leads are capped, not just tuning.",
 "headline": "The jungle pays again, creep waves break structures on their own, and the team that gets ahead now pays a respawn tax for it.",
 "meta_thesis": {
  "previous": "Games were won by whoever opened the fight: damage amps fed every damage type, base HP was 8% lower, anti-burst items sat on long cooldowns, and the jungle was a sustain grind with thin comeback gold.",
  "new": "Souls move out of hero contact and into PvE and structures: a richer, faster Haunt cycle plus trooper siege damage make farming and pushing the reliable income plan, while a respawn tax that starts at 0% net worth and a Mid-Boss that handicaps the leader cap the team that converts it. Fights still reward the opener, but the map clock now decides who is rich enough to take them.",
  "relationship": "shift",
  "why": "Medium Haunt 71->85 with 1.5%/min growth and 10-15s faster respawns, objective nearby share 25->40%, and troopers dealing up to +25% to objectives after 10m all raise non-combat income; the respawn ramp moving from 15-30% to 0-20% richer and the Mid-Boss roar scaling to 60% HP when ahead 15% are the brakes on it."
 },
 "winners": [
  {
   "hero": "Seven",
   "why": "Medium Haunt 71->85, respawns 290->280s and 1.5%/min growth are pure profit for the fastest one-cycle clearer, refunding the 11-26 Haunt clear tax.",
   "indirect": true
  },
  {
   "hero": "Drifter",
   "why": "Richer Haunts, crates at 165s on his heavy-melee route, and Warden (41%) and Kelvin (43%) both nerfed in lanes he loses.",
   "indirect": true
  },
  {
   "hero": "Baba",
   "why": "Granny Long Legs light melee now deals 26+0.32 spirit (35% of heavy) and Feed The Birds casts while meleeing, on top of the S-tier wall she already was.",
   "indirect": false
  },
  {
   "hero": "Silver",
   "why": "Takes the full +4% base gun while four of her five losing lanes (Lady Geist, Holliday, Haze, Abrams) sit on the exclusion list, plus denser crates.",
   "indirect": true
  },
  {
   "hero": "Graves",
   "why": "Trooper siege partly refunds the 11-26 ghoul objective-damage cut and the 40% nearby share pays her directly for soloing a Walker.",
   "indirect": true
  }
 ],
 "losers": [
  {
   "hero": "Warden",
   "why": "Last Stand hero lifesteal 90->70%, range 12->11m, DPS 70->65 and stamina cooldown 4.5->5.25s in one patch, and he is excluded from the +4% base gun.",
   "indirect": false
  },
  {
   "hero": "Kelvin",
   "why": "Move speed 6.7->6.5m and Arctic Beam's slow and DPS now start at 25% and ramp over 2.5s, gutting his first-contact peel.",
   "indirect": false
  },
  {
   "hero": "Venator",
   "why": "Second straight patch excluded from carry gun scaling (per-boon growth on 11-26, base gun +4% now) with no item compensation in an empty item list.",
   "indirect": true
  },
  {
   "hero": "Vyper",
   "why": "On the exclusion list as a pure gun carry, so her lane opponents gain 4% base damage and she does not, and the respawn tax now starts at 0% net worth.",
   "indirect": true
  },
  {
   "hero": "Haze",
   "why": "Excluded from the +4% base gun a second patch running while her lane opponents gained it and +25 HP.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The +4% base gun damage is a targeted lane-trade nerf, not a global buff: the 11-name exclusion list is the point.",
   "why": "The five newly added names (Vyper, Kelvin, Lady Geist, Abrams, Rat King) are Valve admitting they already win the level-1 trade, so the patch narrows their edge instead of extending it.",
   "confidence": 0.7
  },
  {
   "claim": "Objective nearby bounty 25->40% kills the 'team takes the Walker, carry farms jungle' division of labour.",
   "why": "The finisher now keeps 40% of the bounty, so solo pushers (Mirage, Graves) get paid directly and the farming teammate gets less than before.",
   "confidence": 0.65
  },
  {
   "claim": "Trooper siege damage makes lane defence a standing obligation rather than a decision.",
   "why": "Troopers ramp from +0% at 10m to +25% to objectives at 30m, so a lane left unattended loses structures without a hero ever touching it.",
   "confidence": 0.6
  },
  {
   "claim": "The respawn tax broadening is a comeback lever with no new income attached, and it hits mobile assassins hardest.",
   "why": "The ramp now starts at 0% richer instead of 15%, so an assassin who banks early kill gold pays a longer death timer the moment they are above the enemy average.",
   "confidence": 0.6
  },
  {
   "claim": "Mid-Boss is now a comeback objective, not a win-more objective.",
   "why": "When ahead 15% the roar triggers at 60% HP and the rejuv crystal timer runs 9s instead of 7.5s, giving the behind team three extra seconds to deny it.",
   "confidence": 0.55
  }
 ],
 "uncertainties": [
  "Whether the richer Haunt cycle actually shortens games or just feeds the same one-cycle clearers who were already farming it.",
  "Whether the respawn tax broadening is felt at all or is cosmetic outside of high-net-worth carries.",
  "How far Warden actually falls: the T2 +20% hero lifesteal restores most of the 90->70% cut, so the real loss may be the 1m range and the stamina cooldown.",
  "Whether Silver's +4% base gun is enough to move her off D or just narrows the gap.",
  "Whether the 40% nearby objective share is large enough to change rotations or only shifts a few hundred souls."
 ],
 "what_to_watch": [
  "Seven's win rate and pick rate in week one — the cleanest read on whether the jungle refund is real.",
  "Whether split pushers (Mirage, Graves) climb, which would confirm trooper siege plus the 40% share is a real win condition.",
  "Warden's win rate after the Last Stand nerf, and whether builders move T2 to the front of the talent order.",
  "Mid-Boss contest and Rejuv denial rates — if the 60% roar threshold is being exploited, the handicap is working.",
  "Lane win rates for the 11 excluded heroes versus the rest, to test the targeted-nerf read on the base gun change."
 ],
 "biggest_changes": [
  {
   "kind": "system",
   "subject": "Jungle economy (Haunts)",
   "title": "Jungle pays 20% more and respawns faster",
   "why": "Medium Haunt bounty 71->85 with 1.5%/min growth and 10-15s faster respawns makes a full camp cycle the best income on the map.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Objectives (Trooper siege damage)",
   "title": "Creep waves now break structures after 10 minutes",
   "why": "Troopers ramp from +0% at 10m to +25% damage to objectives at 30m, so an unattended lane loses structures on its own.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Objective bounty distribution",
   "title": "Objective bounty now pays whoever is standing there",
   "why": "Nearby bounty share rose 25%->40%, so the solo finisher keeps far more of a Guardian or Walker kill.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Respawn / anti-snowball",
   "title": "Being ahead now costs you a longer respawn",
   "why": "The extra respawn timer now ramps from 0% to 20% richer instead of 15% to 30%, so nearly anyone on the winning team pays it.",
   "effect": "down"
  },
  {
   "kind": "system",
   "subject": "Mid-Boss",
   "title": "Mid-Boss handicaps the team that is ahead",
   "why": "When ahead 15% the roar triggers at 60% HP and the rejuv crystal timer runs 9s instead of 7.5s.",
   "effect": "neutral"
  },
  {
   "kind": "system",
   "subject": "Base gun damage (global, with exclusion list)",
   "title": "Base gun damage up 4%, but not for 11 heroes",
   "why": "Every hero except an 11-name list gains 4% base gun damage, so the excluded gun and melee bullies fall behind in lane trades.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Warden",
   "title": "Warden's Last Stand loses its fight sustain",
   "why": "Hero lifesteal 90%->70%, range 12m->11m and DPS 70->65, with T2's new +20% lifesteal only buying the old value back.",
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
  "hero": "Vyper",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Vyper is on the 11-name base gun damage exclusion list, so the +4% goes to her lane opponents and not to a pure gun carry.",
   "Reading the list as intent, she is one of the five newly added names \u2014 Valve already rates her level-1 trade, which is why she does not get the buff.",
   "Medium Haunt bounty 71->85 and 165s crates do little for a gun build with no heavy melee on the crate route.",
   "The respawn tax now starts at 0% net worth lead, so a dive carry who banks early kill gold pays a longer death timer."
  ],
  "build_changes": [
   "Do not plan to win the level-1 trade on base damage; play for the Close Quarters/Rapid Rounds spike instead.",
   "Split Shot is the only thing that makes the richer Haunt cycle worth taking between waves \u2014 sweep camps instead of contesting a lane you now lose on paper."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Off the +4% base gun list while her lane opponents get it \u2014 the level-1 trade gets harder.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Sinclair",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "He is not excluded from the +4% base gun damage, so his ~79% HVR/Opening Rounds lane opener gets the full buff.",
   "Flat +25 base HP is worth most on a low-HP caster frame that dies to one burst rotation.",
   "Troopers now deal up to +25% to objectives after 10m, and Vexing Bolt already does full structure damage \u2014 his siege is wave-backed now.",
   "The patch still pushes tempo, which works against a kit whose engage arrives late."
  ],
  "build_changes": [
   "Keep the cheap HVR/Opening Rounds package but drop it at the spirit pivot as before \u2014 the buff only funds lane, not a gun line."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Collects the +4% gun and +25 HP, but his kit still arrives late for a faster clock.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mina",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "She collects the +4% base gun damage and +25 HP that 11 heroes, including Warden, do not get.",
   "Medium Haunt bounty 71->85 with 1.5%/min growth pays her grouped-camp AoE clear on the route she already runs.",
   "Warden \u2014 a listed loss at 43% \u2014 took stamina cooldown 4.5->5.25s, Last Stand range 12->11m, DPS 70->65 and hero lifesteal 90->70%.",
   "The respawn tax starting at 0% net worth lead is a small tax on the early pick gold her dive earns."
  ],
  "build_changes": [
   "No swap: Dispel Magic at 52s is still a single cleanse per fight, so plan the dive around one dispel rather than two."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Warden's Last Stand nerf eases a losing lane; the gun and HP nudges are gravy.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Drifter",
  "in_notes": false,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.65,
  "direct_reasons": [],
  "indirect_reasons": [
   "He is not on the base gun exclusion list, a small gain on the only ranged item in his core (Stalker) and on lane trades.",
   "Medium Haunt bounty 71->85 with faster respawns rewards a bruiser who clears camps at full HP off Melee Lifesteal.",
   "Crate respawn 180->165s thickens the heavy-melee crate route only he and a few others can take.",
   "Warden (41%, his worst lane) lost Last Stand lifesteal 90->70%, 1m range, 5 DPS and 0.75s of stamina cooldown; Kelvin (43%) lost 0.2m move speed and his Arctic Beam slow now starts at 25% and ramps over 2.5s.",
   "Apollo's Riposte knockback covers less horizontal ground for the same airtime, softening the melee-proc tax on his brawl."
  ],
  "build_changes": [
   "Sweep Tough Crates between Haunt pulls on the 165s timer \u2014 it is now a scheduled income line, not an opportunistic one.",
   "Keep Melee Lifesteal first; the harder camps make sustain the farm stat, not damage."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Richer Haunts, faster crates, and Warden/Kelvin nerfs land squarely on his losing lanes.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Venator",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Venator is on the 11-name base gun damage exclusion list \u2014 the second straight patch he misses carry gun scaling after the +5% per-boon growth exclusion.",
   "His gun-bruiser core (Close Quarters, Battle Vest, Bullet Lifesteal, Berserker) has no item compensation; this patch's item list is empty.",
   "Nearby objective bounty share 25->40% rewards the hero who finishes the structure, which is a small help to his grenade/zone push.",
   "The respawn tax now starting at 0% net worth lead hits a well-farming front-liner."
  ],
  "build_changes": [
   "Lean the lane on Weakening Headshot and Battle Vest rather than base gun damage \u2014 you can no longer out-trade on raw bullet baseline.",
   "Hold the Grenade pivot; the anti-tank finisher is unaffected by the gun exclusion."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Second patch excluded from carry gun scaling; his lane damage falls further behind.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Victor",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not excluded from the +4% base gun damage, so his HVR/Opening Rounds weapon-tempo start (40% share, best WR cluster) gets stronger.",
   "Medium Haunt bounty 71->85 with 1.5%/min growth pays a sustain frontline that clears camps without backing.",
   "Flat +25 base HP is negligible on a tank but costs him nothing.",
   "Mid-Boss now roars at 60% HP and hands a 9s crystal timer to the team that is ahead, which is a small brake on the leads his grind-down shell builds."
  ],
  "build_changes": [
   "Take the richer Haunt cycle on rotation; Torment Pulse/Escalating Exposure clear it at full HP, so the +20% Medium Haunt bounty is nearly free income."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched, and the richer jungle pays a frontline that clears it at full HP.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Paige",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "She is not on the exclusion list, so the +4% base gun damage partly repays the 10-30 bullet 35->32 cut on the hero whose identity is lane pressure.",
   "Crate respawn 180->165s makes her ~2:30 crate route slightly denser on the same 36+4.0/min payout.",
   "Troopers deal up to +25% to objectives after 10m, so the lane pressure she wins now converts into structure damage without her standing there.",
   "The respawn tax starting at 0% net worth lead barely touches a support who rarely tops the net-worth chart."
  ],
  "build_changes": [
   "The HVR/Opening Rounds opener is stronger again \u2014 keep buying both, and keep the crate sweep timed to the shorter respawn."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "The +4% base gun repays her 10-30 bullet cut; lane pressure stays top tier.",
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
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Billy is on the 11-name +4% base gun exclusion list, a real cost for a point-blank lane bully whose damage is Close Quarters gun plus melee.",
   "Crate respawn 180->165s feeds his heavy-melee route along with the richer Haunt cycle.",
   "Warden (41%, his worst lane) lost Last Stand lifesteal 90->70%, 1m range, 5 DPS and gained 0.75s stamina cooldown; Kelvin (40%) lost 0.2m move speed and his Arctic Beam slow now starts at 25% and ramps.",
   "The respawn tax now starting at 0% net worth lead taxes the early lane lead he converts.",
   "Paige, a listed loss at 47%, got the +4% base gun he did not."
  ],
  "build_changes": [
   "Shift lane value off base gun onto Blasted uptime and Spirit Snatch conversions; the exclusion narrows the free right-click trade."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Off the gun list, but Warden and Kelvin both got nerfed in lanes he loses.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Graves",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "She is not on the exclusion list, so her gun gets the +4% base damage on top of the +5% per-boon growth she already kept.",
   "Troopers deal +0%->+25% to objectives after 10m, which partly refunds the 11-26 ghoul -25% objective damage on her split push.",
   "Nearby objective bounty share 25->40% pays her directly for soloing a Walker \u2014 exactly the split-push pattern her kit runs.",
   "The respawn tax now ramping from 0% net worth lead means the richest carry on the winning team pays the longest death timer.",
   "None of her mobile-assassin counters (Holliday, Lash, Yamato, Calico, Drifter) were weakened, and Mina got slightly better."
  ],
  "build_changes": [
   "Time the Jar of Dead wave with the post-10m trooper siege and take the Walker yourself for the 40% nearby share instead of splitting it.",
   "Do not chain crate routes at low HP \u2014 Barrel Mimic and her two-stamina frame still punish it."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Split push pays more from trooper siege and solo bounty, but her lead now pays respawn tax.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Rem",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not excluded from the +4% base gun damage, so his HVR/Opening Rounds lane package gets a small lift.",
   "Medium Haunt bounty 71->85 and faster respawns make the harder camps worth healing through, and a percent-max-HP heal gains value exactly where the team bleeds HP.",
   "Flat +25 base HP matters most on his low-HP frame.",
   "Nothing here addresses his only measured loss (Haze 46%), and the tempo shift still ends fights before his sustain pays."
  ],
  "build_changes": [
   "Heal your jungler through the richer Haunt cycle rather than only lane \u2014 the percent-max-HP heal is now a farm-enabler, not just a lane tool."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Harder camps make his max-HP heal worth more; he still loses the heal slot to Ivy.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

Vyper:
  name: Vyper
  role: gun carry
  archetypes:
  - gun carry
  tier: D
  trend: rising
  why: Pure-gun carry who is not on the per-boon bullet-growth exclusion list, so
    she closes the late gun curve on the six carries the patch skipped, and Apollo
    losing Riposte's bullet trigger and disarm removes the punish on her close-range
    brawl. Her spirit-amp splice stays gutted and permanent Buff Container Bullet
    Resist still taxes her damage type, so this is a curve shift, not a tier jump.
  core_items:
  - Close Quarters
  - Rapid Rounds
  - Split Shot
  - Burst Fire
  - Quicksilver Reload
  build_variants:
  - Gun build
  - Spirit-amp
  - Survive-the-CC
  enabled_by:
  - no-CC lobbies
  - gun-cycle/reload smoothing (09-16)
  - Paige
  countered_by:
  - CC/knockup comps
  - Lash
  - Billy
  - Yamato
  - Apollo
  - Dynamo
  - Mo & Krill
  - The Doorman
  - Plated Armor buyers (hard-counter the spirit-on-hit splice)
  last_changed_patch: Minor Update - 09-16-2026
  notes: '11-26: no direct change; +5% bullet damage growth per boon (she is not on
    the exclusion list) plus Apollo''s Riposte bullet-trigger loss help her, while
    8% less base HP and 10% harder troopers raise the cost of her early dives.

    11-04: no direct change; Mo & Krill''s Scorn 1.2x->1.3x and Burrow radius +0.5m
    make the lift/combo dive on her cleaner.

    10-20 Shh...: no direct change; Bullet Resist container rolls tax her gun all
    game and Barrel Mimics punish crate chains she cannot disengage from.'
  builds:
  - name: Gun build
    damage: gun
    core_items:
    - Close Quarters
    - Rapid Rounds
    - Split Shot
    - Burst Fire
    popularity: primary
    notes: 'Now the main carry path: with Mercurial Magnum gutted (base 25->20%, scaling
      0.49->0.38) and Plated Armor blocking her spirit on-hit, the old near-universal
      (79-93%) spirit splice is weakened. Swift Striker (58%) and Tesla Bullets (52%)
      stay flex adds for close-range/AoE, though Tesla''s damage is now blocked by
      Plated Armor too.'
  - name: Survive-the-CC
    damage: hybrid
    core_items:
    - Grit
    - Spirit Shielding
    - Stamina Mastery
    - Unstoppable
    - Debuff Reducer
    popularity: niche
    notes: Defensive overlay (47-71% share) into knockup/CC comps - Unstoppable +
      Debuff Reducer keep the gun online vs Dynamo and Mo & Krill; more load-bearing
      now that her spirit-amp damage is gone.
  matchups:
    beats:
    - Wraith
    - Ivy
    - Shiv
    - Haze
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    57%, Ivy 53%, Shiv 52%, Haze 52%. Worst: Lady Geist 43%.'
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
  why: Burst caster whose Vexing Bolt does full objective damage again, restoring
    the structure pressure the 10-05 trim removed, and whose burst ceiling rises twice
    over from amps now applying to flat ability/item damage and 8% lower base HP on
    his targets. The copy-duration 12->9s and copied-kit CD 40%->60% nerfs still cap
    him, and none of his diver counters (Lash, Yamato, Calico) lost anything.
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
  notes: "11-26: Vexing Bolt no longer does reduced damage to objectives (his only\
    \ structure pressure is back); the amp rework and base HP -8% raise his burst,\
    \ but Dispel Magic 45->52s thins the CC answer he needs and his counters were\
    \ untouched.\n10-05: broad trim \u2014 HP regen 2->1, gun falloff 25-61->20-60\
    \ (also on Spectral Assistant), bullet 17.76->16.5, Rabbit Hex radius 6.5->6m\
    \ / T3 +3->+2m, Audience Participation copy 12->9s and copied-kit CD 40%->60%,\
    \ Vexing Bolt halved vs objectives.\n\nChangelog: 09-16 - no Sinclair line; divers\
    \ that beat him gained from the tempo push, his winning matchups (Wraith, Paradox)\
    \ shrink, and no spirit/duration item moved. Net flat."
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
Mina:
  name: Mina
  role: mobile spirit assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: D
  trend: falling
  why: 'Mobile burst assassin whose nuke got smaller: Love Bites spirit scaling 1.85->1.5
    takes roughly a fifth off her burst (T2''s +0.35 repays part), base regen 2->1.5
    and Sanguine Retreat T3 4m->3m thin the sustain and reach her dive needs. Dispel
    Magic at 52s strips the second cleanse from her ~96-100% backbone in the patch
    that raised burst ceilings; Sanguine Retreat recast paying charge items is her
    one real gain.'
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: '11-26: Love Bites scaling 1.85->1.5 with T2 now +0.35, base regen 2->1.5,
    Sanguine Retreat T3 4m->3m plus a new 2nd->3rd cast delay; Dispel Magic 45->52s
    cuts her dispel backbone to one per fight. Sanguine Retreat recast now grants
    charges on Spellslinger/Radiant Regeneration.

    11-04: no direct change; Mo & Krill''s Scorn/Burrow buffs and Ivy''s rebound from
    the anti-heal stack cut harden her two worst matchups.

    10-20 Shh...: no direct change; grouped Haunt camps and new districts suit her
    AoE clear and dive routes, but the tank frontline she cannot kill got better.'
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
    - Infernus
    - Venator
    - Silver
    - Paradox
    loses_to:
    - Lady Geist
    - Seven
    - Warden
    - Holliday
    - Yamato
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    56%, Infernus 53%, Venator 53%, Silver 52%, Paradox 51%. Worst: Lady Geist 42%,
    Seven 42%, Warden 43%, Holliday 43%, Yamato 45%.'
  confidence: 0.7
  released_on: null
  provisional: false
Drifter:
  name: Drifter
  role: melee bruiser
  archetypes:
  - mobile assassin
  - tank/frontline
  tier: B
  trend: rising
  why: Blind-pickable spirit-melee bruiser whose sustain and crate access still carry
    him, but Apollo's Riposte now procs on melee hits, taxing the brawl he wins 59%;
    no hard CC or closing mobility keeps him off the top tiers.
  core_items:
  - Melee Lifesteal
  - Stalker
  - Spirit Strike
  - Mystic Burst
  - Spirit Snatch
  - Veil Walker
  - Healbane
  - Trophy Collector
  - Tankbuster
  build_variants:
  - Spirit melee bruiser
  - Anti-heal bruiser
  enabled_by:
  - blind-pickable
  - built-in anti-heal
  - tempo/early-snowball meta
  - Stalker (weapon T2)
  - new districts + Steam Vents (stealth-reveal sense)
  - Heavy-Melee Tough Crate routes (melee core)
  countered_by:
  - Dynamo
  - Mo & Krill
  - Apollo
  - Vyper
  - anti-heal (single-source Healbane, Toxic Bullets)
  - CC/silence
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Minor Update - 11-27-2026 (indirect): Apollo's Riposte now procs on melee\
    \ hits (20s cd, longer T2 debuff), so melee trades into Apollo \u2014 a lane he\
    \ wins 59% \u2014 are riskier; bait the parry before committing Spirit Strike.\n\
    11-26: no direct change; Kelvin (Arctic Beam 0.38->0.32, T2 0.6->0.5, +1s cd)\
    \ and Ivy (-6% HP per boon) both trimmed, harder Haunts favour his lifesteal sustain,\
    \ and heavy melee now resolves when immobilised (crate access protected).\n11-04:\
    \ Healbane 2-source cut 57.8->54.7% devalues the anti-heal bruiser variant; Apollo's\
    \ Riposte disarm and Mo & Krill's Scorn 1.2x->1.3x harden two losing lanes."
  builds:
  - name: Spirit melee bruiser
    damage: spirit
    core_items:
    - Melee Lifesteal
    - Stalker
    - Spirit Strike
    - Mystic Burst
    - Spirit Snatch
    popularity: primary
    notes: Spirit-proc melee core; earliest spikes (Melee Lifesteal 1.5m, Stalker
      5.3m) win lane duels and dive squishies.
  - name: Anti-heal bruiser
    damage: hybrid
    core_items:
    - Veil Walker
    - Healbane
    - Trophy Collector
    - Tankbuster
    - Superior Duration
    popularity: secondary
    notes: "Mid-game survivability, anti-heal and extended ult duration \u2014 the\
      \ pick into healing comps and tanky fronts."
  matchups:
    beats:
    - Venator
    - Apollo
    - Pocket
    - Graves
    - Mina
    loses_to:
    - Warden
    - Ivy
    - Kelvin
    - Holliday
    - Billy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    58%, Apollo 57%, Pocket 56%, Graves 55%, Mina 54%. Worst: Warden 41%, Ivy 42%,
    Kelvin 43%, Holliday 44%, Billy 45%.'
  confidence: 0.72
  released_on: null
  provisional: false
Venator:
  name: Venator
  role: gun carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: D
  trend: rising
  why: Gun-bruiser whose Hex-Lined Snap Trap can no longer be destroyed before arming
    or by weapon-damage abilities, deleting the Graves counter that cost him his last
    tier, and whose Melee Resist now counts boon Bullet Resist so the Battle Vest/Bullet
    Lifesteal shell finally pays. Gutshot 23s->20s and the grenade/trap collision
    fixes sharpen the zone; long-range poke (Vindicta, and the Sharpshooter nerf did
    not help her enough) still out-ranges him.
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
  notes: "11-26: Snap Trap not destructible before arming and immune to weapon-damage\
    \ abilities (the Graves counter is gone), T3 amplifies pure damage, Melee Resist\
    \ now includes boon Bullet Resist, Gutshot 23->20s, grenade/trap no longer snag\
    \ on curbs; Rejuv bounty now splits team-wide (personal income cut).\n10-20 Shh...:\
    \ Graves' gun destroys his traps \u2014 the pre-placed lane-vision/zoning habit\
    \ now has a popular counter; tier A->B. Against a Graves, hold traps for fight\
    \ setup instead of pre-placing them.\n09-16: Ira Domini now works with Ricochet/Split\
    \ Shot (3 bolts); Weakening Headshot -13->-12% nudges his lane shred relative\
    \ to buffed Hollow Point."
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
  why: 'Sustain frontline the patch fed: Spirit Lifesteal, Infuser and Torment Pulse
    compound his grind-down shell, and Healbane''s stacked ceiling falling 82.2->72%
    makes the anti-heal that counters him weaker. Healing Booster''s rework still
    delays his early curve.'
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
  notes: "11-04: no direct change; Healbane's 4-stack ceiling 82.2->72% weakens the\
    \ stacked anti-heal that counters his sustain shell.\nHalloween 2026: Aura of\
    \ Suffering T3 +15%->+16%; Spirit Lifesteal, Infuser (6->8 spirit, 75% active\
    \ lifesteal) and Torment Pulse +4% melee resist feed the grind-down core, while\
    \ Healing Booster lost its Extra Regen link and +3 regen \u2014 buy it standalone,\
    \ later.\n10-20 Shh...: no direct change; harder Haunt camps, longer PvE routes\
    \ and Buff Container Bullet/Spirit Resist rolls feed his sustain stack \u2014\
    \ A held."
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
    - Venator
    - Mina
    - Shiv
    - Billy
    - Wraith
    loses_to:
    - Lady Geist
    - Seven
    - Drifter
    - Ivy
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    56%, Mina 55%, Shiv 53%, Billy 53%, Wraith 53%. Worst: Lady Geist 46%, Seven 46%,
    Drifter 47%, Ivy 47%, Abrams 48%.'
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
  why: Lane-bully frontline whose Blasted amp now lands on every bullet and against
    barriers, backed by the Rising Ram max-HP window and the 25s Blasted cooldown.
    He still bleeds to ranged-kite lanes and stacking anti-heal, and Apollo's melee-proc
    Riposte taxes his close-range brawl.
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
  notes: 'Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee
    hits (20s cd, longer T2 debuff), a small tax on Billy''s Spirit Snatch/Close Quarters
    brawl into that lane.

    11-26: Blasted bullet amp now applies vs barriers and no longer skips every other
    bullet at low weapon damage, Bashdown resolves faster when immobilised, Rising
    Ram resumes after Kinetic Carbine Time-Stop; he also gains the +5% per-boon bullet
    growth (not on the exclusion list) against Buff Container Bullet Resist rises.

    10-30 Halloween + Gameplay Update: Rising Ram T3 +10%->+15% max HP for 16s->20s
    and Blasted 27->25s; Torment Pulse +4% melee resist plus the Radiant Regeneration/Healbane
    trims on Shiv help, but tick souls to the two poorest blunt the lane lead he converts.'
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
  trend: falling
  why: Still the best gun-summoner split pusher, but 5% less cycle rate, 6.7m->6.5m
    move speed and ghouls doing 25% less to objectives trim both the kiting to her
    ~25-minute window and the split-push that funds it, and her trap-clearing utility
    into Venator is gone now that his traps are immune to weapon damage. She does
    take the +5% per-boon bullet growth the six dedicated carries were excluded from,
    which partly repays the fire-rate cut.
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
  notes: "11-26: 5% slower cycle rate, move speed 6.7->6.5m, ghouls -25% damage to\
    \ objectives, Split Shot multi-hero bonus now actually applies; trap-clearing\
    \ into Venator is dead (traps immune to weapon damage before arming), and the\
    \ snapshot's 57.5% WR still conflicts with the KB's 48.5%/21% \u2014 recheck before\
    \ re-tiering.\n10-30 Halloween + Gameplay Update: move speed 7->6.7, bullet damage\
    \ per boon -4%, Grasping Hands deploy 0.6->0.8s and easier to double-jump, Borrowed\
    \ Decree spawn-time cut moved T2->T3; Echo Shard post-cast 0.5->0.2s offsets for\
    \ the summoner core.\n10-20 Shh...: tier C->B, trend rising \u2014 trap-clearing\
    \ into Venator is a real draft lever, but Barrel Mimics punish her low-HP, two-stamina\
    \ crate chains."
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
Rem:
  name: Rem
  role: support/healer
  archetypes:
  - support/healer
  tier: D
  trend: rising
  why: "Coin-flip support whose percent-max-HP heal is the one thing the harsher jungle\
    \ rewards \u2014 Haunts hit 30% harder \u2014 and Healing Nova's spirit scaling\
    \ 1.1->1.25 is throughput on the stat line he actually stacks; still loses the\
    \ heal-slot duel to Ivy and the tempo meta ends fights before his sustain pays."
  core_items:
  - Extra Charge
  - Healing Booster
  - Improved Spirit
  - Extra Spirit
  - Arcane Surge
  - Grit
  - Extra Regen
  - Guardian Ward
  - Superior Duration
  - Divine Barrier
  build_variants:
  - Spirit heal support
  - Vitality frontline shell
  - Lane gun package
  enabled_by:
  - percent-max-HP heal
  - cleanse
  - harder Haunt camps reward sustain
  - spread-out vaults (Bell Tower now three)
  - Abrams
  - Billy
  - Shiv
  - Viscous
  - Dynamo
  - Divine Barrier
  countered_by:
  - anti-heal
  - trimmed healing items
  - Ivy
  - Lash
  - Drifter
  - Yamato
  - Holliday
  - tempo meta
  last_changed_patch: Minor Update - 09-16-2026
  notes: "11-26 Minor: no direct change; Healing Nova spirit scaling 1.1->1.25 is\
    \ throughput on his spirit-heal shell and 30%-harder Haunts raise the value of\
    \ his percent-max-HP heal, though health snacks 180->120s cheapen part of the\
    \ job \u2014 held D/rising.\n\n11-04 Minor: no direct change; Healbane's stacked\
    \ heal-cut ceiling 82.2->72% protects his percent-HP heal from multi-source anti-heal,\
    \ but Mo & Krill's Scorn/Burrow buffs sharpen a listed loss \u2014 held D/rising.\n\
    \n10-20 Shh...: no direct change; harder corridor camps raise the value of his\
    \ percent-max-HP heal on the farm route, but Healing Snacks do part of his job\
    \ for free and he still loses the heal-slot duel to Ivy \u2014 held B/rising."
  builds:
  - name: Spirit heal support
    damage: spirit
    core_items:
    - Extra Charge
    - Healing Booster
    - Improved Spirit
    - Extra Spirit
    - Arcane Surge
    popularity: primary
    notes: Stacks spirit power and heal amps to scale the percent-max-HP heal and
      Naptime/Pillow Toss utility; the default Rem build (Extra Charge 93% at 5.4
      min).
  - name: Vitality frontline shell
    damage: hybrid
    core_items:
    - Grit
    - Extra Regen
    - Guardian Ward
    - Superior Duration
    - Divine Barrier
    popularity: secondary
    notes: Early survival shell so Rem can hold heal range on the frontline; Divine
      Barrier (45%, 55.8% WR) is the late payoff for fights.
  - name: Lane gun package
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    popularity: niche
    notes: Very early (1.6/4.4 min) last-hit and poke tools for lane control, not
      a carry build.
  matchups:
    beats: []
    loses_to:
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Haze 46%.'
  confidence: 0.6
  released_on: null
  provisional: false


## What to do

Produce the post-patch knowledge base state for the heroes in this batch. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **hero_updates**: for each mover, the fields that changed. Allowed fields: role, archetypes, trend, why, core_items, builds (full replacement list of {name, damage, core_items, popularity, notes}), enabled_by, countered_by, notes. When an item change kills or creates a build, update `builds`, not just `notes`. Set `last_changed_patch` to "Minor Update - 11-29-2026" for heroes that had direct changes. `why` is 1-2 sentences of present-tense state ("strong because X; weak to Y"), not a changelog. `notes` may hold a short changelog line (keep the last 3 lines, newest first). Do not write `tier`, `matchups` or `matchup_notes`: they come from measured match data. Do not touch heroes not in this batch.

   For each hero, output only the fields whose value actually changes. Omit any field that stays the same — omitted fields are kept as-is in the KB. Include `builds` only if at least one build is created, killed, or its core items change; when you include it, it is a full replacement list. Include `matchups` only if a matchup changes.
2. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "hero_updates": {"Hero Name": {"trend": "falling", "why": "...", "core_items": ["..."], "last_changed_patch": "...", "notes": "..."}},
  "change_log": ["Hero Name: trend stable -> falling (Card Trick heal nerfs + Veil Walker loss)", "..."]
}
