# Task: verdicts for the reader's hero pool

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

## Hero analysis entries for the pool heroes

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
  "hero": "Paradox",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "As an initiator she technically benefits from the faster, lead-independent crystal drop, but a 46.9% hero with a gutted carbine burst is not fixed by an objective timer."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "The initiator side of the patch is a rounding error on a hero that still has no burst to convert a pick with.",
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
  "hero": "Holliday",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Mobile-assassin archetype down: the shorter Mid-Boss conversion and the removal of trailing-team Rift resists shrink the contest-and-steal playbook roamers use.",
   "Initiator archetype up: lasso picks into a pre-staged pit or hub fight are exactly the setup the fixed 6.5s crystal rewards \u2014 the two roughly cancel."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Slightly worse at stealing objectives, slightly better at starting the fight that wins them \u2014 a wash.",
  "verdict": "keep",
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
   "Tank/frontline is flagged up on the deterministic Mid-Boss pit, but mobile assassin is flagged down on the shrunken Rift contest \u2014 his two archetypes pull opposite ways.",
   "At 45.7% with a D-tier read, neither minor lever changes his standing."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Frontline up, assassin down \u2014 net nothing for a hero already sitting at the bottom.",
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
  "hero": "Mina",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "The mobile-assassin contest playbook shrinks (no Rift resists for the trailing team), which trims where a dive assassin steals objectives.",
   "The same changes push the game toward tempo, and tempo/snowball early picks are her listed enabler \u2014 roughly a wash."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; the tempo tilt trades her Rift-contest value for slightly better early snowball \u2014 a wash.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Drifter",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Tank/frontline ticks up: the fixed 6.5s Rejuvenator drop rewards the side that already committed bodies to the Mid-Boss pit, which is his melee brawl.",
   "Mobile assassin ticks down: with no trailing-team Rift resists, the behind-side objective contest he dives into resolves toward the stronger team."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No kit change; the faster Mid-Boss rewards committed front-line bodies, which is how he already plays.",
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
  notes: "Minor Update - 11-29-2026 (indirect): off the +4% base-gun exclusion list\
    \ \u2014 a marginal gain for the carbine line she no longer builds \u2014 while\
    \ the 0-20% respawn ramp makes her pick-gold deaths costlier and +25 HP is a token\
    \ buffer.\nMinor Update - 11-27-2026 (indirect): Baba \u2014 Paradox's worst lane\
    \ at 38% \u2014 got Threadsap 12->18 damage, cooldown 28->26s and Granny Long\
    \ Legs spirit scaling 0.6->0.9.\nMinor Update - 11-26-2026 (direct): Kinetic Carbine\
    \ max damage 125->110% and T3 +55->+40% cut the burst her picks convert, on top\
    \ of Express Shot growth and Sharpshooter falloff +20->+18%; the amp rework raises\
    \ the ability-burst line's flat damage."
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
Holliday:
  name: Holliday
  role: mobile assassin
  archetypes:
  - mobile assassin
  - initiator
  tier: C
  trend: stable
  why: "Mobile lasso assassin with a thin magazine (8 rounds) and no carry-scaling\
    \ pass \u2014 excluded from the +4% base gun while the heroes she lanes against\
    \ took it. Her picks still pay, but with the respawn ramp starting at 0% net worth\
    \ her early kill gold now buys her a longer death timer."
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
  notes: "Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun while\
    \ lane opponents gained it; the respawn ramp moving from 15-30% to 0-20% richer\
    \ makes a pick-while-ahead playstyle costlier on death, and +25 base HP is only\
    \ a small buffer.\nMinor Update - 11-26-2026 (direct): ammo 10->8, bullet damage\
    \ per boon 1.144->1.05 and Crackshot spirit scaling 1.116->0.9 thin her pick burst;\
    \ she is also excluded from the +5% per-boon bullet growth, so Extra Charge/Rapid\
    \ Recharge reload uptime outranks raw damage. Richer first blood (125->175) still\
    \ rewards her pick playstyle.\nMinor Update - 11-04-2026 (indirect): Mo & Krill\
    \ \u2014 a matchup she currently wins (~52%) \u2014 got Sand Blast T2 to -28%\
    \ slow/-28% dash distance (from -24%/-26%), Burrow radius +0.5m and Combo HP per\
    \ kill 40->50, so the point-blank lockdown she plays into often got stronger.\
    \ She buys no Healbane, so the item change does nothing for her."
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
Mina:
  name: Mina
  role: mobile spirit assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: D
  trend: stable
  why: "Mobile burst assassin whose Love Bites nuke is still smaller than 11-26 (1.85->1.5\
    \ scaling, base regen 2->1.5) and who runs a single dispel per fight at 52s; 11-29\
    \ repays her only at the margins \u2014 she collects the +4% base gun and +25\
    \ HP while Warden and Lady Geist, two of her five worst lanes, do not."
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
  notes: '11-29: no direct change; she collects the +4% base gun and +25 HP while
    Warden (43%, a listed loss) lost Last Stand lifesteal 90->70%, 1m range, 5 DPS
    and stamina cooldown 4.5->5.25s, and Lady Geist (42%) is on the exclusion list.
    Richer Haunts pay her grouped-camp AoE clear; the respawn tax starting at 0% net
    worth lead lightly taxes her early pick gold.


    11-26: Love Bites scaling 1.85->1.5 with T2 now +0.35, base regen 2->1.5, Sanguine
    Retreat T3 4m->3m plus a new 2nd->3rd cast delay; Dispel Magic 45->52s cuts her
    dispel backbone to one per fight. Sanguine Retreat recast now grants charges on
    Spellslinger/Radiant Regeneration.


    11-04: no direct change; Mo & Krill''s Scorn/Burrow buffs and Ivy''s rebound from
    the anti-heal stack cut harden her two worst matchups.'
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
  why: Blind-pickable spirit-melee bruiser whose sustain and heavy-melee crate access
    just got richer (Medium Haunt 71->85, crates 180->165s) and whose two worst lanes,
    Warden and Kelvin, were both nerfed 11-29; Apollo's Riposte still procs on melee
    hits and he has no hard CC or closing mobility.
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
  notes: "11-29: no direct change; the richer Haunt cycle plus 165s crates make Tough\
    \ Crate sweeping a scheduled income line off his Melee Lifesteal route, and Warden\
    \ (41%) and Kelvin (43%) were both nerfed in lanes he loses. Apollo's Riposte\
    \ knockback covers less horizontal ground for the same airtime.\n\nMinor Update\
    \ - 11-27-2026 (indirect): Apollo's Riposte now procs on melee hits (20s cd, longer\
    \ T2 debuff), so melee trades into Apollo \u2014 a lane he wins 59% \u2014 are\
    \ riskier; bait the parry before committing Spirit Strike.\n\n11-26: no direct\
    \ change; Kelvin (Arctic Beam 0.38->0.32, T2 0.6->0.5, +1s cd) and Ivy (-6% HP\
    \ per boon) both trimmed, harder Haunts favour his lifesteal sustain, and heavy\
    \ melee now resolves when immobilised (crate access protected)."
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
