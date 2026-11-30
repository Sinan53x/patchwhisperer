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

## Current hero entries (this batch only)

Silver:
  name: Silver
  role: gun tank carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: D
  trend: rising
  why: "Front-line gun tank whose fix-only patch removed real whiffs \u2014 Lycan\
    \ Claws and Go For The Throat connect on invisible targets, Tail Whack hits Steam\
    \ Vents \u2014 and who keeps the +5% per-boon bullet growth the pure carries lost.\
    \ She still loses the attrition lane to Lady Geist and Haze, and Apollo's melee-proc\
    \ Riposte taxes her heavy-melee trades."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-27-2026 (indirect): Apollo's Riposte now procs on melee\
    \ hits (20s cd, longer T2 debuff), making Silver's heavy-melee trades into him\
    \ riskier.\n11-26 Minor: fix-driven up. Lycan Claws and Go For The Throat now\
    \ hit invisible enemies, Tail Whack hits targets in Steam Vents, Boot Kick resumes\
    \ after Kinetic Carbine. She is not on the excluded gun-carry list, so she gets\
    \ the +5% bullet damage growth per boon, and three listed losing lanes (Lady Geist,\
    \ Holliday, Mina) took direct nerfs \u2014 held D, trend stable -> rising.\n10-30\
    \ Halloween + Gameplay Update: S -> A. Hunter's Aura now requires line of sight\
    \ (no through-wall shred) and Spirit Shielding 18->15% trim her core slots; anti-heal\
    \ stacking attacks her Melee Lifesteal/Restorative Shot. Offsets: Go For The Throat\
    \ now counts Point Blank/Opening Rounds, Point Blank slow 2->2.5s, Bola grounding\
    \ fixes, and Rat King's nerf eases her worst matchup."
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
Celeste:
  name: Celeste
  role: spirit burst carry
  archetypes:
  - spirit carry
  - burst caster
  - mobile assassin
  - late scaler
  tier: C
  trend: stable
  why: "Flying spirit burster whose pick tools are still shrunken, but Radiant Daggers'\
    \ spirit amp now applies to flat spirit damage and the two anti-burst slots (Cheat\
    \ Death 90->105s, Dispel Magic 45->52s) got worse in the same patch that raised\
    \ amp ceilings \u2014 her one-rotation kill window rose even though her range\
    \ did not."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: Radiant Daggers' spirit amp now applies to flat spirit damage\
    \ (Stalker etc.) and Light Eater hits enemies inside Steam Vents \u2014 two fixes,\
    \ no numbers moved. The amp rework plus 8% base HP off raises her burst ceiling\
    \ while Cheat Death/Dispel Magic cooldowns lengthen; harder Haunts keep the jungle\
    \ closed to her \u2014 held D, trend falling -> stable.\n\n11-04 Minor: measured\
    \ C -> B post-patch. Dazzling Trick T3 silence +1.25->+0.75s, Radiant Daggers\
    \ 30->25m and 7->6% spirit amp, Shining Wonder slow -32->-28%, cooldown 160->170s,\
    \ bounce 15.5->15m, T2 +90->+80 \u2014 every pick tool shrank at once.\n\n10-30\
    \ Halloween + Gameplay Update: B -> C. Shining Wonder 140->125 is the note; the\
    \ real hit is Radiant Regeneration (0.35->0.25 spirit regen scaling, heal-on-cast\
    \ 65->40, in-combat only) plus Healing Booster losing Extra Regen and +3 flat\
    \ regen, into buffed Decay/Toxic Bullets/stacking Healbane. Spirit Shielding 18->15%,\
    \ HVR 60->45% velocity and Metal Skin's +20% gravity compound it; pivot to Spirit\
    \ Lifesteal + Torment Pulse."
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
    - Wraith
    - Paradox
    - Drifter
    - Holliday
    - Haze
    loses_to:
    - Lady Geist
    - Lash
    - Bebop
    - Billy
    - Shiv
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    57%, Paradox 54%, Drifter 54%, Holliday 51%, Haze 50%. Worst: Lady Geist 40%,
    Lash 43%, Bebop 47%, Billy 47%, Shiv 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
Rat King:
  name: Rat King
  role: frontline brawler
  archetypes:
  - tank/frontline
  - lane bully
  tier: S
  trend: rising
  why: Still the 116-heavy-melee frontline who forces hub fights, and the ult that
    does it got longer lockdown (+35% knockup) and a faster banner (4m->5m); the crate
    route that funded him pays ~12% less until the ~25-minute crossover, so lane and
    Haunt income come first now.
  core_items:
  - Monster Rounds
  - High-Velocity Rounds
  - Opening Rounds
  - Extra Health
  - Cultist Sacrifice
  - Enduring Speed
  - Fortitude
  - Superior Cooldown
  - Compress Cooldown
  build_variants:
  - Gun bruiser
  - Vitality frontline
  - Swarm shred
  enabled_by:
  - "Tough Crate routes needing heavy melee \u2014 116 heavy melee, 800 HP, 2.0 regen\
    \ open guaranteed ~58-soul crates"
  - "Forced telegraphed hub fights at Sunken Plaza/Bell Tower \u2014 banner ult adds\
    \ move speed, slow immunity and DR"
  - "Gun-carry meta \u2014 Rat Swarm's bullet-resist shred and Royal Pestments deflect\
    \ punish Venator/Silver/Paradox"
  - Heavy-Melee Cauldrons and Healing Snacks 10->14% keep his frontline brawl ticking
  countered_by:
  - "Heal/save supports that out-sustain his damage window \u2014 Ivy, Kelvin, Paige,\
    \ Dynamo"
  - "Spirit burst that bypasses the anti-bullet barrier \u2014 Celeste"
  - Silence/CC (Silence Wave, Silencer) denying banner and barrier
  - Anti-heal (Healbane, Decay) against his regen stacking
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: Rule, Ratannia! knockup +35% and banner move speed 4m->5m,\
    \ Royal Pestments T2 bullet return 15->20% plus the >250-damage shotgun fix. He\
    \ is not on the excluded list, so he gets the +5% bullet damage growth per boon;\
    \ heavy crates 46+3.6/min -> 36+4.0/min cuts his crate route ~12% until the ~25-minute\
    \ crossover \u2014 held S/rising.\n\n11-04 Minor: measured S -> A post-patch.\
    \ Bullet damage 5.7->5.8, ammo 24->26, Rule, Ratannia! move speed +3->+4m and\
    \ T1 now -25s cooldown; Scrap Grenade fuse-extension 0.4->0.25s makes the melee-fuse\
    \ trick less reliable.\n\n10-30 Halloween + Gameplay Update: S -> A. Scrap Grenade\
    \ 70->60 (T2 +70->+60, T3 300->275), fuse +0.1s; Rule, Ratannia! knockup halved,\
    \ 160->180s and now goes on cooldown if he is stunned before placing; base bullet\
    \ -5% and growth -20%. Haunt camps +10% HP finish the one-button clear. Offsets:\
    \ Heavy-Melee Cauldrons, Healing Snacks 10->14%."
  builds:
  - name: Gun bruiser
    damage: gun
    core_items:
    - Monster Rounds
    - High-Velocity Rounds
    - Opening Rounds
    - Cultist Sacrifice
    - Fleetfoot
    - Berserker
    - Ballistic Enchantment
    popularity: primary
    notes: "Near-universal core \u2014 Monster Rounds + HVR at ~3 min into Opening\
      \ Rounds; Rat Swarm strips bullet resist so the Spreadshot/grenade window does\
      \ the work. Heavy crates now pay 36+4.0/min instead of 46+3.6/min (crossover\
      \ ~25 min), so value lane and Haunt income first and treat crate sweeps as a\
      \ post-25-minute line. Scrap Grenade is still not a one-button camp clear: pull\
      \ camps with melee, then grenade the clump."
  - name: Vitality frontline
    damage: hybrid
    core_items:
    - Extra Health
    - Sprint Boots
    - Enduring Speed
    - Fortitude
    - Compress Cooldown
    - Superior Cooldown
    popularity: secondary
    notes: Extra Health (91%) and Fortitude (90%) anchor the lead-the-charge build;
      Superior/Compress Cooldown (57.9%/57.7% WR) are mandatory rather than optional
      to cover the banner ult's cooldown. With 8% base HP moved into boons, buy the
      vitality slot earlier than before.
  - name: Swarm shred
    damage: spirit
    core_items:
    - Mystic Expansion
    popularity: niche
    notes: "Leans on Rat Swarm T3 shred plus Mystic Expansion AoE, but no dedicated\
      \ shred item shows in usage \u2014 under-built and data-thin."
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.55
  released_on: '2026-10-02'
  provisional: false
Baba:
  name: Baba
  role: bulky spirit bruiser-caster
  archetypes:
  - spirit carry
  - tank/frontline
  - lane bully
  - initiator
  tier: S
  trend: rising
  why: S-tier frontline whose resist wall has been trimmed three patches running,
    but Threadsap 18+0.3 on a 26s cooldown and Granny Long Legs 0.9 spirit scaling
    make her the rare tank that also wins the poke war; still folds to stacked anti-heal
    and to channel interrupts on her ult.
  core_items:
  - Extra Charge
  - Extra Regen
  - Mystic Regeneration
  - Spirit Strike
  - Spirit Resilience
  - Torment Pulse
  - Compress Cooldown
  - Spirit Snatch
  - Duration Extender
  - Superior Cooldown
  build_variants:
  - Spirit regen bruiser
  - Cooldown caster
  enabled_by:
  - "Tough Crates need heavy melee and Haunts group-and-sustain-check \u2014 Baba\
    \ clears both with Granny Long Legs melee (now 0.9 spirit scaling) plus a regen\
    \ stack"
  - Forced, telegraphed hub fights at Sunken Plaza and Bell Tower reward her AoE hex
    and silence on grouped enemies
  - Global slows -20% / air drag 35% favor grounded bruisers over flyers
  - Heavy-Melee Cauldrons and Healing Snacks 10->14%
  countered_by:
  - 'Anti-heal vs her regen wall: Healbane (now stacking), Decay -55%, Toxic Bullets
    40%'
  - Random brew order + 1.5s cycle removes on-demand silence/barrier
  - 'Sustain supports that neutralize her grind: Kelvin, Dynamo, Paige'
  - 'Channel interrupts/silence on her ult: Knockdown, Cursed Relic, Silencer'
  - 'Burst/mobile gun pressure she can''t out-poke: Holliday, Wraith; Plated Armor
    and Bullet Resilience vs her gun damage'
  last_changed_patch: Minor Update - 11-27-2026
  notes: "11-27 Minor: Threadsap 12+0.26->18+0.3 per bullet and 28->26s cooldown (~50%\
    \ more poke), Granny Long Legs spirit scaling 0.6->0.9 with 32->30s and 0.1s faster\
    \ playout, base bullet resist -7%->-4%, Feed The Birds T1 +4->+5m. Compensation\
    \ for the 11-26 resist-wall trims \u2014 S held, trend falling -> rising.\n\n\
    11-26 Minor: spirit resist scaling 0.05->0.02, move speed 6.5->6.4m, Threadsap\
    \ 16->10s (T2 +8->+6s) but 8->12 damage per bullet; Granny Long Legs now stuns\
    \ her when parried and heavy melee no longer hits through walls; Feed The Birds\
    \ 450->650 max damage, 18->20m, time-to-max 3.5->4s and blocked by invulnerable/unstoppable\
    \ targets. Kelvin and Holliday nerfs offset \u2014 held S, trend falling.\n\n\
    11-04 Minor: S held (measured). Spirit Resistance scaling 0.7->0.5, melee damage\
    \ -10% per boon, Granny Long Legs melee/debuff resist 30->25%, Baba's Brew cooldown\
    \ 27->28s, cycle 1.5->1.6s and burn scaling 0.15->0.13 \u2014 the resist wall\
    \ and crate-clear both thinner."
  builds:
  - name: Cooldown caster
    damage: spirit
    core_items:
    - Compress Cooldown
    - Spirit Snatch
    - Duration Extender
    - Superior Cooldown
    - Rapid Recharge
    - Spirit Resilience
    popularity: primary
    notes: "The regen shell is gone \u2014 Radiant Regeneration and Healing Booster\
      \ were both gutted \u2014 so the cooldown/duration line is the build now. Brew\
      \ order is random each cast on a 1->1.5s cycle: hold the cast until the needed\
      \ brew cycles in rather than opening fights blind."
  - name: Spirit bruiser
    damage: spirit
    core_items:
    - Extra Charge
    - Extra Regen
    - Mystic Regeneration
    - Spirit Strike
    - Torment Pulse
    - Spirit Resilience
    popularity: secondary
    notes: HP/regen filler to out-sustain Haunt chip and hub fights; Torment Pulse
      18->22% melee resist is the only sustain gain, and anti-heal stacking (Decay
      -55%, Healbane) now cuts straight through it.
  matchups:
    beats:
    - Paradox
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    61%. Worst: .'
  confidence: 0.55
  released_on: '2026-10-06'
  provisional: false
Solomon:
  name: Solomon
  role: zone-control support
  archetypes:
  - support/healer
  - initiator
  - poke/siege
  tier: C
  trend: stable
  why: Zone-control support whose Bishop is the damage; Setup Bishop T2 now opens
    the second-bishop recast without a recall and rooks survive Time Wall/Ink and
    reflect off crates, but both of his listed losing lanes (Rat King, Celeste) got
    stronger this patch, so the floor does not move.
  core_items:
  - Extra Spirit
  - Mystic Expansion
  - Improved Spirit
  - Superior Cooldown
  - Greater Expansion
  - Compress Cooldown
  - Mystic Burst
  - High-Velocity Rounds
  - Opening Rounds
  build_variants:
  - Spirit cooldown control
  - Gun lane
  - Vitality/sustain
  enabled_by:
  - Hub-fight meta (Sunken Plaza ~5-8 min, Bell Tower 8+) rewarding telegraphed zone
    control
  - "Cooldown stacking \u2014 Superior Cooldown (84%), Greater Expansion (81%), Compress\
    \ Cooldown (73%)"
  - 'Heavy melee 116 opening Tough Crates: not a camp-clearer, so income rides on
    guaranteed 58-soul routes and team souls'
  - "Front-line-heavy lobbies \u2014 beats Abrams, Mo & Krill, Shiv"
  countered_by:
  - 'Burst mobility landing before the self-cast Knight''s invuln: Lash (S), Holliday,
    Calico, Yamato (all A/S, rising)'
  - Silence (Silencer, Silence Wave) denying the cooldown loop
  - Unstoppable ignoring rook immobilize; Knockdown on the cast
  - Rat King (A, stable) and Celeste spirit burst closing into his zone (35% losses)
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: Setup Bishop T2 opens the second-bishop recast without a recall,\
    \ Rook Battery survives Paradox Time Wall and Violet's Living Ink and reflects\
    \ off heavy crates; Move King and Move Piece now grant Spellslinger/Radiant Regeneration\
    \ charges, making a charge item testable. Rat King and Celeste both got stronger\
    \ \u2014 held C/stable.\n\n11-04 Minor: no direct change; Baba (spirit-resist\
    \ scaling 0.7->0.5, melee -10%) and Celeste (silence/cast range/ult) were nerfed,\
    \ but Rat King \u2014 his other listed loss \u2014 was buffed, so the floor rises\
    \ without a tier move \u2014 held D/stable.\n\n10-30 Halloween + Gameplay Update:\
    \ base bullet 30->25 and -20% headshot gut the HVR/Opening Rounds lane crutch,\
    \ Rook Battery 1.3->0.9 scaling is a real damage cut, Develop Queen 210->240s;\
    \ Setup Bishop is now the damage (0.64->0.85 on-square, T1 slow +25%, T3 shred\
    \ -5%/stack on impact) and checkmate is base kit. Max Bishop over Rook Battery.\
    \ Three losing matchups (Rat King, Baba, Celeste) ate major nerfs. C held."
  builds:
  - name: Spirit cooldown control
    damage: spirit
    core_items:
    - Extra Spirit
    - Mystic Expansion
    - Improved Spirit
    - Mystic Burst
    - Compress Cooldown
    - Superior Cooldown
    - Greater Expansion
    - Boundless Spirit
    popularity: primary
    notes: Stacks spirit power + cooldown reduction (Superior Cooldown 84% at 20:00,
      Greater Expansion 81%, Compress Cooldown 73%) to spam Bishop/Rook; the only
      shell where single items beat his 42.6% baseline (Mystic Burst 44.6%, Boundless
      Spirit 49.3%).
  - name: Gun lane
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    popularity: secondary
    notes: "HVR (86% at 2:42) and Opening Rounds (83% at 5:06) are near-universal\
      \ early buys but sit at the ~43% baseline \u2014 the day-0 full-weapon path\
      \ (Swift Striker, Extended Magazine) never shows up in usage, so treat this\
      \ as a lane crutch, not a carry build."
  - name: Vitality/sustain
    damage: spirit
    core_items:
    - Grit
    - Extra Stamina
    - Guardian Ward
    - Stamina Mastery
    popularity: niche
    notes: Stamina/HP fillers (Extra Stamina 68%, Grit 53%) to survive dive-heavy
      lobbies; the day-0 'Barrier support' shell (Divine Barrier, Healbane, Healing
      Booster, Superior Duration) is absent from high-rank usage.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.4
  released_on: '2026-10-09'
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
  why: Spirit mark-burster taking a third straight Strix Salvo cut (26s, 0.62 scaling)
    plus Chimera Mk1 radius 8m->6.5m, so the overheat dive no longer clips a stacked
    team; the charge-item fix (Jettison Fuel and Strix Salvo now grant charges) is
    the one new line, and 8% less base HP hurts a 730-HP flyer most.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: Strix Salvo cooldown 25->26s and spirit scaling 0.681->0.62,\
    \ Chimera Mk1 radius 8m->6.5m with a shorter air return after impact; Jettison\
    \ Fuel and Strix Salvo now grant Spellslinger/Radiant Regeneration charges, and\
    \ Close The Deal shows a health bar on low-HP enemies. Express Shot's growth cut\
    \ trims the hybrid line \u2014 S -> A, trend falling.\n\n11-04 Minor: measured\
    \ B -> S post-patch. Close The Deal execute +75->+55%, Strix Salvo spirit scaling\
    \ -8%, Chimera Mk1 T2 heal 150->125 and heal scaling 2.0->1.7 \u2014 the dive-pick\
    \ pays less and the mark no longer finishes targets above half HP.\n\n10-30 Halloween\
    \ + Gameplay Update: Chimera Mk1 nerfed across the board \u2014 jetpack unusable\
    \ while cursed, slows now cut jetpack impulse harder (worse under movement-ability\
    \ silence), grounding pulls land more reliably. HVR 60->45% velocity hits his\
    \ lone weapon staple; the Close The Deal damage fix is the only gain. C held,\
    \ trend rising -> stable."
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
    notes: "Spirit stacking amplifies Strix Salvo marks and the Close The Deal execute\
      \ while Mystic Burst/Expansion give the overheat-dive AoE. Jettison Fuel and\
      \ Strix Salvo now grant Spellslinger/Radiant Regeneration charges, so a charge\
      \ item is a live line \u2014 but Radiant Regeneration's 10-30 gutting caps the\
      \ ceiling. Chimera Mk1 at 6.5m is a single-target overheat hit, not a team clipper."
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
      \ across both builds. Express Shot's secondary-fire growth cut trims this variant\
      \ further, so it is now clearly the weaker line."
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.55
  released_on: '2026-10-13'
  provisional: false
Violet:
  name: Violet
  role: spirit zone-control caster
  archetypes:
  - spirit carry
  - burst caster
  - initiator
  - late scaler
  tier: C
  trend: stable
  why: Zone caster whose ult was cut on every axis at 10-30 and whose regen stack
    (Radiant Regeneration 96%, Mystic Regeneration 93%, Healing Booster 78%) now faces
    a weaker stacked anti-heal ceiling (82.2->72%), the one item-side relief her build
    needed; still 50.8% and no escape.
  core_items:
  - Extra Spirit
  - Mystic Regeneration
  - Extra Charge
  - Improved Spirit
  - Rapid Recharge
  - Superior Cooldown
  - Boundless Spirit
  - Tankbuster
  - Spirit Lifesteal
  build_variants:
  - Spirit caster (lead)
  - Anti-bruiser sustain
  - Mystic Shot poke
  enabled_by:
  - "Grouped, chasing Haunt camps \u2014 AoE spirit clear is the fastest income in\
    \ the off-lane corridor meta"
  - "Tough Crates (58 souls, guaranteed) \u2014 opened on her standard 116 heavy melee\
    \ without committing to a gun build"
  - Scheduled hub fights at Bell Tower (~280 souls, one rope, three vaults) and Sunken
    Plaza plus Buff Container rolls, where a vision-blocking silence zone decides
    the contest
  - "Superior Cooldown + Boundless Spirit \u2014 the kit is cooldown-gated and those\
    \ are the only two purchases above her baseline (52.9% / 54.4%)"
  - "Tankbuster \u2014 the meta's frontline density (Rat King, Mo & Krill, Victor,\
    \ Shiv, Silver) makes %-HP spirit damage her best mid-game slot"
  countered_by:
  - "Dive assassins (Lash, Holliday, Calico, Yamato) \u2014 no dash, 710 HP, no escape\
    \ once the engage lands"
  - "Vindicta \u2014 39% WR, outranges the zone and flyers are the one ranged archetype\
    \ she does not beat"
  - "Frontline HP stacks (Rat King, Mo & Krill, Baba \u2014 all 41%) that walk through\
    \ the DoT"
  - "Healbane / anti-heal \u2014 Radiant Regeneration (96%), Mystic Regeneration (93%)\
    \ and Healing Booster (78%) are near-universal, so one anti-heal item taxes most\
    \ of her spend"
  - "Silence Wave / Knockdown / Disarming Hex \u2014 interrupt or cancel the Still\
    \ Life gaze"
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-27 Minor: no direct change; Baba's Threadsap 12->18 and Granny Long Legs\
    \ 0.6->0.9 scaling strengthen a listed frontline loss (41% vs Baba), the only\
    \ cross-hero pressure on her \u2014 held D, trend stable.\n\n11-04 Minor: no direct\
    \ change; Healbane's stacked heal-cut ceiling 82.2->72% is the one item-side relief\
    \ for her Radiant Regeneration/Mystic Regeneration/Healing Booster stack, while\
    \ Baba's resist/melee cuts soften a listed loss and Rat King's buffs worsen another\
    \ \u2014 held B, trend falling -> stable.\n\n10-30 Halloween + Gameplay Update:\
    \ B -> C. Abstract Landscape 165->180s, 0.04->0.01 duration scaling, ends on death,\
    \ 0.5->0.75s re-apply and T3 ink destructible again; Still Life stun 1.0->0.9s,\
    \ LOS required at channel end, T1 regen only while drawing (0.25->0.15). Spirit\
    \ Lifesteal 6->8 spirit / 13->15% is the replacement sustain; anti-heal stacking\
    \ taxes the rest."
  builds:
  - name: Spirit caster (lead)
    damage: spirit
    core_items:
    - Extra Spirit
    - Mystic Regeneration
    - Extra Charge
    - Improved Spirit
    - Rapid Recharge
    - Superior Cooldown
    - Boundless Spirit
    - Spirit Lifesteal
    popularity: primary
    notes: Cooldown/regen ramp into T3-T4 spirit; Radiant Regeneration is out and
      Spirit Lifesteal (6->8 spirit, 13->15%) is the replacement sustain. Only Superior
      Cooldown (52.9%) and Boundless Spirit (54.4%) beat her 46% baseline, and both
      land after 24 min.
  - name: Anti-bruiser sustain
    damage: spirit
    core_items:
    - Extra Regen
    - Grit
    - Spirit Shielding
    - Tankbuster
    - Spirit Lifesteal
    popularity: secondary
    notes: Vitality shell plus Tankbuster (57% share, 49.7% WR, 24.4 min) to chew
      the Rat King/Mo & Krill/Victor/Shiv frontlines; Healing Booster lost Extra Regen
      and its flat regen, and the regen half dies to Healbane stacking.
  - name: Mystic Shot poke
    damage: hybrid
    core_items:
    - Mystic Shot
    - Mystic Burst
    popularity: niche
    notes: Mystic Shot (47% share, 46.9%) is the only weapon-side item left in her
      data; the Living Ink / High-Velocity Rounds gun line from the day-0 read has
      fallen out of usage entirely.
  matchups:
    beats:
    - Haze
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Haze 52%.
    Worst: .'
  confidence: 0.6
  released_on: '2026-10-16'
  provisional: false
Nurse Harrow:
  name: Nurse Harrow
  role: marksman-support hybrid
  archetypes:
  - gun carry
  - support/healer
  tier: A
  trend: falling
  why: Marksman-healer whose -30% bullet velocity and steeper long-range falloff push
    her out of the poke lane and into the Titanic Magazine mag-dump; Healing Needles
    no longer feeds charge items, and 8% less base HP is worst on a 0-regen 730-HP
    frame.
  core_items:
  - Extra Regen
  - Extended Magazine
  - Titanic Magazine
  - Extra Stamina
  - Kinetic Dash
  - Extra Spirit
  - Arcane Surge
  - Superior Cooldown
  - Superior Duration
  build_variants:
  - Mag-dump sustain
  - Cooldown/Duration spirit
  - Ricochet gun carry
  enabled_by:
  - "Sustain-bruiser / melee-frontline meta (Shiv, Billy, Rat King, Victor, Mo & Krill\
    \ all up) \u2014 the fights she wins are long, grouped and close-range, where\
    \ cone DoT and AoE heal both pay"
  - "Hub scheduling at Bell Tower, Sunken Plaza and Buff Container spawns \u2014 the\
    \ map now forces grouped fights on her terms"
  - "Cast-on-press (10-20) \u2014 Leech into Vapors into Needles resolves on input,\
    \ so her combo no longer drops a window"
  - "Buff Container permanent rolls \u2014 Leech Therapy eats buff duration and T3\
    \ Needles extends her team's, so contested containers hand her value"
  - "Ricochet (38% share, 59.1% WR) \u2014 bounces feed her gun-damage charge economy\
    \ in precisely the stacked fights the map creates"
  countered_by:
  - "Long-range spirit burst and zone control (Baba 43%, Celeste 45%, Wraith 46%)\
    \ \u2014 none of it enters the fear cone, and no dash or regen means the fight\
    \ ends before Healing Needles pay"
  - "Healbane / Decay / Toxic Bullets \u2014 anti-heal is the archetype answer to\
    \ a healer, and all her sustain is healing-based"
  - "Silencer / Cursed Relic / Knockdown \u2014 Lurking Terrors is a channel and her\
    \ survivability is ability-based; Knockdown stops the channel outright"
  - "Plated Armor \u2014 the needle charge economy runs on gun damage, and Armor Piercing\
    \ Rounds is the answer but eats a slot she needs for uptime"
  - "Off-angle dives and hooks \u2014 the fear cone only covers the facing arc, and\
    \ Dynamo's 45% shows what an AoE engage does to her"
  - "Lane bullies at the top (Paige, Apollo at S) \u2014 0 base regen and 730 HP mean\
    \ she loses the attrition lane she is supposed to win"
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26 Minor: bullet velocity -30% with steeper long-range falloff and Leech\
    \ Therapy projectile speed -15%; Healing Needles no longer grants a Spellslinger/Radiant\
    \ Regeneration charge. She is not on the excluded list, so she keeps the +5% bullet\
    \ damage growth per boon, and health snacks 180->120s blunt the lane tax \u2014\
    \ A -> B, trend stable -> falling.\n\n11-04 Minor: B held. Bullet damage +8%,\
    \ Lurking Terrors fear buildup 2->1.75s and vertical angle 50->65% \u2014 faster,\
    \ wider lockdown steadies a falling A-tier; single-source anti-heal still answers\
    \ her healing-based sustain.\n\n10-30 Halloween + Gameplay Update: Lurking Terrors\
    \ fear buildup 1.3->2s, T3 immunity -> 50% damage reduction, no fear from >50\xB0\
    \ above/below the target's view; base gun damage -10%, Healing Needles 25->22\
    \ (T2 +20->+16) but spirit scaling 0.2->0.24; Leech Therapy ground leeches 180s\
    \ -> 120s + 3s/min and cleared on round reset. Anti-heal buffs land on a dedicated\
    \ healer. B held, trend stable -> falling."
  builds:
  - name: Mag-dump sustain
    damage: gun
    core_items:
    - Extra Regen
    - Extended Magazine
    - Titanic Magazine
    - Extra Stamina
    - Kinetic Dash
    popularity: primary
    notes: "The build lands before 10 minutes and buys uptime, not damage: Titanic\
      \ Magazine (98%) is her fire-rate package and Kinetic Dash plus Extra Stamina\
      \ buy the dash her kit lacks. The -30% bullet velocity makes this the default\
      \ over any long-range poke \u2014 play closer to land shots. Healing Booster\
      \ is out now that it lost Extra Regen and +3 flat regen, so Extra Regen carries\
      \ the lane alone."
  - name: Cooldown/Duration spirit
    damage: spirit
    core_items:
    - Extra Spirit
    - Arcane Surge
    - Improved Spirit
    - Duration Extender
    - Superior Cooldown
    - Superior Duration
    popularity: secondary
    notes: "Every item she buys after ~18 minutes in these games is spirit, and Superior\
      \ Cooldown (52.7%) and Superior Duration (52.0%) are her two best non-luxury\
      \ win rates \u2014 ability uptime, not raw spirit, is the payload. Healing Needles\
      \ no longer grants a charge, so the charge-item cycle is gone; lean on uptime\
      \ and its 0.2->0.24 spirit scaling instead."
  - name: Ricochet gun carry
    damage: gun
    core_items:
    - Titanic Magazine
    - Extended Magazine
    - Healing Booster
    - Kinetic Dash
    - Ricochet
    popularity: niche
    notes: Ricochet's 59.1% is the sample's biggest outlier and the natural T4 for
      a charge economy fed by gun damage, but a 27-minute buy time means part of that
      win rate is 'already winning'. With -30% bullet velocity, buy it as a stacked-fight
      multiplier, not for reach.
  matchups:
    beats:
    - Abrams
    - Shiv
    - Mina
    - Wraith
    - Lash
    loses_to:
    - Vindicta
    - Holliday
    - Ivy
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Abrams
    59%, Shiv 56%, Mina 55%, Wraith 54%, Lash 53%. Worst: Vindicta 45%, Holliday 46%,
    Ivy 48%, Lady Geist 49%.'
  confidence: 0.6
  released_on: '2026-10-20'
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
