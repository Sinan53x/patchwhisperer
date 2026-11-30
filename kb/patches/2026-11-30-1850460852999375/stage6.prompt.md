# Task: update the knowledge base after this patch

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

## Hero analysis (movers only)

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
  "hero": "Vindicta",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Completely untouched \u2014 no note lines, no item movement, no archetype shift, so she neither gains nor loses ground here.",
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
  "hero": "Grey Talon",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.3,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Nothing in this patch touches the max-range poke game; still the same C-tier lane bully.",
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
 },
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
  "hero": "Vyper",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing in 11-30 touches her \u2014 still a curve-dependent Close Quarters carry with the same exclusion problem.",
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
  "hero": "Paige",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No changes at all this patch \u2014 she stays the default lane-winning support at 56%.",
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
  "hero": "Rem",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing in 11-30 for him \u2014 still the heal-slot understudy behind the S-tier supports.",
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
 },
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
 },
 {
  "hero": "Nurse Harrow",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched: the Mid-Boss and Rift changes do not reach her mag-dump support line.",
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
Last patch: Minor Update - 11-29-2026 (2026-11-30)

## Thesis
Souls have moved out of hero contact and into PvE and structures: a richer, faster Haunt cycle plus trooper siege damage make farming and pushing the reliable income, and the hero who solos a structure now keeps 40% of the bounty. Two brakes cap conversion — a respawn tax that starts at 0% net-worth lead, and a Mid-Boss that handicaps whoever is ahead. Fights still reward the opener, but the map clock now decides who is rich enough to take them.

## Economy and systems
- Jungle: Medium Haunt bounty 71->85 with 1.5%/min growth and respawns 290->280s — a one-cycle camp route is the best per-minute income on the map again.
- Objectives: nearby bounty share 25%->40% pays the finisher, not the group; Guardian +10%, Walker +5%.
- Trooper siege: waves deal +0% to structures at 10m, ramping to +25% at 30m — an unattended lane bleeds structures with no hero present.
- Respawn: extra timer ramps 0-20% (was 15-30%) against enemy average net worth, so nearly anyone on the winning team pays; 38s base at 20m.
- Comeback: non-hero comeback capped 30%, tick souls to the two lowest-econ players, deficit-scaled secure up to 50% faster, comeback souls ~5% lower, first kill 125->175; Unstable Rift trailing max at a 20% deficit.
- Mid-Boss: 12500 +250/min HP; when a team is ahead 15% the roar triggers at 60% HP and the rejuv crystal runs 9s instead of 7.5s — a denial window, not a win-more.
- Soul Bag must be last-hit; Rejuvenator bounty splits evenly. Damage amps/penalties apply to weapon, melee and spirit damage including flat item and ability damage, stacking diminishingly.
- Health/damage: +25 base HP this patch on top of the -8% into boons; per-boon bullet damage +5% except Haze, Holliday, Venator, Vindicta, Warden, Wraith; base gun +4% for every hero except those six plus Vyper, Kelvin, Lady Geist, Abrams, Rat King.
- Anti-burst/anti-CC: Cheat Death 105s, Dispel Magic 52s. Global slows -20%, air drag 0.5. Troopers hit heroes 10% harder; Healing Snacks 120s.

## Map
Lanes renamed; four districts plus off-lane corridors. All neutrals are one of nine Haunt types that group and chase — +30% ability damage, +5% bullet and +10% spirit resist, so one-cycle clears cost real HP. Tough Crates (Heavy Melee only) respawn every 165s and drop 36+4.0/min, still ~12% below the old rate until ~25 min. Orb drop 42m with 7% smaller ground pickup range. Barrel Mimics, Sinner's Sacrifice variants, Buff Containers rolling permanent Move Speed, Bullet/Spirit Resist (0.5/1/1.5%) and ability range. Steam Vents keep invisibility and +150% stamina regen. Hubs: Sunken Plaza (~5-8 min, stamina strip) and Bell Tower (8+, ~280 souls, one rope, three vaults, map-wide bell). Green lane holds a roof/tree above the bridge; Arch Mother's side owns Sunken Plaza plus the theater.

## Archetype standing
- AoE one-cycle camp clearers: up — the 11-26 Haunt tax is refunded by 71->85 and faster respawns (Seven, McGinnis, Infernus, Celeste, Violet, Deadman Danny).
- Split pushers/objective solos: up — trooper siege plus the 40% nearby share pays the hero who finishes alone (Mirage, Graves, Silver).
- Gun carries off the exclusion list: up modestly (+4% base gun, +25 HP); the 11 excluded lose relative lane trades (Haze, Vyper, Venator, Wraith, Warden, Vindicta, Holliday, Kelvin, Lady Geist, Abrams, Rat King).
- Sustain frontline/bruisers: up — richer camps clearable at full HP (Abrams, Victor, Drifter, Baba).
- Burst casters/assassins: stable — amps still hit flat ability damage, but the 0% respawn-tax floor makes early banked kill gold costlier (Celeste, Sinclair, Mina).
- Roamers/pick assassins: down slightly — dying while ahead now costs more (Holliday, Vyper, Yamato, Deadman Danny).
- Healers: stable — percent-max-HP heals gain value as camps get harder (Kelvin, Rem, Ivy).
- Late scalers: mixed — richer farm, but trooper pressure shortens the clock (Pocket, Mirage, Sinclair).

## Watchlist
- Seven's win and pick rate — the cleanest read on whether the jungle refund is real.
- Whether Mirage and Graves climb; that confirms trooper siege plus the 40% share as a genuine win condition.
- Warden after Last Stand lifesteal 90->70%, range 12->11m and 5.25s stamina cooldown — does T2 move to the front of the talent order?
- Lane win rates for the 11 gun-excluded heroes versus the rest — tests the targeted-nerf read on +4% base gun.
- Mid-Boss contest and Rejuv denial rates — is the 60% roar threshold being exploited?
- Graves snapshot 57.5% WR still conflicts with the KB's 48.5% / 21% — recheck.

## Recent history
- Minor Update - 11-29-2026: Haunts 71->85 with faster respawns, nearby objective share 25->40%, trooper siege damage after 10m, respawn tax moved to 0-20%, net-worth-scaled Mid-Boss, base gun +4% with an 11-hero exclusion list; Warden and Kelvin nerfed.
- Minor Update - 11-27-2026: hero-only — Baba's Threadsap ~50% stronger and Granny Long Legs scaling 0.6->0.9, Apollo's Riposte procs on melee hits.
- Minor Update - 11-26-2026: damage amps apply to all damage types, base HP -8% into boons with six gun carries excluded from per-boon growth, Haunts 30% harder, Cheat Death and Dispel Magic cooldowns up.
- Minor Update - 11-04-2026: hero-kit cleanup only — Baba, Celeste and Deadman Danny trimmed, Rat King, Apollo and Mo & Krill fed, Healbane's stacking curve cut.
- Halloween 2026 + Gameplay Update (2026-10-30): comeback levers, Haunt bounty/growth and HP/damage +10%, Steam Vents add +150% stamina regen, ~30 item moves.

## Current item entries (changed items only; may be empty for items not yet in the KB)

(none)

## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: Minor Update - 11-30-2026 (2026-11-30)`
   - `## Thesis` — 2-4 sentences: how games are won right now (tempo vs scaling, fight shape, what archetypes carry).
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "Minor Update - 11-30-2026: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
