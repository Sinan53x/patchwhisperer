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
  "hero": "Infernus",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71->85 with faster respawns and 1.5%/min growth refunds the 11-26 camp-clear tax on his one-cycle burn clear.",
   "He is not on the gun-damage exclusion list, so he takes the +4% base gun damage and +25 base HP.",
   "Tempo shift toward faster games trims his late-scaler window."
  ],
  "build_changes": [
   "Farm the richer Haunt cycle harder before the 20m spike; the jungle now pays for the Dashfernus core."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Jungle pays again and he's off the gun exclusion list \u2014 small but real gains.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Seven",
  "in_notes": false,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.65,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71->85, respawns 290->280s and 1.5%/min growth are pure profit for the fastest one-cycle clearer.",
   "Objective nearby bounty share 25->40% slightly devalues his farm-while-team-takes-objective pattern.",
   "Broadened respawn tax (0-20% instead of 15-30%) makes his deaths as the richest player costlier."
  ],
  "build_changes": [
   "Prioritize the Haunt cycle over early skirmishes; Monster Rounds/Cultist Sacrifice pay more per camp again."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "The jungle tax is refunded \u2014 Seven's farm engine is the best income plan on the map again.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Vindicta",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Excluded from the +4% base gun damage a second patch running while her lane opponents gained it.",
   "+25 base HP is a token buffer on a low-HP flyer.",
   "Trooper siege damage after 10m lets waves pressure structures she used to chip from range."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Another patch where every other gun hero's baseline rises and hers doesn't.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Lady Geist",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Richer, faster Haunt cycle feeds her Monster Rounds/sustain clear.",
   "Tank/frontline archetype up: sustain shells clear camps without backing.",
   "Excluded from the +4% base gun damage, a small relative loss on her gun-bruiser build."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Jungle income up suits her sustain shell; the gun exclusion barely dents an S-tier bruiser.",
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
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Crates respawn 180->165s densifies the heavy-melee crate route only he and other melee tanks can sweep.",
   "Richer Haunt cycle suits his Siphon sustain clear.",
   "Excluded from the +4% base gun damage, a small relative loss."
  ],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Faster crate respawns and a richer jungle feed his uncontestable melee farm route.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Wraith",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Card Trick T3 now also adds +8% card generation rate, a late-game buff to her ability cycle."
  ],
  "indirect_reasons": [
   "Excluded from the +4% base gun damage while lane opponents gained it.",
   "+25 base HP is a small buffer on a low-HP carry."
  ],
  "build_changes": [
   "Card Trick T3 is now worth taking on the spirit on-hit line; still not a reason to skip the gun core."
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
  "hero": "McGinnis",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not on the gun-damage exclusion list, so she takes +4% base gun damage for the gun-turret line.",
   "Richer Haunt cycle rewards turrets clearing grouped camps from cover.",
   "Objective nearby bounty share 25->40% and trooper siege damage reward her presence at structure kills."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Gun-turret line gets the +4% base gun and the richer jungle suits her cover-clear.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Paradox",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not on the gun-damage exclusion list, so she takes +4% base gun damage \u2014 but her primary ability-burst build barely uses it.",
   "Broadened respawn tax (0-20%) makes her pick-gold deaths costlier.",
   "+25 base HP is a small buffer on a low-HP picker."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "The +4% gun helps the demoted carbine line, not the ability-burst build she actually plays.",
  "verdict": "watch",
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
   "Objective nearby bounty share 25->40% rewards the initiator who is actually at the structure kill.",
   "Not on the gun-damage exclusion list, so he takes +4% base gun damage and +25 base HP.",
   "Broadened respawn tax barely touches a support who sits below average net worth."
  ],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Objective bounty now pays the player standing there \u2014 good for a teamfight initiator.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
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
  "indirect_reasons": [
   "Excluded from the +4% base gun damage.",
   "Richer Haunt cycle raises dome/sustain value.",
   "Objective nearby bounty share 25->40% rewards his presence at structure fights."
  ],
  "build_changes": [
   "Treat Arctic Beam as a sustained slow, not a first-hit peel; hold the beam 2.5s to reach full slow."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Beam opens at 25% DPS and 25% slow and he's 0.2m slower \u2014 his first-contact pressure is worse, but the dome keeps him at S.",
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
    "text": "Ramps 25% to 100% over 2.5s of contact",
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Slow ramp",
    "old": null,
    "new": null,
    "text": "Starts at 25% of full value, ramps over 2.5s",
    "effect": "bad",
    "ability": "Arctic Beam"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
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
  why: "Burn carry whose DoT is a direct beneficiary of the amp rework \u2014 Escalating\
    \ Exposure and Mystic Vulnerability now amplify flat burn and item damage \u2014\
    \ and who sits outside the excluded gun list, so his per-boon bullet growth rose\
    \ 5%. Still folds to displacement-plus-burst that negates low-HP kiting (Dynamo,\
    \ Bebop), and the harder Haunt camps tax his one-cycle clear."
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
  notes: 'Minor Update - 11-26-2026 (direct): Napalm initial radius 0.5->0.75m makes
    the throw connect more often; the amp rework raises his flat burn/item damage
    ceiling and he is not on the excluded gun list (+5% bullet growth per boon), while
    Haunt spirit resist +10% and 8% lower base HP trim his one-cycle clear and early
    kiting.

    Halloween 2026 + Gameplay Update (10-30, direct): Napalm T2 lifesteal 15->20 and
    Concussive Combustion T3 +0.4 spirit scaling lift the Dashfernus line; Spirit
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
Seven:
  name: Seven
  role: spirit carry
  archetypes:
  - spirit carry
  - late scaler
  tier: S
  trend: falling
  why: 'Jungle-payout carry whose farm engine got taxed rather than broken: Haunts
    hit 30% harder with +10% spirit resist and pay 5% less, so the fastest one-cycle
    clearer now bleeds HP and clears slower on the exact camps his identity is built
    on. The amp rework helps his Escalating Exposure stacking, but 8% lower base HP
    makes his pre-AoE dive deaths more frequent.'
  core_items:
  - Mystic Vulnerability
  - Escalating Exposure
  - Healbane
  - Spirit Lifesteal
  - Arcane Surge
  - Monster Rounds
  - Cultist Sacrifice
  build_variants:
  - Spirit AoE carry
  - Farm/tempo hybrid
  enabled_by:
  - Abrams
  - Billy
  - Dynamo
  - Mo & Krill (frontline that makes space)
  - fastest clear of nine behavior-varied Haunt camps (Storm Cloud/Static Charge)
  - guaranteed high-value Tough-Crate routes
  - Healbane vs sustain comps
  countered_by:
  - Calico (dive)
  - Yamato (mobile burst)
  - Holliday (mobile burst)
  - Bebop (Hook CC-lock)
  - tempo/invade meta
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Minor Update - 11-26-2026 (indirect): Haunt abilities +30% damage with +5%\
    \ bullet/+10% spirit resist and -5% bounty tax his one-cycle clear; Spirit Lifesteal\
    \ becomes load-bearing earlier and Monster Rounds/Cultist Sacrifice pay less per\
    \ camp. Comeback souls -5% and 8% lower base HP cut both his catch-up lever and\
    \ his pre-AoE survivability.\nMinor Update - 11-04-2026 (indirect): Healbane stack\
    \ ceiling 82.2%->72% and 2-stack 57.8%->54.7% make his anti-heal counter-build\
    \ less of a hard counter when a teammate already runs one; one Healbane remains\
    \ core. Ivy \u2014 a listed Seven loss \u2014 rebounds from the same cap.\nHalloween\
    \ 2026 + Gameplay Update (10-30, direct): Static Charge T3 stun 0.9->1.1s; Spirit\
    \ Lifesteal +2/+2% and Healbane's multi-source anti-heal stacking are both core,\
    \ and Haunt bounty/growth +10% is pure profit for the fastest one-cycle clearer\
    \ \u2014 the new comeback levers also drop the 'farm a lead only' cap on a behind\
    \ Seven.\nShh... This Won't Hurt a Bit. (10-20, indirect): nine behavior-varied\
    \ Haunt types (grouped/chasing) make the fastest camp clear the biggest income\
    \ lever in the game; he has no crate or Barrel Mimic route and does not need one."
  builds:
  - name: Spirit AoE carry
    damage: spirit
    core_items:
    - Arcane Surge
    - Healbane
    - Mystic Vulnerability
    - Spirit Lifesteal
    - Escalating Exposure
    popularity: primary
    notes: Storm Cloud/Static Charge AoE with Escalating Exposure + Mystic Vulnerability
      stacking damage, Healbane + Spirit Lifesteal for sustain in extended fights.
  - name: Farm/tempo hybrid
    damage: hybrid
    core_items:
    - Monster Rounds
    - Extra Stamina
    - Cultist Sacrifice
    popularity: secondary
    notes: Early Monster Rounds and Cultist Sacrifice bankroll his fast jungle clear
      and soul lead; the 'best solo-queue farmer' identity, taken before the spirit
      core.
  matchups:
    beats:
    - Paradox
    - Mina
    - Bebop
    - Abrams
    - Billy
    loses_to:
    - Vindicta
    - Lady Geist
    - Kelvin
    - Haze
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    61%, Mina 58%, Bebop 57%, Abrams 56%, Billy 54%. Worst: Vindicta 45%, Lady Geist
    45%, Kelvin 45%, Haze 49%, Holliday 50%.'
  confidence: 0.52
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
  why: 'Max-range poke carry squeezed from both sides: Sharpshooter falloff +20->+18%
    and the 45->42m orb drop with 7% less pickup remove damage at the edge and the
    safe farm that funded it, and she is one of six heroes excluded from the +5% per-boon
    bullet growth. Her gun core is intact, so she is a weaker version of the same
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
  notes: "Minor Update - 11-26-2026 (indirect): Sharpshooter falloff +20->+18%, orb\
    \ drop 45->42m with 7% less pickup range, exclusion from the +5% per-boon bullet\
    \ growth, and a cheaper Cheat Death (90->105s) for everyone else cost her poke,\
    \ farm and her anti-burst plan at once.\nHalloween 2026 + Gameplay Update (10-30,\
    \ indirect): High-Velocity Rounds velocity 60->45% removes the max-range guarantee\
    \ her gun core buys first and air drag 0.35->0.5 taxes every airborne exit; the\
    \ roofs and hub-fight value are unchanged, the range is not.\nCity Never Sleeps\
    \ (09-29, indirect): new roofs/high ground and telegraphed Plaza/Bell Tower hub\
    \ fights favor her max-range poke; flyer tax unchanged.\n09-16 (indirect): global\
    \ slows now bite air drag and Silver's Weighted Bola grounds Flight \u2014 anti-flyer\
    \ tax offsets her tempo gains, so she held A."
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
    - Shiv
    - Venator
    - Seven
    - Nurse Harrow
    - Drifter
    loses_to:
    - Lady Geist
    - Kelvin
    - Billy
    - Ivy
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 58%,
    Venator 56%, Seven 55%, Nurse Harrow 55%, Drifter 54%. Worst: Lady Geist 44%,
    Kelvin 45%, Billy 46%, Ivy 47%, Haze 48%.'
  confidence: 0.63
  released_on: null
  provisional: false
Lady Geist:
  name: Lady Geist
  role: spirit bruiser
  archetypes:
  - tank/frontline
  - late scaler
  - spirit carry
  tier: S
  trend: falling
  why: "Regen frontline whose nuke no longer opens the trade: Essence Bomb lost damage,\
    \ scaling, arm time and T2 and now costs 50% self damage, so the Soul Exchange\
    \ finisher and the Extra Regen/Mystic Regeneration shell carry the kit. The 56.5%\
    \ win rate keeps her S-tier, but Baba and Apollo \u2014 two of her wins \u2014\
    \ both got buffed this patch."
  core_items:
  - Extra Regen
  - Monster Rounds
  - Mystic Regeneration
  - Radiant Regeneration
  - Kinetic Dash
  - Berserker
  - Spirit Resilience
  build_variants:
  - Regen gun-bruiser
  - Spirit Soul-Exchange
  enabled_by:
  - regen gun-bruiser core (Extra Regen/Mystic Regeneration) untouched
  - harder Haunt camps (regen/sustain value)
  - Buff-Container Spirit Resist
  - Life Drain T3 spirit scaling buff
  - Essence Bomb T3 +4%
  - 'falling spirit-caster rivals: Celeste, Pocket, Mina'
  - Soul Exchange fight-winning ult
  - 'frontline partners: Abrams, Mo & Krill, Dynamo'
  countered_by:
  - 'anti-heal: Decay, Healbane'
  - Radiant Regeneration nerf (hits 98% of her games)
  - tempo meta + comeback rework vs farm-then-scale
  - Lash (S) dive/burst
  - Yamato (S) burst assassin
  - Silver (S) gun tank that out-damages and out-tanks her
  - silence/burst before Soul Exchange
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-27-2026 (indirect): Baba \u2014 a near-even 50% lane \u2014\
    \ got Threadsap 12->18 damage and Granny Long Legs spirit scaling 0.6->0.9; Apollo,\
    \ whom she beats 63%, took small Riposte buffs (cooldown 22->20s, T2 debuff +1->+1.25s).\n\
    Minor Update - 11-26-2026 (direct): Essence Bomb 90->85 damage, 1.35->1.3 spirit\
    \ scaling, arm time 0.65->0.8s, self damage 30->50% and T2 +50->+45 \u2014 the\
    \ bomb is now a follow-up, not an opener. Mystic Reverb no longer launders Spellbreaker's\
    \ reduction, so Tankbuster is the better post-20m slot into Spellbreaker buyers.\n\
    Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72% with 20%\
    \ faster decay makes her Extra Regen/Mystic Regeneration/Radiant Regeneration\
    \ core harder to fully suppress; she buys no Healbane, so the trim is pure upside,\
    \ and Drifter's anti-heal bruiser variant is hit."
  builds:
  - name: Regen gun-bruiser
    damage: hybrid
    core_items:
    - Extra Regen
    - Monster Rounds
    - Mystic Regeneration
    - Radiant Regeneration
    - Juggernaut
    - Kinetic Dash
    - Berserker
    popularity: primary
    notes: 'Regen-first opener still survives a losing lane, but the out-of-combat
      half is gone: Radiant Regeneration only fires in combat now, so Juggernaut (+8->+15
      regen) replaces the Healing Booster line as the cheap regen top-up; Soul Exchange
      remains the finisher.'
  - name: Spirit Soul-Exchange
    damage: spirit
    core_items:
    - Mystic Regeneration
    - Radiant Regeneration
    - Mystic Burst
    - Bullet Resist Shredder
    - Spirit Resilience
    - Spirit Lifesteal
    popularity: secondary
    notes: Caster-leaning variant; Essence Bomb 1.22->1.35 buys the kill window, but
      the trimmed spirit scaling on Radiant Regeneration (0.35->0.25) hits the variant
      that stacks the most spirit hardest, so sustain shifts into Spirit Lifesteal.
  matchups:
    beats:
    - Calico
    - Silver
    - Pocket
    - Venator
    - Celeste
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Calico
    64%, Silver 62%, Pocket 62%, Venator 61%, Celeste 60%. Worst: .'
  confidence: 0.55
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
    \ Crates and Barrel Mimics \u2014 and the in-fight props suit his brawl better\
    \ than his old aura did. Hunter's Aura's LOS gate and Apollo's new melee-proc\
    \ Riposte are the costs: his engage pays one window later and his brawl into Apollo\
    \ is riskier."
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
  notes: 'Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee
    hits (20s cd, longer T2 debuff), so Abrams'' melee brawl into a lane Apollo already
    wins 51% costs more.

    Halloween 2026 + Gameplay Update (10-30, direct): base gun damage +5% and Siphon
    Life T3 +18->+22 DPS are small fight-length gains, but the Shoulder Charge fix
    removes his free hold on enemies who never hit a wall; Hunter''s Aura is now LOS-gated,
    so Battle Vest/Bullet Lifesteal (which never turn off) compete for the same slot.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Barrel Mimics convert breakable-chaining
    into a sustain check his heavy-melee + Siphon core passes, making the uncontestable
    crate route safer than it is for squishy gun clearers.'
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
  why: "Fire-rate gun carry whose kiting is gone: move speed, sprint, regen and Card\
    \ Trick generation were all cut, and she is excluded from the +5% per-boon bullet\
    \ growth. Dispel Magic at 52s gives her one cleanse per fight, and Apollo \u2014\
    \ a 58% counter \u2014 got a cheaper, longer Riposte."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-27-2026 (indirect): Apollo, who beats Wraith 58%, got\
    \ Riposte cooldown 22->20s and a longer T2 debuff \u2014 a small push on an already-losing\
    \ lane.\nMinor Update - 11-26-2026 (direct): move speed 7.2m->6.8m, sprint 1.6m->1.2m,\
    \ health regen 2->1, Card Trick generation -20% and Full Auto T3 spirit 0.045->0.03\
    \ in one patch; she is also excluded from the +5% per-boon bullet growth and Dispel\
    \ Magic 45->52s cuts her 85%-buy sustain slot to one cleanse per fight.\nHalloween\
    \ 2026 + Gameplay Update (10-30, direct): Card Trick heal 60->45 and Project Mind\
    \ 46->50s with a slower 0.75->1s initial cast trim the only sustain and the repositioning\
    \ her survival plan runs on; her fire-rate gun core (Monster Rounds/Quicksilver\
    \ Reload/Rapid Rounds/Swift Striker/Ricochet) is untouched."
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
  why: Turret zone controller who clears camps from cover and therefore barely pays
    the Haunt damage increase, while the +5% per-boon bullet growth lifts her gun-turret
    line and the amp rework makes Mystic Vulnerability/Escalating Exposure amplify
    turret and flat damage. Her hub-fight zoning is unchanged; mobile burst divers
    that jump the wall still delete her turrets.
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
  notes: "Minor Update - 11-26-2026 (direct): Medicinal Specter's bullet-blocking\
    \ regression is fixed \u2014 a pure fix, no power change. Indirectly the +5% per-boon\
    \ bullet growth lifts the gun-turret line and the amp rework makes Escalating\
    \ Exposure a better mid-game buy for the spirit-turret line; turrets still clear\
    \ grouped Haunts from cover without eating the +30% Haunt damage.\nHalloween 2026\
    \ + Gameplay Update (10-30, direct): Mini Turret damage vs troopers 50->65% and\
    \ health per boon 9->10 speed her lane farm and turret uptime, and Haunt bounty/growth\
    \ +10% rewards a kit that clears grouped camps from cover without eating the +10%\
    \ Haunt damage.\nShh... This Won't Hurt a Bit. (10-20, indirect): the map's four\
    \ off-lane corridors spread fights away from her turret/wall setup, flattening\
    \ the hub-fight gain; turrets still clear grouped Haunt camps and Barrel Mimics\
    \ from cover.\nPaint the Town (10-16, indirect): turrets clear the new grouped\
    \ Haunt camps and zone the telegraphed Plaza/Bell Tower hubs, while the objective-parry\
    \ change punishes dives into her wall."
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
Paradox:
  name: Paradox
  role: pick/sniper initiator
  archetypes:
  - burst caster
  - initiator
  - poke/siege
  tier: D
  trend: falling
  why: "Pick/sniper initiator whose carbine burst was trimmed on top of item nerfs,\
    \ leaving the ability-burst line as the only path worth committing to. Baba \u2014\
    \ her worst lane at 38% \u2014 got a real poke and heavy-melee buff, so the D-tier\
    \ hole gets deeper."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-27-2026 (indirect): Baba \u2014 Paradox's worst lane at\
    \ 38% \u2014 got Threadsap 12->18 damage, cooldown 28->26s and Granny Long Legs\
    \ spirit scaling 0.6->0.9.\nMinor Update - 11-26-2026 (direct): Kinetic Carbine\
    \ max damage 125->110% and T3 +55->+40% cut the burst her picks convert, on top\
    \ of Express Shot growth and Sharpshooter falloff +20->+18% on the crit line;\
    \ the amp rework raises the ability-burst line's flat damage, so Slowing Hex/Compress\
    \ Cooldown/Tankbuster is now the primary path.\nHalloween 2026 + Gameplay Update\
    \ (10-30, direct): Paradoxical Swap 110->95s adds a pick per fight cycle; Express\
    \ Shot -5% secondary-fire damage and HVR velocity 60->45% cut the carbine crit\
    \ burst \u2014 ability burst (Slowing Hex/Compress Cooldown/Tankbuster) now outranks\
    \ the HVR/Express Shot crit line."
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
    popularity: secondary
    notes: "Stack weapon range and headshot damage and farm picks off Kinetic Carbine\
      \ at max range. Demoted: Kinetic Carbine 125->110% max damage and T3 +55->+40%\
      \ plus Express Shot growth and Sharpshooter falloff +20->+18% cut the burst\
      \ a pick converts \u2014 do not buy both Sharpshooter and Express Shot."
  - name: Ability burst
    damage: spirit
    core_items:
    - Slowing Hex
    - Mystic Burst
    - Tankbuster
    - Compress Cooldown
    popularity: primary
    notes: "Pulse Grenade + carbine spirit burst, Compress Cooldown to cycle Time\
      \ Wall/Swap, Tankbuster for %HP damage into tanks; Slowing Hex sets up picks\
      \ and peels dives. Now the primary path \u2014 the amp rework raises its flat\
      \ Mystic Burst/Tankbuster damage while the crit line lost carbine burst."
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
    - Billy
    - Bebop
    - Paige
    loses_to:
    - Seven
    - Kelvin
    - Baba
    - Lady Geist
    - Wraith
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    55%, Grey Talon 52%, Billy 52%, Bebop 52%, Paige 51%. Worst: Seven 39%, Kelvin
    39%, Baba 39%, Lady Geist 42%, Wraith 43%.'
  confidence: 0.72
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
  notes: "Minor Update - 11-04-2026 (indirect): Mo & Krill \u2014 his worst listed\
    \ loss \u2014 got Scorn heal 1.2x->1.3x, Burrow radius +0.5m and Combo HP per\
    \ kill 40->50, so the durable frontline that eats Singularity is better at exactly\
    \ that. No item driver; his Extra Charge/Arcane Surge/Refresher spine is untouched.\n\
    Shh... This Won't Hurt a Bit. (10-20, indirect): hub contests are pre-announced\
    \ (the Bell Tower rings map-wide), so his setup windows are planned rather than\
    \ opportunistic \u2014 good for coordination, bad for surprise, raising the value\
    \ of Unstoppable/Refresher on the channel.\nPaint the Town (10-16, indirect):\
    \ telegraphed Plaza/Bell Tower hub fights hand Singularity clean windows and Quantum\
    \ Entanglement's AoE dispel beats rising Lash/Drifter/Calico commits; durable-frontline\
    \ counters (M&K, Abrams) are the offset."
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
Kelvin:
  name: Kelvin
  role: support/healer
  archetypes:
  - support/healer
  - late scaler
  tier: S
  trend: stable
  why: Support/healer whose dome is still the best objective-fight tool at Bell Tower/Sunken
    Plaza, and whose Healing Nova spirit scaling 1.1->1.25 is a real throughput gain
    on the spirit-support shell. Arctic Beam lost scaling, T2 and a second of cooldown,
    so his damage/slow tool is a utility slow now; mobile dive and silence still end
    him.
  core_items:
  - Extra Regen
  - Extra Charge
  - Extra Spirit
  - Healing Booster
  - Healbane
  - Improved Spirit
  - Rapid Recharge
  - Mystic Expansion
  build_variants:
  - Spirit heal/support
  - Spirit scaling/expansion
  enabled_by:
  - Frozen Shelter spirit scaling
  - harder-hitting Haunt camps (dome/sustain value)
  - Extra Charge / Improved Spirit spirit stacking
  - tempo patch early heal relevance
  - healing-item nerfs (Radiant Regeneration 2->1.7, Restorative Locket trims) hurt
    rival sustain more than his Extra Regen/Healing Booster core
  - strong frontline allies he can heal (Abrams, Dynamo, Mo & Krill, Billy)
  countered_by:
  - anti-heal stacking (Healbane, Toxic Decay)
  - Lash
  - Drifter
  - silence and burst that kill through the dome
  - late-scaling compression (tempo meta)
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-26-2026 (direct): Arctic Beam spirit 0.38->0.32, T2 +0.6->+0.5,
    cooldown 28->29s and max debuff 2->2.5s plus Ice Path T3 35->30% spirit trim his
    damage/slow tool; Healing Nova spirit scaling 1.1->1.25 is the offset, and the
    harder Haunt camps raise dome/sustain value.

    Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72% with 20%
    faster decay means multi-source anti-heal can''t fully shut off Frozen Shelter/Healing
    Booster; Drifter''s anti-heal bruiser variant is also hit.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): harder camps and Barrel Mimic
    fights raise dome/sustain value while cheap Healing Snacks cap the between-fight
    healing he used to sell; his dome is worth most at the announced hub contests,
    not in lane.

    10-14: Radiant Regeneration spirit scaling 0.04->0.035 trims rival sustain (Baba,
    Lady Geist, Shiv, Celeste) while his Extra Regen/Healing Booster core is untouched
    - small relative gain.'
  builds:
  - name: Spirit heal/support
    damage: spirit
    core_items:
    - Extra Regen
    - Extra Charge
    - Extra Spirit
    - Healing Booster
    - Healbane
    - Improved Spirit
    popularity: primary
    notes: Stack spirit power to scale Frozen Shelter regen and heal throughput; buys
      Healbane for self/team anti-heal. The default path on most Kelvin games (each
      item 73-81% buy rate).
  - name: Spirit scaling/expansion
    damage: spirit
    core_items:
    - Rapid Recharge
    - Mystic Expansion
    - Mystic Vulnerability
    - Escalating Exposure
    - Greater Expansion
    - Boundless Spirit
    popularity: secondary
    notes: Late luxury line bought past 16 min; Greater Expansion (55.9%) and Boundless
      Spirit (57.5%) have the best WRs but only ~50% buy rates, so treat as win-more
      rather than core.
  matchups:
    beats:
    - Pocket
    - Paradox
    - Billy
    - Drifter
    - Wraith
    loses_to:
    - Holliday
    - Lady Geist
    - Haze
    - Paige
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    62%, Paradox 61%, Billy 60%, Drifter 57%, Wraith 57%. Worst: Holliday 48%, Lady
    Geist 49%, Haze 49%, Paige 50%.'
  confidence: 0.55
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
