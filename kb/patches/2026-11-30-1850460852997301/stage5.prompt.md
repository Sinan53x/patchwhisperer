# Task: verdicts for the reader's hero pool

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

## Hero analysis entries for the pool heroes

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
  "hero": "Shiv",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.35,
  "direct_reasons": [],
  "indirect_reasons": [
   "No item changes this patch, so his Radiant Regeneration/Mystic Regeneration/Spirit Lifesteal shell is exactly as trimmed by 10-30 \u2014 no further loss and no refund.",
   "He gains the +4% base gun damage as a non-excluded hero, but his damage is Serrated Knives rage, not right-click.",
   "Tank/frontline archetype is up on sustain-vs-Haunts and crate uptime, which is a rounding error for a bruiser with no farm route."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Patch passes him by: no kit or item movement, still the same 45.6% D-tier knife bruiser.",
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
 }
]

## Item analysis entries that mention a pool hero

[]

## Knowledge base entries for the pool heroes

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
Haze:
  name: Haze
  role: gun carry
  archetypes:
  - gun carry
  tier: S
  trend: falling
  why: "Tempo gun carry whose Fixation damage is untouched but who is one of six heroes\
    \ excluded from the +5% per-boon bullet growth \u2014 a relative loss to every\
    \ other gun hero \u2014 while the 45->42m orb drop and 7% pickup cut trim her\
    \ farm-carry line. Capacitor 43->37 and the Cheat Death cooldown nerf weaken the\
    \ Ricochet late pivot and her anti-burst plan."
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
  notes: "Minor Update - 11-26-2026 (indirect): excluded from the +5% per-boon bullet\
    \ growth, orb drop 45->42m with 7% less pickup range, Capacitor shock 43->37 and\
    \ Cheat Death 90->105s \u2014 stay on the Fixation single-target core longer instead\
    \ of pivoting to Ricochet/Capacitor.\nHalloween 2026 + Gameplay Update (10-30,\
    \ direct): Smoke Bomb T3 no longer dispels undispellable debuffs (e.g. Specter\
    \ Crash), and Return Fire now returns Fixation damage plus shows its 10% bullet\
    \ resist on the tooltip, handing frontline tanks the anti-Haze slot they were\
    \ already buying; Bullet Resilience 30->35% adds a second cheap answer.\n09-16\
    \ (indirect): Plated Armor's on-hit fix now blanks Tesla Bullets spirit damage,\
    \ weakening her Ricochet/Tesla late pivot.\nRole reframed per reader: farm-carry\
    \ is meta-dependent, not her identity \u2014 historically a Smoke Bomb roamer/ganker\
    \ on isolated targets, and T4 weakness gates the late-scaler label."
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
Holliday:
  name: Holliday
  role: mobile assassin
  archetypes:
  - mobile assassin
  - initiator
  tier: C
  trend: stable
  why: 'Mobile lasso assassin whose pick burst is thinner: ammo 10->8 is a 20% magazine
    cut, per-boon bullet damage 1.144->1.05 and Crackshot spirit 1.116->0.9 lower
    her sustained and pick damage, and she is excluded from the +5% per-boon bullet
    growth. Richer first blood (125->175) still pays her pick-off style, so reload/charge
    items matter more than raw damage.'
  core_items:
  - Extra Charge
  - Extra Spirit
  - Rapid Recharge
  - Improved Spirit
  - Mystic Burst
  - Superior Duration
  - Superior Cooldown
  - Sprint Boots
  - Extra Stamina
  - Recharging Rush
  - Veil Walker
  - Stamina Mastery
  - Tankbuster
  build_variants:
  - Charge-spirit pick
  - Stamina hybrid skirmisher
  enabled_by:
  - tempo meta (comeback gutted; lane wins snowball)
  - 20m respawn 35->38s (picks worth more)
  - new districts/hiding spots/Steam Vent invisibility (roam routes)
  - Bell Tower hub fights (lasso picks)
  - Spirit Lasso buff + longer lasso
  - Crackshot T2 resist-shred
  - bounce-pad double-charge via Extra Charge/Rapid Recharge
  countered_by:
  - Veil Walker nerf (lost Sprint Boots + movespeed-on-break)
  - Bebop hook
  - Mo & Krill / Lash lockdown ultimates
  - Drifter melee bruiser pressure
  - Warden slowing gun pressure
  - slows now apply to air drag / slows-as-CC up
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-26-2026 (direct): ammo 10->8, bullet damage per boon 1.144->1.05\
    \ and Crackshot spirit scaling 1.116->0.9 thin her pick burst; she is also excluded\
    \ from the +5% per-boon bullet growth, so Extra Charge/Rapid Recharge reload uptime\
    \ outranks raw damage. Richer first blood (125->175) still rewards her pick playstyle.\n\
    Minor Update - 11-04-2026 (indirect): Mo & Krill \u2014 a matchup she currently\
    \ wins (~52%) \u2014 got Sand Blast T2 to -28% slow/-28% dash distance (from -24%/-26%),\
    \ Burrow radius +0.5m and Combo HP per kill 40->50, so the point-blank lockdown\
    \ she plays into often got stronger. She buys no Healbane, so the item change\
    \ does nothing for her.\nShh... This Won't Hurt a Bit. (10-20, indirect): behavior-varied\
    \ camps and Barrel Mimics leave farmers stationary at predictable spots \u2014\
    \ more lasso targets \u2014 and the Bell Tower payout is a scheduled map-wide\
    \ announcement she can pre-place bounce pads around.\nPaint the Town (10-16, indirect):\
    \ new districts and Steam-Vent invisibility expand her roam routes and Bell Tower\
    \ hub fights reward Spirit Lasso picks; point-blank lockdown still punishes her\
    \ commit."
  builds:
  - name: Charge-spirit pick
    damage: spirit
    core_items:
    - Extra Charge
    - Extra Spirit
    - Rapid Recharge
    - Improved Spirit
    - Mystic Burst
    - Superior Duration
    - Superior Cooldown
    popularity: primary
    notes: Buy the T1 charges (Extra Charge ~3.7m, Rapid Recharge) to double-dip bounce-pad/lasso
      casts, then spirit and duration to convert picks; the duration/cooldown finishers
      carry her highest win rates.
  - name: Stamina hybrid skirmisher
    damage: hybrid
    core_items:
    - Sprint Boots
    - Extra Stamina
    - Recharging Rush
    - Veil Walker
    - Stamina Mastery
    - Tankbuster
    popularity: secondary
    notes: "Stamina stack plus Recharging Rush to survive the skirmish and reposition;\
      \ Veil Walker is bought (57%) for the break despite losing its movespeed-on-break,\
      \ and this is the source of the 'gun hybrid' label \u2014 there is no real gun\
      \ build in the data."
  matchups:
    beats:
    - Silver
    - Shiv
    - Apollo
    - Mina
    - Paradox
    loses_to:
    - Lady Geist
    - Lash
    - Celeste
    - Haze
    - Graves
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Silver
    61%, Shiv 60%, Apollo 57%, Mina 57%, Paradox 56%. Worst: Lady Geist 44%, Lash
    49%, Celeste 49%, Haze 49%, Graves 49%.'
  confidence: 0.6
  released_on: null
  provisional: false
Shiv:
  name: Shiv
  role: anti-tank spirit bruiser
  archetypes:
  - tank/frontline
  - mobile assassin
  tier: D
  trend: falling
  why: The knife exchange still wins (Serrated Knives rage 3.5%->4% current HP, +T3
    spirit scaling) and weaker stacked anti-heal buys back some buffer, but Radiant
    Regeneration is still in-combat-only and Healbane's kill-heal was cut. Apollo's
    Riposte now procs on melee hits, a new anti-melee tax in a lane he wins 52%.
  core_items:
  - Mystic Regeneration
  - Extra Regen
  - Radiant Regeneration
  - Spirit Lifesteal
  - Healbane
  - Extra Charge
  - Mystic Vulnerability
  - Torment Pulse
  - Compress Cooldown
  - Escalating Exposure
  build_variants:
  - Spirit sustain bruiser
  - Cooldown spirit shred
  enabled_by:
  - current-HP Serrated Knives
  - alt-fire buff
  - tempo/snowball meta
  - Billy
  - Abrams
  - Mo & Krill
  countered_by:
  - Bebop (hook CC)
  - Yamato (burst)
  - Dynamo (CC)
  - Healbane / anti-heal
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Minor Update - 11-27-2026 (indirect): Apollo's Riposte now procs on melee\
    \ hits (20s cd, longer T2 debuff), a direct anti-melee tool in a lane Shiv currently\
    \ wins 52%.\nMinor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ with 20% faster decay means the Radiant Regeneration + Spirit Lifesteal shell\
    \ is less punishable by a team's second/third anti-heal source; his own single\
    \ Healbane is unchanged.\nHalloween 2026: Serrated Knives rage 3.5%->4% + T3 spirit\
    \ scaling up, Killing Blow recast 16->12s, alt-fire per boon -5%; Radiant Regeneration\
    \ went in-combat-only at 65->40 and Healbane kill-heal 275->170, so his pre-fight\
    \ buffer is gone \u2014 Torment Pulse +4% melee resist is the offset."
  builds:
  - name: Spirit sustain bruiser
    damage: spirit
    core_items:
    - Mystic Regeneration
    - Extra Regen
    - Radiant Regeneration
    - Spirit Lifesteal
    - Healbane
    - Extra Charge
    popularity: primary
    notes: "Radiant Regeneration is now an in-combat heal only (65->40, boon 1.7->1.4,\
      \ spirit 0.35->0.25), so it no longer pays for rotation/farm \u2014 stack in-fight\
      \ Spirit Lifesteal and cheap Juggernaut regen (8->15) beside it rather than\
      \ leaning on Radiant as an out-of-combat engine."
  - name: Cooldown spirit shred
    damage: spirit
    core_items:
    - Mystic Vulnerability
    - Torment Pulse
    - Compress Cooldown
    - Escalating Exposure
    - Superior Cooldown
    popularity: secondary
    notes: Late-game damage extension off the same regen core; Escalating Exposure
      (40% share) carries his best win rate at 59%, and Torment Pulse's +4% melee
      resist is the one piece of the front-line package that improved this patch.
  matchups:
    beats:
    - Pocket
    - Grey Talon
    - Drifter
    - Paradox
    - Venator
    loses_to:
    - Holliday
    - Lady Geist
    - Vindicta
    - McGinnis
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    54%, Grey Talon 53%, Drifter 53%, Paradox 53%, Venator 52%. Worst: Holliday 40%,
    Lady Geist 42%, Vindicta 42%, McGinnis 42%, Abrams 42%.'
  confidence: 0.6
  released_on: null
  provisional: false
Warden:
  name: Warden
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: A
  trend: rising
  why: "Gun carry whose kit got real \u2014 flask travel, Willpower speed, Last Stand\
    \ at 90% hero lifesteal \u2014 and +8% health per boon makes him the one frontline\
    \ that gained body in a patch that cut base HP 8%. He is on the excluded list\
    \ for the +5% per-boon bullet growth, so his gun scaling falls a level behind\
    \ every other carry."
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extended Magazine
  - Swift Striker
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-26-2026 (direct): Health per boon +8% offsets the global\
    \ base-HP shift, Willpower T1 adds +50 barrier, Last Stand hero lifesteal 75%->90%\
    \ and non-hero 10%->15%; excluded from the +5% per-boon bullet growth, a relative\
    \ loss on a gun carry.\nHalloween 2026: flask 40% faster travel (weapon damage\
    \ -30% from -25%), Willpower +15->+20% speed, Last Stand T2 +40.5->50 DPS with\
    \ -40s cooldown; Shadow Weave reworked into a 6s pre-stealth ambush item and HVR\
    \ velocity 60->45% \u2014 kit up, items down, tier holds C.\nShh... This Won't\
    \ Hurt a Bit. (10-20, indirect): Steam Vents give every hero the invis-engage\
    \ he pays Shadow Weave for, flattening his one unique tool while tempo still ends\
    \ games before his late gun spike."
  builds:
  - name: Gun carry
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Extended Magazine
    - Swift Striker
    - Titanic Magazine
    - Quicksilver Reload
    - Fleetfoot
    popularity: primary
    notes: Stack weapon tiers to farm fast and stat-check into the mid-game spike;
      HVR keeps the slot as a cheap stat-stick but at 45% velocity it no longer guarantees
      max-range hits, so value it for stats, not poke.
  - name: Cage bruiser
    damage: hybrid
    core_items:
    - Shadow Weave
    - Spirit Lifesteal
    - Enduring Speed
    - Sprint Boots
    popularity: secondary
    notes: "Shadow Weave is now a setup item: +50% ambush weapon damage only reaches\
      \ full power after 6s of stealth and the fire rate is gone, so pre-commit the\
      \ stealth before walking to the cage instead of reacting with it \u2014 and\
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
  why: Camp-clear and objective-path champion whose engage reach is still capped by
    Flying Slash 26->23m and Shadow Transformation at T2/160s; the Shadow Transformation
    fixes stop her wasting stamina and breaking abilities, but Mystic Reverb now counts
    Spellbreaker's reduction, trimming her post-20m finisher.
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
  notes: 'Minor Update - 11-26-2026 (direct): Shadow Transformation no longer wastes
    stamina or an air dash and no longer breaks her other abilities as it ends; Mystic
    Reverb now counts Spellbreaker''s reduction, cutting the post-20m Tankbuster/Reverb
    capstone against Spellbreaker buyers.

    11-04: no direct change; Celeste''s silence/range/ult nerfs soften her worst lane,
    but Mo & Krill''s Scorn/Burrow buffs keep the sustain tank that outlasts her burst.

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
Mirage:
  name: Mirage
  role: split-push hybrid carry
  archetypes:
  - gun carry
  - split pusher
  - late scaler
  tier: D
  trend: falling
  why: 'Split-push hybrid still buried by the corridor economy: souls off lanes convert
    his sidelane pressure into less income, 8% lower base HP thins his lane, and Dispel
    Magic at 52s leaves his 80-96% core with one cleanse per fight. Dust Devil now
    cycles without waiting on the T3 recast and Traveler''s alt-cast targets his heal
    area, so his farm and bail-out uptime is genuinely better even if the tier does
    not move.'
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
  notes: '11-26: Dust Devil cooldown now starts immediately and resumes after Kinetic
    Carbine, Traveler alt-cast targets his healing area (uptime QoL); Dispel Magic
    45->52s costs his near-universal core a cleanse, and base HP -8% hurts a thin
    body.

    11-04: no direct change; Mo & Krill''s Scorn/Burrow/Combo buffs strengthen the
    silence-lock tank he already loses to; keep one Healbane, not two.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): souls moved off the lanes into
    corridors and shared objectives, so split-push converts to less income; Steam
    Vents give roamers a free approach on his map-play.'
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


## The reader's pool

Venator, Haze, Wraith, Warden, Shiv, Yamato, Mina, Paradox, Mirage, Infernus, Holliday, Drifter, Billy

## What to do

For each hero in the pool give a verdict a player can act on tonight:

- `keep`: still a good pick; direct + indirect effects are neutral or positive, or negative but minor relative to the hero's standing.
- `watch`: real change in either direction whose size is uncertain; play but adapt (usually a build or timing change).
- `bench`: the hero lost what made them good (core build gutted, archetype hard-countered by systems change, major kit nerf on a hero that was not over-performing).

Explain the direct effects and the indirect effects separately so the reader can see the indirect ones (they are what they would miss). Give concrete build adjustments (item to drop, item to add, talent order) only if the analysis supports them; otherwise leave the list empty. Keep every field short; the whole card must read in 20 seconds.

## Output schema

{
  "verdicts": [
    {
      "hero": "name",
      "verdict": "keep|watch|bench",
      "one_liner": "<= 20 words",
      "direct": "1-2 sentences on the hero's own changes; 'No direct changes.' if none",
      "indirect": "1-2 sentences on item/system effects; 'No meaningful indirect effects.' if none",
      "build_adjustments": ["short imperative sentences"],
      "confidence": 0.0
    }
  ]
}
