# Task: per-hero analysis (hero batch)

Patch: Minor Update - 11-29-2026 (2026-11-30)

## Systems analysis

{
 "systems_changed": [
  {
   "system": "Jungle economy (Haunts)",
   "change_summary": "Haunts pay more and come back faster: Medium Haunt bounty 71->85 (+20%), growth per minute 1.08%->1.5% (~9.5% more at 30 min), Medium/Hard respawns cut 10-15s, and Haunted Souls secure rate +7%. One full jungle cycle is now the best souls-per-minute source on the map that does not require hero contact.",
   "driving_changes": [
    "Haunts bounty growth per minute increased from 1.08% to 1.5% (~9.5% more souls per haunt when killed at 30 min)",
    "Medium Haunts bounty increased from 71 to 85",
    "Medium Haunts bounty respawn time reduced from 290s to 280s",
    "Hard Haunts bounty respawn time reduced from 335s to 320s",
    "Haunted Souls secure rate increased by 7%"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Farming the jungle is a real income plan again, partially refunding the 11-26 Haunt buff (+30% ability damage, +10% spirit resist) that taxed camp clearers. The +7% secure rate also lowers the cost of a sloppy clear and shrinks the window for enemies to deny Haunted Souls."
  },
  {
   "system": "Crates / breakables",
   "change_summary": "Tough Crates respawn 180s->165s, roughly +9% crate uptime on the 36+4.0/min payout. Small, but it is pure Heavy-Melee-gated income that stacks on top of the richer Haunt cycle.",
   "driving_changes": [
    "Crates: Respawn time reduced from 180s to 165s"
   ],
   "magnitude": "minor",
   "effect_on_play": "Heavy-melee heroes get a slightly denser farm route; the crates are now worth sweeping on the way between camps rather than only when convenient."
  },
  {
   "system": "Objective bounty distribution",
   "change_summary": "The share of objective bounty paid to nearby heroes rose 25%->40%. Income from a Guardian/Walker now concentrates on whoever is actually standing there instead of spreading across the team.",
   "driving_changes": [
    "Objectives nearby bounty split share increased from 25% to 40% (for example a solo player killing a walker gets a bigger share of the bounty now)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Punishes the teammate farming jungle while the team takes a Walker and rewards the player who breaks off to finish structures, especially the solo laner. Expect more contested objective timings and less value in 'team takes objective, carry farms' division of labour."
  },
  {
   "system": "Objectives (Trooper siege damage)",
   "change_summary": "Troopers deal +0% at 10m ramping to +25% to objectives at 30m (Patron excluded). Creep waves now crack Guardians and Walkers on their own.",
   "driving_changes": [
    "Troopers now deal increased damage to objectives after 10m, ramping from +0% at 10m to +25% at 30m (does not apply to the Patron)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Leaving a lane unattended past 10m loses structures without a hero ever touching them; pushing waves is now objective pressure. Secondarily it means a team can chip structures while fighting elsewhere, so the map clock speeds up and defence becomes a standing obligation rather than a decision."
  },
  {
   "system": "Respawn / anti-snowball",
   "change_summary": "The extra respawn time for players above the enemy team's average net worth now ramps from 0% to 20% richer instead of 15% to 30%. Nearly anyone on the winning team now pays the tax, and it hits maximum at a much smaller lead.",
   "driving_changes": [
    "Extra respawn time for players richer than the enemy team's average net worth now ramps from 0% to 20% richer (instead of 15% to 30%, reminder that this doesn't kick in until 10m and ramps up fully by 25m)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "The leading team's carry dying is now expensive almost from the moment they pull ahead, so post-10m deaths punish the team that is winning, not just the one that is far ahead. Trade-focused play while ahead gets riskier; the correction is a straight comeback lever with no new income attached."
  },
  {
   "system": "Mid-Boss",
   "change_summary": "Roar HP threshold and rejuv crystal timer now scale with net worth lead: behind 15% -> roar at 10% HP, 6s timer; ahead 15% -> roar at 60% HP, 9s timer; even stays 30% / 7.5s. The boss fights back harder against the richer team and hands them a longer, more contestable drop.",
   "driving_changes": [
    "Mid-Boss: Roar HP threshold and rejuv crystal drop timer now depend on the net worth lead of the team, ranging from -15% to +15% NW. When behind 15% the roar is at 10% and timer at 6s. When ahead 15% the roar is at 60% and timer at 9s. Still at 30% and 7.5s when teams are even.",
    "Mid-Boss: The HUD health bar now has a marker showing the health at which your team will trigger the roar."
   ],
   "magnitude": "moderate",
   "effect_on_play": "Mid-Boss becomes a comeback objective: the team that is ahead eats an early, disruptive roar and gives the behind team three extra seconds to reach and deny the Rejuv. The HUD marker is pure QoL, but it lets a team time a burst to skip the roar window they see coming."
  },
  {
   "system": "Base gun damage (global, with exclusion list)",
   "change_summary": "Base gun damage +4% for every hero except an 11-name list. That list covers the six carries already excluded from per-boon bullet growth in 11-26 (Haze, Holliday, Venator, Vindicta, Warden, Wraith) plus Vyper, Kelvin, Lady Geist, Abrams and Rat King. This is not a flat buff; it is a relative shift away from the gun/melee lane bullies.",
   "driving_changes": [
    "Base gun damage increased by 4% (except for Haze, Holliday, Venator, Vindicta, Warden, Wraith, Vyper, Kelvin, Lady Geist, Abrams and Rat King)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Lane trading swings toward the casters, tanks and supports who got the 4%: they last-hit and harass better while the 11 excluded heroes trade from a baseline that has now been passed twice. Reading the list as intent, the five new exclusions (Vyper, Kelvin, Lady Geist, Abrams, Rat King) are the heroes Valve judged to be winning the level-1 trade check already."
  },
  {
   "system": "Base health",
   "change_summary": "Flat +25 base health, a token walk-back of the -8% base HP cut from 11-26. Because it is flat and not percentage, it is a level-1 buffer that fades as boons stack.",
   "driving_changes": [
    "Base health increased by 25"
   ],
   "magnitude": "minor",
   "effect_on_play": "Worth roughly 4% of a level-1 HP bar on the lowest-HP heroes and under 2% on a tank, so it mostly buys low-HP casters and flyers one extra hit in the first two waves and does essentially nothing after the lane phase."
  },
  {
   "system": "Matchmaking / ranked access",
   "change_summary": "Ranked hero unlock cost cut 35->30 points. No in-game consequence, only a wider and faster-arriving ranked hero pool.",
   "driving_changes": [
    "Points required to unlock a hero for Ranked reduced from 35 to 30"
   ],
   "magnitude": "minor",
   "effect_on_play": "Slightly more off-pool picks in ranked and less pre-queue friction; expect a marginal dip in average hero mastery for the first week after the patch."
  }
 ],
 "tempo_shift": {
  "direction": "toward_tempo",
  "confidence": 0.55,
  "why": "Soul income is up on every non-combat source (Medium Haunts +20%, growth to 1.5%/min, crates, 40% objective share) and Troopers crack structures on their own after 10m, so games should shorten. But the broadened respawn tax from 0% richer and the Mid-Boss handicap on the leader are deliberate brakes, so this is a faster clock that caps runaway leads rather than a pure snowball patch."
 },
 "archetype_effects": [
  {
   "archetype": "split pusher",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Troopers +0->+25% objective damage after 10m plus the 25%->40% nearby bounty share means soloing a Walker pays the pusher directly instead of spreading it."
  },
  {
   "archetype": "spirit carry",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Medium Haunt bounty 71->85 with faster respawns and 1.5%/min growth is a direct refund of the 11-26 Haunt clear tax on the heroes who one-cycle camps (Seven, McGinnis, Infernus)."
  },
  {
   "archetype": "burst caster",
   "direction": "up",
   "magnitude": "minor",
   "why": "They collect the +4% base gun damage and +25 HP that the 11 excluded heroes do not, improving last-hits and level-1 trades without touching ability damage."
  },
  {
   "archetype": "tank/frontline",
   "direction": "up",
   "magnitude": "minor",
   "why": "Sustain shells clear the richer Haunt cycle without backing, and the 165s crate respawn feeds the heavy-melee heroes who can break them; Baba and Mo & Krill also get the +4% base gun while Abrams is excluded."
  },
  {
   "archetype": "gun carry",
   "direction": "down",
   "magnitude": "minor",
   "why": "Haze, Holliday, Venator, Vindicta and Wraith miss the +4% base gun damage a second patch running while their lane opponents gained it and +25 HP."
  },
  {
   "archetype": "lane bully",
   "direction": "down",
   "magnitude": "minor",
   "why": "The strongest lane bullies sit on the exclusion list (Holliday, Vyper, Wraith, Lady Geist, Abrams), so the patch narrows their trade edge rather than extending it."
  },
  {
   "archetype": "poke/siege",
   "direction": "up",
   "magnitude": "minor",
   "why": "Troopers chipping objectives after 10m lets a poke comp pressure structures from range while the wave does the damage, and Grey Talon is not on the gun-damage exclusion list."
  },
  {
   "archetype": "mobile assassin",
   "direction": "down",
   "magnitude": "minor",
   "why": "The respawn tax now starts at 0% net worth lead, so an assassin who gets early kill gold pays a longer death timer the moment they are above the enemy average."
  },
  {
   "archetype": "late scaler",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "The richer, faster-respawning jungle raises their income curve, but Trooper siege damage and the Mid-Boss handicap shorten the window in which a late build pays off."
  },
  {
   "archetype": "support/healer",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "Kelvin is off the gun-damage list and nothing touches heal output; the 40% nearby objective share only slightly favours supports who are present at structure kills."
  }
 ],
 "intent_read": "Valve is moving soul income out of hero kills and passive lane farm and into the jungle and structures, then taxing the team that converts those souls into a lead. The Mid-Boss handicap and the respawn-timer broadening are explicit comeback brakes on a leader, while the 11-name gun-damage exclusion list reads as a targeted lane-trade correction so the same gun and melee bullies do not compound a second baseline buff."
}

## Item analysis

{"items": [], "notable_item_stories": []}

## Direct hero changes in this patch (grouped by hero; heroes not listed had no direct changes)

Apollo:
  - [neutral] Riposte: Apollo: Riposte - Reduced horizontal distance of the knockback (airtime unchanged)
Baba:
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Light melee now also does spirit damage (26+0.32 spirit scaling, which is 35% of the value of the heavy melee)
  - [rework] Feed The Birds: Baba: Feed The Birds - Can now melee while casting this
Kelvin:
  - [nerf] Kelvin: Move speed reduced from 6.7m to 6.5m
  - [neutral] Arctic Beam: Kelvin: Arctic Beam - DPS now also scales up to max after 2.5s (ramps up from 25% to 100% DPS at 2.5s)
  - [rework] Arctic Beam: Kelvin: Arctic Beam - Move Speed slow and Fire Rate slow now start at 25% of their full value on first hit and ramp up to 100% over 2.5s of beam contact (previously they were bugged and starting out much higher than tooltip described, especially before getting the T1)
Warden:
  - [nerf] Warden: Stamina cooldown increased from 4.5s to 5.25s
  - [nerf] Last Stand: Warden: Last Stand - Range reduced from 12m to 11m
  - [neutral] Last Stand: Warden: Last Stand - DPS reduced from 70 to 65
  - [nerf] Last Stand: Warden: Last Stand - Hero Lifesteal reduced from 90% to 70%
  - [rework] Last Stand: Warden: Last Stand - T2 now also provides +20% Hero Lifesteal
  - [neutral] Last Stand: Warden: Last Stand - T2 DPS reduced from +50 to +40
Wraith:
  - [rework] Card Trick: Wraith: Card Trick - T3 now also increases card generation rate by 8%

## Knowledge base: the heroes in this batch plus their matchup partners (pre-patch)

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
Calico:
  name: Calico
  role: mobile assassin
  archetypes:
  - mobile assassin
  tier: C
  trend: rising
  why: "Melee-spirit assassin whose burst window keeps growing \u2014 Leaping Slash\
    \ hits on contact and T3 is +100 damage / 60% CDR \u2014 and three of her worst\
    \ lanes were directly nerfed in the same patch. Stacked-HP frontlines still cap\
    \ her, and Apollo's Riposte now procs on melee hits to punish her dive."
  core_items:
  - Melee Lifesteal
  - Stalker
  - Spirit Strike
  - Cold Front
  - Spirit Snatch
  - Spirit Shredder Bullets
  - Mystic Vulnerability
  - Improved Spirit
  - Boundless Spirit
  - Arctic Blast
  build_variants:
  - Melee spirit assassin
  - Spirit-shred scaling
  enabled_by:
  - tempo/early-snowball meta
  - off-map soul generation as a 3/4
  - Sprint Boots
  - mobile assassin archetype
  - Leaping Slash T3 +60->+90 damage
  - Ava T3 6->8s dive window
  countered_by:
  - CC/lockdown (Dynamo, Mo & Krill)
  - tank frontline she cannot burst (Abrams, Victor)
  - long-range kiting gun carries (Vyper, Warden)
  - burst vs low HP (Yamato)
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee
    hits (20s cd, longer T2 debuff), giving that lane a counter-tool against her melee-spirit
    dive.

    Minor Update - 11-26-2026 (direct): Leaping Slash hits on contact with the first
    hero instead of after passing them, T3 +90->+100 damage and 50->60% CDR; Witchmail''s
    CDR is no longer wasted while Ava damage-locks her, turning a dead slot into a
    real buy. Lady Geist, Wraith and Paradox all took direct nerfs.

    Halloween 2026 + Gameplay Update (10-30, direct): Leaping Slash T3 +60->+90 damage
    and Ava T3 6->8s sharpen her melee-spirit burst and second pick; the raised non-hero
    comeback gold + tick souls punish a snowball that stalls.'
  builds:
  - name: Melee spirit assassin
    damage: spirit
    core_items:
    - Melee Lifesteal
    - Stalker
    - Spirit Strike
    - Cold Front
    - Spirit Snatch
    popularity: primary
    notes: "Default build \u2014 spirit damage delivered through her melee combo;\
      \ Melee Lifesteal (1.2m) + Spirit Strike let her win the trade, Cold Front and\
      \ Spirit Snatch (both 98%) turn ganks into kills."
  - name: Spirit-shred scaling
    damage: hybrid
    core_items:
    - Spirit Shredder Bullets
    - Mystic Vulnerability
    - Improved Spirit
    - Boundless Spirit
    - Arctic Blast
    popularity: secondary
    notes: Adds on-hit spirit shred plus late spirit scalers to amp the burst; Boundless
      Spirit games post 58.4% WR but land ~28m, too slow when the tempo meta is already
      deciding lanes.
  matchups:
    beats:
    - Bebop
    - Grey Talon
    - Wraith
    - Shiv
    - Drifter
    loses_to:
    - Lady Geist
    - Haze
    - Lash
    - Abrams
    - Venator
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    57%, Grey Talon 56%, Wraith 53%, Shiv 51%, Drifter 50%. Worst: Lady Geist 36%,
    Haze 43%, Lash 44%, Abrams 46%, Venator 47%.'
  confidence: 0.62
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
Lash:
  name: Lash
  role: mobile initiator
  archetypes:
  - mobile assassin
  - initiator
  tier: A
  trend: rising
  why: Highest-pick S-tier initiator whose spirit stomp core is untouched and whose
    Death Slam now lifts enemies cleanly off bridges and ledges instead of snagging;
    Flog also hits Steam Vent campers. Silver and air-drag slows remain the counter.
  core_items:
  - Mystic Burst
  - Extra Charge
  - Quicksilver Reload
  - Bullet Resist Shredder
  - Tankbuster
  - Headshot Booster
  - Recharging Rush
  - Headhunter
  - Sharpshooter
  build_variants:
  - Stomp spirit
  - Gun Lash
  - Bruiser flex
  enabled_by:
  - Ground Strike T3 scaling + per-meter damage buffs
  - Tempo meta (comeback souls gutted, early leads stick)
  - Mobility + CC kit (Grapple, Death Slam, Flog)
  - Extra Charge (near-mandatory spirit T1)
  countered_by:
  - Silver (Weighted Bola grounds/interrupts airborne engage)
  - Air-drag slows (new global slow-vs-air change)
  - 'Zone/anti-dive control: Dynamo, McGinnis, Seven'
  - Flog heal nerf + healing-item trims (Radiant Regeneration, Restorative Locket)
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-26-2026 (direct): Death Slam lifts enemies on surfaces
    like the Patron-base bridge and no longer snags on ledges/signs/cliff edges, Flog
    hits enemies hidden in Steam Vents, and he sees which latches lose line of sight;
    Sharpshooter falloff 20->18% trims the Gun Lash variant and Dispel Magic 45->52s
    hits his flex defensive slot.

    Halloween 2026: Grapple T3 adds +4m jump velocity; Steam Vents now add +150% stamina
    regen, which feeds his dash-and-re-enter pattern. Spirit stomp core untouched.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): districts and Steam Vents extend
    his dive routes beyond three lanes, and hub fights at Bell Tower/Sunken Plaza
    concentrate teams into Ground Strike; objective parries no longer reset.'
  builds:
  - name: Stomp spirit
    damage: spirit
    core_items:
    - Mystic Burst
    - Extra Charge
    - Quicksilver Reload
    - Bullet Resist Shredder
    - Tankbuster
    popularity: primary
    notes: "Ground-Strike spam; the 09-16 T3 scaling/per-meter buffs made this the\
      \ best Lash \u2014 dump the stomp on a grouped team, reset with Grapple."
  - name: Gun Lash
    damage: gun
    core_items:
    - Headshot Booster
    - Recharging Rush
    - Headhunter
    - Sharpshooter
    popularity: secondary
    notes: The old standard (Recharging Rush -> Headhunter); nerfed for him on 09-16
      and called 'killed' by the newest creator, yet still near half of 30-day games.
  - name: Bruiser flex
    damage: hybrid
    core_items:
    - Extra Stamina
    - Stamina Mastery
    - Siphon Bullets
    - Dispel Magic
    popularity: niche
    notes: Stamina plus late Siphon Bullets turn him into a sustained dive bruiser;
      a shared defensive layer over either damage path, not a standalone build.
  matchups:
    beats:
    - Venator
    - Celeste
    - Mo & Krill
    - Shiv
    - Paradox
    loses_to:
    - Lady Geist
    - Nurse Harrow
    - Ivy
    - Abrams
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    58%, Celeste 57%, Mo & Krill 57%, Shiv 57%, Paradox 56%. Worst: Lady Geist 43%,
    Nurse Harrow 47%, Ivy 47%, Abrams 48%, Seven 49%.'
  confidence: 0.6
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
Apollo:
  name: Apollo
  role: lane bully initiator
  archetypes:
  - lane bully
  - initiator
  - tank/frontline
  tier: B
  trend: rising
  why: 'Lane-bully initiator whose Riposte is a melee-trade tool again: it procs on
    melee hits on a 20s cooldown with a longer T2 debuff, so bruisers cannot brawl
    him for free, while it still deflects ability damage and ignores bullets. Flawless
    Advance at 30s and the spirit-damage Pommel Hit keep him a spirit-leaning lane
    bully; gun carries still shoot into Riposte freely.'
  core_items:
  - Extra Regen
  - Mystic Burst
  - Extra Spirit
  - Mystic Expansion
  - Spirit Strike
  - Improved Spirit
  - Spirit Snatch
  - Boundless Spirit
  - Tankbuster
  - Restorative Locket
  - Healbane
  - Dispel Magic
  build_variants:
  - Spirit bruiser
  - Spirit support/utility
  - Cooldown scaling
  enabled_by:
  - economy/tempo patch (09-16)
  - comeback-soul gutting
  - early-Rift resist nerf
  - Riposte procs on melee hits (20s cd, T2 debuff +1.25s) and still deflects ability
    damage; Pommel Hit 100 + 1.5 spirit flat damage scales with the new amp rules
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - gun carries that can now shoot into Riposte freely (no bullet trigger, no disarm)
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-27-2026
  notes: "Minor Update - 11-27-2026 (direct): Riposte now procs on melee hits, cooldown\
    \ 22->20s and T2 debuff +1->+1.25s \u2014 the parry is a lane tool against bruisers\
    \ again; the bullet trigger stays removed.\nMinor Update - 11-26-2026 (direct):\
    \ Riposte no longer triggers off bullets but deflects ability damage; Pommel Hit\
    \ is knockup + 50% slow + 2s stamina lock with 100+1.5 spirit damage, losing disarm\
    \ and melee-resist shred; Flawless Advance 26->30s, Riposte T1 -9s, Disengaging\
    \ Sigil 11s.\nMinor Update - 11-04-2026 (direct): Riposte Pommel Hit adds a disarm,\
    \ T2 +0.6->+0.7s; Itani Lo Sahn T3 +50->+60%; Pummel ends the target's preexisting\
    \ parry (wording unclear). Still an immobilize, not a stun."
  builds:
  - name: Spirit bruiser
    damage: spirit
    core_items:
    - Extra Regen
    - Mystic Burst
    - Extra Spirit
    - Mystic Expansion
    - Spirit Strike
    - Improved Spirit
    - Restorative Locket
    - Spirit Snatch
    - Boundless Spirit
    - Tankbuster
    popularity: primary
    notes: Lane-phase spirit poke into flat spirit burst; Healing Booster is out of
      the shell now that it lost Extra Regen and its +3 flat regen, so Restorative
      Locket carries the sustain instead. Boundless Spirit and Tankbuster are late-game
      luxuries (buy_min 22+), not lane items.
  - name: Spirit support/utility
    damage: spirit
    core_items:
    - Restorative Locket
    - Healbane
    - Dispel Magic
    popularity: secondary
    notes: Team-fight sustain and debuff-clear package that matches the older 'unkillable
      with Locket + Dispel' read; buy when fights are extended or the enemy has debuffs/heal
      to answer.
  - name: Cooldown scaling
    damage: spirit
    core_items:
    - Compress Cooldown
    - Superior Cooldown
    popularity: niche
    notes: Late CDR pivot; these have the best item WRs on the board (Superior Cooldown
      55.6%) but low share, so it is a win-more when games run long.
  matchups:
    beats:
    - Wraith
    - Venator
    - Abrams
    - Paradox
    loses_to:
    - Lady Geist
    - Drifter
    - Holliday
    - Lash
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    55%, Venator 54%, Abrams 51%, Paradox 50%. Worst: Lady Geist 43%, Drifter 43%,
    Holliday 43%, Lash 46%, Haze 47%.'
  confidence: 0.6
  released_on: null
  provisional: false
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


## Win/pick-rate snapshot (last 14 days before this patch, ranked matches, high-rank filter)

hero | WR% | PR% | matches
Graves | 57.3 | 42.4 | 1228706
Paige | 56.3 | 29.2 | 847927
Kelvin | 55.8 | 18.5 | 536159
Lady Geist | 55.8 | 40.5 | 1175509
Baba | 55.5 | 11.9 | 343746
Seven | 55.5 | 35.1 | 1018641
Rat King | 54.6 | 37.6 | 1089188
Haze | 54.1 | 43.8 | 1270748
Victor | 53.3 | 30.8 | 893336
Deadman Danny | 53.2 | 21.5 | 623905
Ivy | 51.6 | 22.5 | 652707
Nurse Harrow | 51.5 | 23.3 | 675978
Abrams | 51.5 | 34.6 | 1002459
Warden | 51.5 | 18.7 | 543622
Lash | 51.4 | 34.1 | 988771
Dynamo | 51.3 | 26.6 | 771818
McGinnis | 50.3 | 15.5 | 449523
Drifter | 50.2 | 42.6 | 1234879
Apollo | 49.6 | 30.2 | 875278
Vindicta | 49.4 | 28.9 | 837077
Wraith | 49.1 | 32.3 | 937089
Billy | 48.9 | 39.4 | 1144078
Holliday | 48.9 | 24.9 | 721317
Infernus | 48.6 | 34.8 | 1008707
Bebop | 48.3 | 41.6 | 1208092
Mo & Krill | 48.3 | 15.5 | 450148
Grey Talon | 48.1 | 19.1 | 554305
Calico | 48.1 | 16.7 | 483177
Solomon | 48.0 | 12.3 | 356703
Violet | 47.6 | 18.5 | 535863
Celeste | 47.6 | 30.9 | 897112
Yamato | 47.2 | 25.6 | 743946
Paradox | 46.9 | 34.0 | 986102
Vyper | 46.5 | 14.8 | 428821
Silver | 46.4 | 30.4 | 882880
The Doorman | 46.0 | 19.3 | 558599
Rem | 45.6 | 30.6 | 888731
Shiv | 45.6 | 34.0 | 987002
Viscous | 45.6 | 14.4 | 418691
Venator | 45.6 | 41.1 | 1191803
Sinclair | 45.4 | 12.6 | 366473
Mina | 44.9 | 37.2 | 1079892
Pocket | 44.3 | 19.8 | 574145
Mirage | 43.1 | 11.9 | 343945

## Heroes to analyze in this call

Infernus, Seven, Vindicta, Lady Geist, Abrams, Wraith, McGinnis, Paradox, Dynamo, Kelvin, Haze, Holliday

## What to do

Produce an entry for **each hero listed above, and only those heroes**. For each hero combine:

- direct changes (kit, stats, talents) and their magnitude relative to how the hero is actually played (a nerf to an ability nobody maxes is minor);
- indirect effects from the item analysis (core items buffed/nerfed, build paths changed) and from the systems analysis (archetype up/down, tempo shift);
- the prior state: tier, trend, win rate. A hero at 54%+ win rate absorbing a moderate nerf is likely still strong; a hero at 47% taking the same nerf drops out.
- **cross-hero effects**: changes to *other* heroes matter. If a hero who counters this one (see `matchups.loses_to`, `countered_by`) got stronger or gained a tool that specifically punishes this hero (anti-air, anti-heal, silence, grounding), that is an indirect nerf; if a counter got weaker, an indirect buff. Name the other hero and the mechanic.
- **builds, not just kits**: judge a change against the hero's actual `builds` (gun vs spirit, primary vs niche). A nerf to an item only the niche build buys is minor; a nerf to the primary build's core item is not.
- **map and objectives**: for content/map updates, judge how the kit interacts with the new soul sources and fight locations (camp clear speed and AoE vs grouped Haunts, heavy melee for Tough Crates, mobility between districts, verticality for Bell Tower, stamina for Sunken Plaza, sustain vs harder camps, invisibility/vision for Steam Vents, split-push vs more spread-out objectives).

`matchups` and `matchup_notes` are measured. Quote a matchup win rate only if it appears there, and never say a hero loses a matchup that is not in `loses_to`. Write for players: say "loses to", not "listed loss".

New heroes listed under direct changes but absent from the knowledge base: include them with `tier_before` "?", `in_notes` true, low `confidence`, and say the read is provisional.

## Reader corrections (authoritative)

# Reader corrections

Human-authored facts and judgments that override model output. Injected verbatim into
the KB enrichment and the per-hero analysis stage. Keep entries short; date them.

## 2026-09-19

- Infernus: not a pure gun hero. Roughly 50/50 between a gun build (burn synergy) and
  "Dashfernus", a full-spirit dash/mobility build. Both are mainstream, not niche.
- Vindicta: S tier is doubtful. Flyers got hurt this patch: Silver's Weighted Bola now
  grounds/interrupts flyers, and slows now affect air drag. Cross-hero effects like this
  (a buffed anti-air tool on a strong hero) must count against flyers.
- Calico: likely benefits from the tempo meta; re-evaluate upward.
- Haze: rated too high. The Fixation buff is good but T4 gun items are still weak, so
  gun carries that depend on them do not scale as the tier suggests. Compare against
  Venator, who is probably the better pick in that slot.
- General: reason about builds (which items, gun vs spirit, and how popular each build
  actually is) and about how heroes affect each other given who is strong right now,
  not just about a hero's own numbers.

## 2026-09-23

- Haze: not inherently a side-lane farming gun carry. That is how she is played in the
  current patch, but historically she often plays as a roamer/ganker (Smoke Bomb picks,
  Fixation on isolated targets). Her playstyle swings with balance and meta, so frame the
  farm-carry role as meta-dependent, not as her identity.
- Counter items: note the main counter items per archetype where relevant (e.g. Plated
  Armor vs gun carries, Phantom Strike vs flyers/mobile heroes), but remember counters
  have counters (e.g. Armor Piercing Rounds vs Plated Armor). Mention the key ones; do
  not try to list every counter item for every hero.

## 2026-11-03

- The Broker is gone from the game. It was a limited-time feature of City Never Sleeps.
  Never mention it, its 30-minute spawn or its shop as a current mechanic. Corrupted
  items came from the Broker and no longer exist, so never suggest them.
- Apollo (10-30): Riposte's Pommel Hit went from a stun to an immobilize and parry
  disable. That is a rework and a real loss, since it can no longer interrupt channels.
- General: crowd control changing type is never a plain buff, even when its duration rises.

## 2026-11-04

- Steam Vents still grant invisibility. Halloween only added +150% stamina regen on top.
  Never say they lost invisibility.
- General: an added effect is not a replacement. Say something was removed only when the
  notes say so.
- Lines under a "Street Brawl" header apply only to that mode. Never present them as
  main-game changes.
- Tiers come from measured match data, not from the notes. A heavily nerfed hero can still
  be the strongest hero: Baba took big nerfs on 10-30 and still has the top win rate.

## 2026-11-05: Minor Update 11-04 fact-check

- Apollo's Riposte stopped interrupting channels on 10-30. The 11-04 notes do not touch channels.
- Measured counter data, 30 days at Ascendant and up: Holliday, Ivy, Yamato and Vyper all win their Mo & Krill matchup. Billy loses to Mo & Krill.
- Healbane's 72% is its 4-stack value, not a cap.
- Sand Blast T2 going to -28% is a small buff on both axes. The parser's direction tag is a guess, not a note from Valve.
- Celeste's Radiant Daggers range bonus moved to T2, so 30m is still reachable with that upgrade.


## Creator sources published after this patch (optional corroboration; the notes, KB and snapshot remain primary — if a source contradicts them, say so and keep your own read)

(none)

For heroes with nothing relevant (no direct changes, no affected core items, archetype neutral) set direction "neutral", magnitude "none", and keep reasons empty. Do not pad.

`tier_after` is your call on the post-patch tier (S/A/B/C/D); keep `tier_before` from the KB (use "?" if unknown). Only move a tier when the reasons justify it. `confidence` reflects how sure you are about the direction, 0-1.

`verdict` answers one question for every hero: should someone who plays this hero keep playing them after this patch?

- `keep`: still a good pick; direct + indirect effects are neutral or positive, or negative but minor relative to the hero's standing.
- `watch`: real change in either direction whose size is uncertain; play but adapt (usually a build or timing change).
- `bench`: the hero lost what made them good (core build gutted, archetype hard-countered by a systems change, major kit nerf on a hero that was not over-performing).

## Change rows

`rows` is a list of scannable one-line changes for a phone screen. Give rows for **every hero with direct changes**; leave it empty for heroes without.

- `label`: 1-3 plain words naming what changed ("Channel time", "T3", "New interrupts", "Teamplay").
- Prefer `old` + `new` when the note gives before/after values; otherwise `text` of at most 8 words. Never both.
- `effect`: judged for the player of this hero: "good", "bad", or "neutral". A longer channel time is bad.
- `ability`: the exact ability name when the change applies to one.
- Merge lines that say the same thing. Keep every gameplay-relevant change. Never add anything not in the notes; every number in a row must come from the notes verbatim.

Example (Mirage's Traveler):

```json
{"label": "Channel time", "old": "2s", "new": "3s", "effect": "bad", "ability": "Traveler"}
{"label": "T3", "old": "-90s cooldown", "new": "Damage can't interrupt it", "effect": "good", "ability": "Traveler"}
{"label": "Base ability", "text": "Now includes a barrier (no scaling)", "effect": "good", "ability": "Traveler"}
```

## Reporting what the notes did

`change_kind` and `change_size` describe **only the hero's own note lines**, never items, systems or the meta. Those belong in `direction`, `indirect_reasons`, `tier_after` and `verdict`.

- `buff`: the lines clearly make the hero stronger. `nerf`: clearly weaker. `none`: no direct lines.
- `rework`: an ability works differently, not just with different numbers. Crowd control changing type, a talent swapped for a different effect, or a new or removed mechanic is a rework even when numbers around it improve.
- `adjusted`: trade-offs that roughly cancel, or only bug fixes.

Judge mechanical changes by what the ability **can no longer do**. A stun becoming an immobilize loses the stun's ability to interrupt channels, so that row is `bad` and it leads the `one_liner`, however good the longer duration looks. Never call a hero buffed while a core mechanic was taken away.

The `one_liner` leads with the biggest direct change. Any claim from items or systems names its cause. Do not state facts absent from the notes, the knowledge base or the corrections. A bug fix is `neutral` and labelled as a fix unless it clearly helps or hurts.

## Output schema

{
  "heroes": [
    {
      "hero": "hero name exactly as in the knowledge base",
      "in_notes": true,
      "direction": "up|down|neutral",
      "magnitude": "none|minor|moderate|major",
      "confidence": 0.0,
      "direct_reasons": ["1 short sentence per driving change, name the stat"],
      "indirect_reasons": ["1 short sentence per item/system driver, name the item or system"],
      "build_changes": ["concrete build advice: swap X for Y, delay Z, new core W; empty if none"],
      "tier_before": "S|A|B|C|D|?",
      "tier_after": "S|A|B|C|D",
      "one_liner": "<= 20 words a player would actually say about this hero after the patch",
      "verdict": "keep|watch|bench",
      "change_kind": "buff|nerf|rework|adjusted|none",
      "change_size": "none|minor|moderate|major",
      "rows": [{"label": "1-3 words", "old": "before", "new": "after", "effect": "good|bad|neutral", "ability": "optional exact name"}]
    }
  ]
}
