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
 }
]

## Current hero entries (this batch only)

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
    \ the roamer slot. Grapple Arm now counts as Light Melee for Spirit Strike, Spirit\
    \ Snatch, Melee Lifesteal and Lifestrike, so the hook combo's item procs pay less\
    \ than they did."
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
  notes: 'Minor Update - 11-26-2026 (direct): Grapple Arm counts as Light Melee for
    Spirit Strike/Spirit Snatch/Melee Lifesteal/Lifestrike instead of full Heavy Melee
    value, thinning the hook combo''s item damage; orb drop 45m->42m and 7% smaller
    pickup range push laners into hook range, a partial offset.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give every hooked
    target a free disengage he cannot chase, and a spread corridor farm offers a single-target
    hook nothing to punish.

    Paint the Town (10-16, indirect): a single-target hook cannot punish Haunt/crate
    routing, contested Soul Bags only partly extend his fights, and the roamer slot
    has tilted to Paradox.'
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
Grey Talon:
  name: Grey Talon
  role: poke/siege carry
  archetypes:
  - poke/siege
  - gun carry
  tier: C
  trend: falling
  why: 'Sub-50% poke carry with no camp or crate route: Sharpshooter falloff 20->18%
    plus the 42m orb drop and 7% smaller pickup range squeeze the max-range last-hit
    game he converts into leads, and Steam Vents still give divers free invisibility
    onto an immobile flyer. He does keep the +5% per-boon bullet growth the six dedicated
    gun carries lost.'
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
  notes: "Minor Update - 11-26-2026 (indirect): Sharpshooter falloff 20->18% trims\
    \ his gun-poke capstone in the same patch orb drop fell 45m->42m with 7% less\
    \ pickup range; he is not on the excluded list, so he still gets the +5% per-boon\
    \ bullet growth.\nShh... This Won't Hurt a Bit. (10-20, indirect): Steam Vents\
    \ give roamers a free approach on an immobile flyer, and Healing Snacks blunt\
    \ the poke he turns into lane leads; no camp or crate route suits him.\nPaint\
    \ the Town (10-16, indirect): flyer tax unchanged (air-drag slows, Silver's Weighted\
    \ Bola) and rising Lash (36% for Grey Talon) is his worst lane \u2014 stays C."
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
    - Pocket
    - Drifter
    loses_to:
    - Abrams
    - Yamato
    - Lady Geist
    - Kelvin
    - Calico
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    56%, Pocket 55%, Drifter 50%. Worst: Abrams 37%, Yamato 38%, Lady Geist 43%, Kelvin
    43%, Calico 44%.'
  confidence: 0.55
  released_on: null
  provisional: false
Ivy:
  name: Ivy
  role: support/healer
  archetypes:
  - support/healer
  tier: A
  trend: falling
  why: Still the best peel in the game (Stone Form i-frame/stun) and a 53.7% WR support,
    but health per boon -6% and Air Drop's 300 barrier pushed from T1 to T2 delay
    the engage protection her dive partners rely on. The gun core is still the build
    to fund; Witchmail finally pays through Air Drop.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-26-2026 (direct): Health per boon -6% on top of the global\
    \ base-HP shift; Stone Form's -25s cooldown moves T2->T3 while the +0.75s stun\
    \ moves to T2 and T3 spirit scaling drops 1.5->1.2; Air Drop's 300 barrier moves\
    \ T1->T2. Witchmail's CDR no longer wasted while Air Drop damage-locks her; Capacitor\
    \ shock 43->37 hits her late gun slot.\nMinor Update - 11-04-2026 (indirect):\
    \ Healbane stack ceiling 82.2%->72% and 2-stack 57.8%->54.7% partially reverse\
    \ the 10-30 tether-heal crush; one Healbane on the team is now the right amount.\
    \ Mo & Krill's Scorn/Burrow buffs make his displacement harder to heal through.\n\
    Halloween 2026 (indirect, item-driven): Healbane now stacks across sources \u2014\
    \ the worst system change for tether healing \u2014 Healing Booster lost its Extra\
    \ Regen upgrade and +3 flat regen, and Healing Nova moved to spirit scaling off\
    \ her gun-first build. Skip the heal package."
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
    - Drifter
    - Venator
    - Infernus
    - Grey Talon
    - Wraith
    loses_to:
    - Holliday
    - Seven
    - Graves
    - Abrams
    - Vyper
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    58%, Venator 57%, Infernus 57%, Grey Talon 56%, Wraith 56%. Worst: Holliday 44%,
    Seven 46%, Graves 47%, Abrams 47%, Vyper 47%.'
  confidence: 0.62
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
Viscous:
  name: Viscous
  role: tank/enabler
  archetypes:
  - tank/frontline
  - support/healer
  tier: D
  trend: falling
  why: Tank/enabler with a real lane poke (Splatter T1, alt-fire growth) and Cube
    rescue value in scheduled hub fights, but he lost an alt-fire shot and Express
    Shot's growth was cut again, so the hybrid shell's weapon half is thinner. Mo
    & Krill's sustain frontline still outlasts him.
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
  notes: 'Minor Update - 11-26-2026 (direct): 10% headshot resist, Puddle Punch hits
    under low ceilings and in Steam Vents, Goo Ball/Splatter no longer bounce off
    curbs and small ledges; alt-fire ammo 5->4 and Express Shot secondary-fire growth
    -10% trim the weapon half of his hybrid shell.

    11-04: no direct change; Mo & Krill''s Scorn 1.2x->1.3x, Burrow radius +0.5m and
    Combo HP 40->50 harden the frontline he already loses to.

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
  why: "Spirit carry whose slow Affliction ramp is funded by comeback souls, but three\
    \ of his four bail-out tools got worse at once \u2014 Dispel Magic 45->52s, Majestic\
    \ Leap no longer reactivates under Curse, Spirit Burn 8->7s \u2014 and the comeback\
    \ levers were trimmed. He still folds to anything that out-ranges or sticks to\
    \ a low-HP caster."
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
  notes: "Minor Update - 11-26-2026 (indirect): Dispel Magic 45->52s removes the second\
    \ cleanse from the cloak-skirmish shell, Majestic Leap can no longer be reactivated\
    \ while Cursed, Spirit Burn 8->7s trims the Affliction late slot, and comeback\
    \ souls -5% with a richer first kill erodes the slow-economy ramp.\n11-04: no\
    \ direct change; Celeste's silence T3 +1.25->+0.75s, Radiant Daggers 30->25m and\
    \ Shining Wonder 160->170s soften his worst lane.\nHalloween 2026 (indirect):\
    \ the comeback levers (non-hero comeback cap 26->30%, tick souls to the two poorest,\
    \ deficit-scaled secure speed) reverse the premise of his B-falling read \u2014\
    \ the farm bail-out now arrives before his Affliction spike. No core item moved."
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
