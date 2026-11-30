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
  "hero": "Celeste",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "She is a listed late scaler and both stalling tools are gone \u2014 the lead-scaled crystal delay and the trailing-team Rift resists \u2014 so an ahead team's Mid-Boss turns into a push window sooner.",
   "Mobile assassins lose the trailing-side steal playbook, which is where her dive-and-burst pattern used to convert a losing objective fight.",
   "No item moved for her spirit sustain-burst shell (Extra Regen/Mystic Regeneration/Torment Pulse), so this is purely the systems squeeze."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Two comeback levers gone while she is a late scaler \u2014 less time for her ramp to arrive.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Rat King",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "The Rejuvenator dropping at a fixed 6.5s (no lead penalty, 1s faster) rewards the team that stages the pit \u2014 his banner already forces exactly those telegraphed hub fights at Sunken Plaza and Bell Tower.",
   "Trailing-team Rift resists removed means contested objectives resolve toward the stronger, more committed frontline, which is his DR/move-speed banner window.",
   "Tank/frontline archetype rises on both changes; no item in his gun-bruiser core moved."
  ],
  "build_changes": [
   "Stage Mid-Boss rather than waiting for a pick: the crystal now converts in 6.5s flat, so the banner window covers the whole drop."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Banner hub fights now decide Mid-Boss: a fixed 6.5s crystal means the committed body wins the pit.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Baba",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Fixed 6.5s Rejuvenator with no net-worth scaling turns the Mid-Boss into a commitment check \u2014 her regen wall plus AoE hex/silence is built for standing in that pit.",
   "No trailing-team resists at Unstable Rift means the fight resolves on bodies and positioning, not on a defensive stat grant to the team that is behind.",
   "Tank/frontline archetype up on both changes; nothing in her cooldown-caster core moved."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Frontline brawler gains from the deterministic Mid-Boss window; no direct change, still an S-tier body.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Solomon",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Initiator archetype up: rooks set and hold the pit, and the crystal now drops in a flat 6.5s regardless of the gold graph, so his setup converts faster.",
   "Rift resists for the trailing team are gone, so his zone-control contest is decided by who arrived set up \u2014 his preferred shape.",
   "Low confidence: his KB read is thin (0.4) and no item in his spirit/cooldown shell moved."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Initiator up: his rooks set the pit and the crystal converts in a flat 6.5s.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Deadman Danny",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Mobile assassins lose value: no Rift resists for the trailing team and a faster, deterministic Mid-Boss shrink the trailing-side contest playbook his committed dives exploit.",
   "Late scaler pressure is unchanged but the stalling tools that let games stretch toward his Boundless Spirit timing are gone.",
   "His spirit mark-burst core (HVR, Mystic Burst/Expansion, Tankbuster) took no item change, so the hit is purely systems."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Mobile assassins lose the comeback steal playbook \u2014 dives still pay, but the trailing-team objective flip is gone.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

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
  why: "Flying spirit burster whose income route just got refunded \u2014 Medium Haunt\
    \ 71->85 with 1.5%/min growth and faster respawns pays the AoE clear that funds\
    \ her \u2014 and whose Radiant Daggers amp now applies to flat spirit damage,\
    \ so the one-rotation kill is real. Silver's +4% base gun and denser crates keep\
    \ the anti-air tax on, and her pick range still has not recovered."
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
  notes: "11-29 Minor: no direct change; richer, faster Haunt cycle refunds the AoE\
    \ camp clear the 11-26 Haunt buff taxed, and she is not on the exclusion list\
    \ so she takes +4% base gun (small on a spirit build). Silver \u2014 her grounding\
    \ counter \u2014 gained both, so the anti-air tax is unchanged. Held C/stable.\n\
    11-26 Minor: Radiant Daggers' spirit amp now applies to flat spirit damage (Stalker\
    \ etc.) and Light Eater hits enemies inside Steam Vents \u2014 two fixes, no numbers\
    \ moved. The amp rework plus 8% base HP off raises her burst ceiling while Cheat\
    \ Death/Dispel Magic cooldowns lengthen; harder Haunts keep the jungle closed\
    \ to her \u2014 held D, trend falling -> stable.\n11-04 Minor: measured C -> B\
    \ post-patch. Dazzling Trick T3 silence +1.25->+0.75s, Radiant Daggers 30->25m\
    \ and 7->6% spirit amp, Shining Wonder slow -32->-28%, cooldown 160->170s, bounce\
    \ 15.5->15m, T2 +90->+80 \u2014 every pick tool shrank at once."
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
  trend: stable
  why: Frontline brawler whose banner still forces the hub fights, but he is on the
    base gun exclusion list, so every non-excluded laner now out-trades him by 4%
    while his only compensation is a 165s crate cycle that breaks even around 25 minutes.
    Lane and Haunt income come first; treat crate sweeps as a mid-game line, not the
    opening route.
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
  notes: "11-29 Minor: newly on the base gun exclusion list \u2014 he misses the +4%\
    \ every non-excluded laner gains; crate respawn 180->165s raises Tough Crate uptime\
    \ but only partly repays the 11-26 payout cut (crossover ~25 min), and the nearby\
    \ objective share 25->40% pays the hub fights his banner forces. S held, trend\
    \ rising -> stable.\n11-26 Minor: Rule, Ratannia! knockup +35% and banner move\
    \ speed 4m->5m, Royal Pestments T2 bullet return 15->20% plus the >250-damage\
    \ shotgun fix. Heavy crates 46+3.6/min -> 36+4.0/min cuts his crate route ~12%\
    \ until the ~25-minute crossover \u2014 held S/rising.\n11-04 Minor: measured\
    \ S -> A post-patch. Bullet damage 5.7->5.8, ammo 24->26, Rule, Ratannia! move\
    \ speed +3->+4m and T1 now -25s cooldown; Scrap Grenade fuse-extension 0.4->0.25s\
    \ makes the melee-fuse trick less reliable."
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
    but light melee now carries spirit damage (26+0.32, 35% of heavy), so every melee
    trade and crate clear adds damage, and Feed The Birds casts while she melees.
    Still folds to stacked anti-heal and to channel interrupts on her ult.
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
    \ clears both with Granny Long Legs (heavy 0.9 spirit scaling, light now 35% of\
    \ heavy) plus a regen stack"
  - Forced, telegraphed hub fights at Sunken Plaza and Bell Tower reward her AoE hex
    and silence on grouped enemies
  - Global slows -20% / air drag 35% favor grounded bruisers over flyers
  - Heavy-Melee Cauldrons and Healing Snacks 10->14%
  - Crate respawn 180->165s and richer Haunt bounties on her camp-clear route
  countered_by:
  - 'Anti-heal vs her regen wall: Healbane (now stacking), Decay -55%, Toxic Bullets
    40%'
  - Random brew order + 1.5s cycle removes on-demand silence/barrier
  - 'Sustain supports that neutralize her grind: Kelvin, Dynamo, Paige'
  - 'Channel interrupts/silence on her ult: Knockdown, Cursed Relic, Silencer'
  - 'Burst/mobile gun pressure she can''t out-poke: Holliday, Wraith; Plated Armor
    and Bullet Resilience vs her gun damage'
  last_changed_patch: Minor Update - 11-29-2026
  notes: "11-29 Minor: Granny Long Legs light melee now deals 26+0.32 spirit (35%\
    \ of heavy) and Feed The Birds can be cast while meleeing; crate respawn 180->165s\
    \ plus Medium Haunt 71->85 feed her camp-clear, and Kelvin's move speed 6.7->6.5m\
    \ with ramping Arctic Beam slow trims a listed sustain counter. S held, trend\
    \ rising.\n11-27 Minor: Threadsap 12+0.26->18+0.3 per bullet and 28->26s cooldown\
    \ (~50% more poke), Granny Long Legs spirit scaling 0.6->0.9 with 32->30s and\
    \ 0.1s faster playout, base bullet resist -7%->-4%, Feed The Birds T1 +4->+5m.\
    \ Compensation for the 11-26 resist-wall trims \u2014 S held, trend falling ->\
    \ rising.\n11-26 Minor: spirit resist scaling 0.05->0.02, move speed 6.5->6.4m,\
    \ Threadsap 16->10s (T2 +8->+6s) but 8->12 damage per bullet; Granny Long Legs\
    \ now stuns her when parried and heavy melee no longer hits through walls; Feed\
    \ The Birds 450->650 max damage, 18->20m, time-to-max 3.5->4s and blocked by invulnerable/unstoppable\
    \ targets. Kelvin and Holliday nerfs offset \u2014 held S, trend falling."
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
  why: "Zone-control support whose Bishop is the damage and who now gets paid for\
    \ standing on the structure he sieges \u2014 nearby objective share 25->40% plus\
    \ a full +4% base gun. Rat King's slide onto the exclusion list opens a lane he\
    \ used to lose, but Celeste still gains, so the floor does not move."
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
  notes: "11-29 Minor: no direct change; not on the exclusion list so he takes +4%\
    \ base gun into the HVR/Opening Rounds lane, crate respawn 180->165s raises Tough\
    \ Crate uptime, and nearby objective share 25->40% pays him for the structure\
    \ fights his rooks set up. Rat King now misses the +4% (a listed loss), Celeste\
    \ gains \u2014 C held, stable.\n11-26 Minor: Setup Bishop T2 opens the second-bishop\
    \ recast without a recall, Rook Battery survives Paradox Time Wall and Violet's\
    \ Living Ink and reflects off heavy crates; Move King and Move Piece now grant\
    \ Spellslinger/Radiant Regeneration charges, making a charge item testable. Rat\
    \ King and Celeste both got stronger \u2014 held C/stable.\n11-04 Minor: no direct\
    \ change; Baba (spirit-resist scaling 0.7->0.5, melee -10%) and Celeste (silence/cast\
    \ range/ult) were nerfed, but Rat King \u2014 his other listed loss \u2014 was\
    \ buffed, so the floor rises without a tier move \u2014 held D/stable."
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
  trend: stable
  why: "Spirit mark-burster whose income route is the one that got richer \u2014 Spirit\
    \ AoE clear on a Haunt cycle paying 71->85 with faster respawns \u2014 and who\
    \ takes the full +4% base gun while keeping the marks. The three straight Strix\
    \ Salvo cuts and 6.5m Chimera radius still cap the dive, and the respawn ramp\
    \ now starting at 0% net-worth lead makes a whiffed dive costlier."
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
  notes: "11-29 Minor: no direct change; Medium Haunt 71->85 with 1.5%/min growth\
    \ and faster respawns refund his Spirit AoE clear, he is not on the exclusion\
    \ list so he takes +4% base gun, and +25 base HP is a small buffer. The respawn\
    \ ramp moving 15-30% -> 0-20% richer taxes his committed dives. S held, trend\
    \ falling -> stable.\n11-26 Minor: Strix Salvo cooldown 25->26s and spirit scaling\
    \ 0.681->0.62, Chimera Mk1 radius 8m->6.5m with a shorter air return after impact;\
    \ Jettison Fuel and Strix Salvo now grant Spellslinger/Radiant Regeneration charges,\
    \ and Close The Deal shows a health bar on low-HP enemies. Express Shot's growth\
    \ cut trims the hybrid line \u2014 S -> A, trend falling.\n11-04 Minor: measured\
    \ B -> S post-patch. Close The Deal execute +75->+55%, Strix Salvo spirit scaling\
    \ -8%, Chimera Mk1 T2 heal 150->125 and heal scaling 2.0->1.7 \u2014 the dive-pick\
    \ pays less and the mark no longer finishes targets above half HP."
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
