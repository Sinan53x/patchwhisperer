# Task: update the knowledge base after this patch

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

## Hero analysis (movers only)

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
 },
 {
  "hero": "Haze",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Excluded from the +4% base gun damage a second patch running while every non-excluded hero gained it.",
   "+25 base HP is a small buffer on a low-HP carry.",
   "Objective nearby bounty share 25->40% devalues the farm-while-team-takes-objective pattern."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Every other gun hero's baseline rose again; Haze's didn't.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Holliday",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Excluded from the +4% base gun damage while lane opponents gained it.",
   "Broadened respawn tax (0-20% instead of 15-30%) makes her kill-gold deaths costlier.",
   "+25 base HP is a small buffer."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Excluded from the gun buff and taxed harder for being ahead \u2014 her pick style pays more for dying.",
  "verdict": "watch",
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
   "Bebop is not on the 11-hero exclusion list, so the +4% base gun damage is a free lane-trade and gun-build gain while Holliday, Vyper and Wraith sit it out.",
   "Kelvin \u2014 one of his five worst measured lanes at 47% \u2014 lost 0.2m move speed and had Arctic Beam's slow reworked to start at 25% of full value, so the dive-and-hook lane got softer.",
   "Base gun +4% does nothing for the hook combo's spirit procs (Spirit Strike/Spirit Snatch already downgraded to Light Melee value on 11-26)."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Free 4% base gun and a weaker Kelvin lane; the hook and spread-corridor farming problem are untouched.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Grey Talon",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "He is not on the gun-damage exclusion list, so he takes the +4% base gun damage his max-range poke is built on.",
   "Troopers deal 0% -> 25% more to objectives from 10m to 30m, and poke/siege is read up: he can pressure Guardians while the wave does the damage without standing in range.",
   "Base health +25 is worth the most on low-HP flyers and buys him one extra hit in the first waves.",
   "Both of his worst measured lanes are stable or relatively better: Abrams (37%) is excluded from the +4% gun damage, Kelvin (43%) lost move speed and had Arctic Beam's slow ramp reworked."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "+4% base gun and free structure pressure from waves; the Abrams and Yamato lanes are still unwinnable.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Ivy",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "The +4% base gun damage lands directly on her primary Gun Ivy core (Monster Rounds/Extended Magazine/Titanic/Tesla) and she is not on the exclusion list.",
   "+25 base health partially refunds the health-per-boon cut she took on 11-26, small but it is the exact stat that hurt her.",
   "Counterweight: Seven \u2014 a measured 46% loss for her \u2014 is the patch's biggest jungle winner (Medium Haunt 71 -> 85, faster respawns, 1.5%/min growth) and also takes the +4% base gun."
  ],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Gun Ivy quietly gains 4% base gun and 25 HP; her Seven lane got worse from the Haunt payout.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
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
  "indirect_reasons": [
   "He is on the 11-hero exclusion list, so he misses the +4% base gun damage that casters, tanks and supports in his lanes just picked up \u2014 a second straight relative loss for a gun carry.",
   "+25 base health does almost nothing for a hero who already stacks +8% health per boon."
  ],
  "build_changes": [
   "Take Last Stand T2 before any other talent: the +20% hero lifesteal restores the 90% he no longer has by default.",
   "Value stamina items higher (Extra Stamina, Kinetic Dash) now that base stamina cooldown is 5.25s \u2014 his kiting window is one dash shorter.",
   "Treat Last Stand as a 11m threat radius: he must commit further in before popping it, so Warp Stone/Fleetfoot repositions matter more than ult range."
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
  "hero": "Yamato",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71 -> 85 with 1.5%/min growth and 10-15s faster respawns is a direct income buff to the camp-clear identity her kit is built on.",
   "The +4% base gun damage feeds her primary on-hit line (Mystic Shot/Restorative Shot/Spirit Strike weave) rather than a pure gun build, so it is a real but small gain.",
   "Mobile assassin archetype is read down: the broadened respawn tax from 0% net worth lead makes her early kill gold cost more on death."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Richer Haunt cycle pays her camp clear, but 23m Flying Slash reach still caps her at D.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Viscous",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.35,
  "direct_reasons": [],
  "indirect_reasons": [
   "He is not on the exclusion list, so the +4% base gun damage slightly thickens the weapon half of his spirit-hybrid shell (High-Velocity Rounds/Mystic Shot/Express Shot).",
   "+25 base health and the tank/frontline archetype read-up (sustain into the richer Haunt cycle) are marginal for a hero who does not route camps.",
   "None of his listed counters (Lash, Mo & Krill, Drifter, Silver) changed, so his worst interactions are frozen."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "A 4% base gun bump on the weakest half of his hybrid shell; Cube play is unchanged.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Pocket",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Kelvin \u2014 his worst measured lane at 38% \u2014 lost 0.2m move speed and had Arctic Beam's slow/fire-rate ramp reworked to start at 25% of full value, so the lane that ended him has less stick.",
   "The +4% base gun damage and +25 base health are both worth more on a low-HP spirit carry than on the tanks in the patch, though Affliction is the damage.",
   "Spirit carry is read up on the richer Haunt cycle, but his clear is Monster Rounds/Cultist Sacrifice splash, not a one-cycle camp engine \u2014 he gets a fraction of Seven's gain."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "His worst lane (Kelvin, 38%) got trimmed; the Affliction ramp still arrives too late for this tempo.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mirage",
  "in_notes": false,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Troopers now deal +0% at 10m ramping to +25% to objectives at 30m, so his pushed sidelane waves crack Guardians and Walkers without him \u2014 the split-push archetype is read up moderate.",
   "Objective nearby bounty share 25% -> 40% pays the hero who actually solos a Walker; that is his entire map plan, and the old 'team takes it, carry farms' split no longer dilutes him.",
   "He is not on the exclusion list, so +4% base gun damage helps the attack-speed variant (Monster Rounds/Kinetic Dash/Titanic/Ricochet).",
   "Warden \u2014 named among the ranged gun carries that beat him \u2014 ate a moderate Last Stand nerf (lifesteal 90->70%, range 12->11m)."
  ],
  "build_changes": [
   "Push waves one wave earlier than usual: after 10m a lane you leave keeps dealing structure damage, so rotate off the crash instead of holding it.",
   "Solo the Walker rather than joining a five-man: the 40% nearby share now pays the finisher, not the group."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Split-push finally converts: his waves chip structures and he keeps 40% of the Walker bounty.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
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
 },
 {
  "hero": "Silver",
  "in_notes": false,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not on the base gun damage exclusion list, so she takes the full +4% base gun damage on a gun-primary build.",
   "Four of her five losing lanes (Lady Geist, Holliday, Haze, Abrams) are on that exclusion list and gain nothing, so the trade gap narrows.",
   "Crate respawn 180->165s raises Tough Crate uptime on the heavy-melee route her Melee Lifesteal/Stalker core already runs.",
   "Objective nearby bounty share 25->40% pays the frontline who actually stands on the Walker instead of the carry farming jungle.",
   "Troopers now deal +0->+25% to objectives after 10m, so her lane push converts to structure damage without committing."
  ],
  "build_changes": [
   "No swap needed: the +4% base gun rewards the existing Restorative Shot/Point Blank gun-tank core over the Cold Front utility splash.",
   "Keep Hunter's Aura as an LOS-fight item only; the buff does not restore its through-wall shred."
  ],
  "tier_before": "D",
  "tier_after": "C",
  "one_liner": "Takes the +4% base gun four of her losing lanes miss, plus denser crates \u2014 the gun tank finally gains ground.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Celeste",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71->85 with 1.5%/min growth and faster respawns refunds the AoE camp clear the 11-26 Haunt buff taxed.",
   "Not on the exclusion list, so she takes +4% base gun damage, though her damage is spirit and the gain is small.",
   "Silver \u2014 her grounding counter \u2014 gains the +4% base gun and denser crates, so the anti-air tax on her gets no relief.",
   "Base health +25 is a level-1 buffer on a low-HP flyer and fades once boons stack."
  ],
  "build_changes": [
   "Torment Pulse/Greater Expansion AoE clear is worth more now \u2014 take the jungle route earlier than the 11-26 read suggested.",
   "Spirit Lifesteal + Torment Pulse stays the sustain layer; nothing here revives Radiant Regeneration."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Richer Haunts refund her AoE farm and she takes the +4% gun, but Silver's buff keeps the anti-air tax on.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Rat King",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "On the base gun damage exclusion list, so he misses the +4% every non-excluded laner gains \u2014 a relative loss for a gun-primary bruiser.",
   "Crate respawn 180->165s partially repays the 11-26 crate payout cut on his heavy-melee route.",
   "Objective nearby bounty share 25->40% pays him for the hub fights his banner ult forces.",
   "Kelvin's Arctic Beam slow now starts at 25% and ramps over 2.5s instead of starting high, softening a listed sustain counter.",
   "The respawn tax now starts at 0% net worth lead, so his frontline deaths cost more once his team is ahead."
  ],
  "build_changes": [
   "Crate sweeps are a live mid-game line again at 165s respawns, but keep lane and Haunt income first until the ~25-minute crossover.",
   "No item swap; the gun-bruiser core is untouched, he just trades from a baseline everyone else moved past."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Excluded from the +4% base gun while his lane opponents gain it; faster crates only partly repay the S-tier bruiser.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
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
  "indirect_reasons": [
   "Crate respawn 180->165s raises uptime on the Tough Crates her heavy melee opens.",
   "Medium Haunt bounty 71->85 with faster respawns feeds the Granny Long Legs + regen camp clear she already runs.",
   "Not on the exclusion list, so she takes +4% base gun damage, minor on a spirit build.",
   "Kelvin's move speed 6.7->6.5m and ramping Arctic Beam slow trim one of the sustain supports that neutralizes her grind."
  ],
  "build_changes": [
   "Light melee is now a real damage button, not just a crate opener \u2014 weave it between Threadsap casts instead of holding for heavy.",
   "Feed The Birds is safer to cast inside a brawl; stop treating it as a standoff-only tool."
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
 },
 {
  "hero": "Solomon",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not on the exclusion list, so he takes +4% base gun damage, which mostly props up his HVR/Opening Rounds lane crutch.",
   "Crate respawn 180->165s raises uptime on the 58-soul Tough Crates his 116 heavy melee opens.",
   "Objective nearby bounty share 25->40% pays the zone controller who is actually standing at the structure.",
   "Base health +25 is a small buffer on a low-HP support and does nothing after lane phase."
  ],
  "build_changes": [
   "None \u2014 the Superior Cooldown/Greater Expansion/Compress Cooldown core is untouched; the gun lane stays a crutch, not a carry path."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Takes the +4% base gun, +25 HP and faster crates \u2014 small help for a C-tier zone support with no real change.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Deadman Danny",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71->85 with 1.5%/min growth and faster respawns feeds his spirit AoE camp clear, his listed fastest income route.",
   "Not on the exclusion list: +4% base gun damage helps the hybrid charged-shot line and lane poke.",
   "The respawn tax now starts at 0% net worth lead, so an assassin holding early kill gold pays longer death timers on a whiffed dive.",
   "Silver \u2014 his grounding counter \u2014 gains the +4% base gun and denser crates, so the anti-air answer got better, not worse."
  ],
  "build_changes": [
   "Lean on the Mystic Burst/Mystic Expansion AoE clear earlier; the Express Shot hybrid line stays the weaker path.",
   "Reactive Barrier and Grit stay glued in \u2014 the wider respawn tax makes a bad dive costlier."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Richer Haunt camps refund his AoE farm and he takes the +4% gun, but the wider respawn tax punishes his dives.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Violet",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Medium Haunt bounty 71->85 and faster respawns raise the value of her AoE spirit clear, her listed fastest income.",
   "Crate respawn 180->165s raises uptime on the Tough Crates her 116 heavy melee opens without a gun build.",
   "Objective nearby bounty share 25->40% pays her for the Bell Tower/Sunken Plaza zone fights she wants to force.",
   "Baba's Granny Long Legs and Feed The Birds buffs add to the frontline HP stacks her DoT cannot chew through.",
   "The +4% base gun damage does essentially nothing for a spirit-only kit."
  ],
  "build_changes": [
   "None \u2014 Superior Cooldown/Boundless Spirit remain the only purchases above her baseline; Tankbuster stays the mid-game slot into the frontline meta."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Haunt income and faster crates feed her AoE clear; the +4% gun does nothing for a spirit-only kit.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Nurse Harrow",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Not on the exclusion list: +4% base gun damage lands on her mag-dump gun primary, the build that actually carries her.",
   "Vindicta and Holliday, two of her four losing lanes, are on the exclusion list and gain nothing from the 4%.",
   "Ivy, another listed loss, is not excluded and takes the +4% base gun.",
   "Objective nearby bounty share 25->40% pays the healer who stands with the team at structure kills.",
   "Base health +25 is a real buffer on a 0-regen 730-HP frame."
  ],
  "build_changes": [
   "No swap; the +4% base gun slightly raises the value of Titanic Magazine uptime over the spirit cooldown line.",
   "Keep playing close \u2014 the -30% bullet velocity from 11-26 is unchanged."
  ],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "The +4% base gun lands on her mag-dump primary while Vindicta and Holliday stay excluded \u2014 a quiet lane gain.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Item analysis

{
 "items": [],
 "notable_item_stories": []
}

## Current meta.md

# Meta state
Last patch: Minor Update - 11-27-2026 (2026-11-28)

## Thesis
Games are won by whoever opens the fight: damage amps feed every damage type, base HP is 8% lower, and the anti-burst/anti-CC items sit on longer cooldowns. The jungle is a sustain grind, comeback gold is thin, and the six dedicated gun carries lost per-boon growth, so hybrid bruisers and burst casters convert leads. Two hero-only patches in a row leave that structure untouched; the only movement is that the S-tier resist-wall frontline (Baba) now also deals damage, and melee brawlers pay a new parry tax into Apollo.

## Economy and systems
- Comeback: non-hero comeback gold capped at 30%, tick souls to the two lowest-econ players, deficit-scaled secure up to 50% faster; comeback souls ~5% lower, first kill 125->175. Unstable Rift trailing max sits at a 20% deficit.
- Kill income: Soul Bag must be last-hit; Guardian +10%, Walker +5%, objective share 25%; Rejuvenator bounty splits evenly.
- Objective parries no longer reset parry cooldown — Guardian/Shrine dives are one-shot. Respawn 38s at 20m.
- Damage amps/penalties apply to weapon, melee and spirit damage including flat item and ability damage, stacking diminishingly.
- Health: base HP -8% into boons; per-boon bullet damage +5% except Haze, Holliday, Venator, Vindicta, Warden, Wraith.
- Anti-burst/anti-CC: Cheat Death 105s, Dispel Magic 52s.
- Movement: global slows -20%, air drag 0.5 — airborne exits slower, ground kiting stronger.
- Anti-heal: Healbane stacking trimmed (2 sources 54.7%, 4 sources 72%, decay 20% faster).
- Midboss 12500 +250/min HP, +30% damage, fire-rate reductions half as effective. Troopers hit heroes 10% harder; Healing Snacks 120s.

## Map
Lanes renamed; four districts plus off-lane corridors. All neutrals are one of nine Haunt types that group and chase — +30% ability damage, +5% bullet and +10% spirit resist, -5% bounty, so one-cycle clears cost real HP. Tough Crates (Heavy Melee only) drop 36+4.0/min, ~12% below the old rate until ~25 min. Orb drop 42m with 7% smaller ground pickup range. Barrel Mimics, Sinner's Sacrifice variants, Buff Containers rolling permanent Move Speed, Bullet/Spirit Resist (tiers 0.5/1/1.5%) and ability range. Steam Vents keep invisibility and +150% stamina regen. Hubs: Sunken Plaza (~5-8 min, stamina strip) and Bell Tower (8+, ~280 souls, one rope, three vaults, map-wide bell). Green lane holds a roof/tree above the bridge; Arch Mother's side owns Sunken Plaza plus the theater.

## Archetype standing
- Burst casters/assassins: up — amps hit flat ability and item damage while base HP fell and Cheat Death/Dispel Magic got worse (Celeste, Sinclair, Mina, Lady Geist).
- In-fight lifesteal bruisers: up — sustain shells pass the harder Haunt check (Warden, Drifter, Infernus).
- Heavy-melee frontline/tanks: up but taxed — Melee Resist counts boon bullet resist and heavy melee resolves while immobilized, yet Apollo's Riposte now procs on melee hits, so brawling into him costs. Baba is the outlier: Threadsap 12+0.26->18+0.3 on a 26s cooldown and Granny Long Legs spirit scaling 0.6->0.9 make her a damage source, not just a wall (Abrams, Mo & Krill, Billy, Baba).
- AoE one-cycle camp clearers: down — Haunts hit 30% harder with +10% spirit resist (Seven, McGinnis, Infernus).
- Dedicated healers: stable — Healing Nova 1.25 scaling and faster snacks offset the HP cut (Kelvin, Rem, Ivy).
- Max-range poke/gun carries: down — Sharpshooter falloff, Express Shot growth, orb range and the per-boon exclusion bite (Vindicta, Grey Talon, Paradox, Haze).
- Roamers/pick assassins: up — richer first blood, worse anti-burst on their targets (Holliday, Lash, Calico, Venator).
- Late scalers: down — comeback souls -5% and a faster tempo (Pocket, Mirage, Warden).
- Flyers: down — 8% base HP hurts low-HP flyers most (Deadman Danny, Vindicta, Grey Talon).

## Watchlist
- Apollo's win rate into Drifter, Abrams and Billy in week one — the clean test of whether the Riposte melee proc actually fires.
- Baba's win rate and pick rate off an already-top number: if she climbs, Threadsap 12->18 was too much.
- Whether melee bruisers start baiting Riposte before committing, or simply stop picking into Apollo.
- Whether Baba builders shift to cooldown/spirit (Compress Cooldown, Superior Cooldown, Rapid Recharge) now both abilities cycle faster.
- Dispel Magic purchase rate and win delta — if it holds ~85% on Wraith and Mina, the cooldown hit is cosmetic.
- Graves snapshot 57.5% WR still conflicts with the KB's 48.5% / 21% — recheck.

## Recent history
- Minor Update - 11-27-2026: hero-only — Baba's Threadsap ~50% stronger and Granny Long Legs scaling 0.6->0.9, Apollo's Riposte procs on melee hits on a 20s cooldown.
- Minor Update - 11-26-2026: damage amps apply to all damage types, base HP -8% into boons with six gun carries excluded from per-boon growth, Haunts 30% harder, Cheat Death and Dispel Magic cooldowns up.
- Minor Update - 11-04-2026: hero-kit cleanup only — Baba, Celeste and Deadman Danny trimmed, Rat King, Apollo and Mo & Krill fed, Healbane's stacking curve cut.
- Halloween 2026 + Gameplay Update (2026-10-30): comeback levers, Haunt bounty/growth and HP/damage +10%, Steam Vents add +150% stamina regen, ~30 item moves.
- Shh... This Won't Hurt a Bit (2026-10-20): off-lane corridors and hub fights priced in; Haunt behaviors, Barrel Mimics, Steam Vents, Healing Snacks, instant casts; Graves gun destroys Venator traps.

## Current item entries (changed items only; may be empty for items not yet in the KB)

(none)

## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: Minor Update - 11-29-2026 (2026-11-30)`
   - `## Thesis` — 2-4 sentences: how games are won right now (tempo vs scaling, fight shape, what archetypes carry).
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "Minor Update - 11-29-2026: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
