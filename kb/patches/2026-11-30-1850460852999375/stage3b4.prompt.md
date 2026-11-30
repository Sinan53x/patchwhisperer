# Task: per-hero analysis (hero batch)

Patch: Minor Update - 11-30-2026 (2026-11-30)

## Systems analysis

{
 "systems_changed": [
  {
   "system": "Objectives — Mid-Boss / Rejuvenator",
   "change_summary": "The Rejuvenator crystal now drops on a fixed 6.5s timer regardless of the killing team's net-worth lead, replacing a lead-scaled timer that stretched to 9s when a team was ahead 15%. How much time sits between the Mid-Boss kill and the buff going live no longer reads the gold graph at all.",
   "driving_changes": [
    "Mid-Boss: Rejuvenator crystal drop time no longer depends on the net worth lead of the team that killed the Mid-Boss",
    "Mid-Boss: Rejuvenator crystal drop time reduced from 7.5s to 6.5s"
   ],
   "magnitude": "moderate",
   "effect_on_play": "The late-November design used crystal timing as a soft brake on the leader — the ahead team waited longer and gave the trailing team a collapse window. That brake is gone and the window is one second tighter, so the team that stages the pit first converts faster and the enemy has less time to arrive; Mid-Boss becomes a commitment/vision check rather than a rubber band."
  },
  {
   "system": "Comeback — Unstable Rift",
   "change_summary": "The trailing team no longer gets bonus resists during an Unstable Rift contest. The Rift keeps its deficit-scaled soul value and faster secure, but the defensive combat lever that let a behind team actually win the fight for it is removed.",
   "driving_changes": [
    "Unstable Rift: The trailing team no longer gains resists"
   ],
   "magnitude": "minor",
   "effect_on_play": "A team that is behind can still be paid more for an Unstable Rift, but it can no longer brawl even at the objective while behind — it must win the fight on positioning or numbers, or concede. Contested Rifts now resolve toward the stronger team more often, so the Rift's comeback value drops from 'flip the fight' to 'get paid if you survive the fight'."
  }
 ],
 "tempo_shift": {
  "direction": "toward_tempo",
  "confidence": 0.65,
  "why": "Both changes delete levers that helped the trailing side at objectives: the lead-scaled crystal delay and the Rift resists. The remaining comeback pressure sits almost entirely on souls (0-20% respawn tax, deficit-scaled secure, tick souls to the two lowest-econ players), while objective conversion — the thing that actually ends games — got faster and symmetric. Small numbers, but they are reworks, not tuning."
 },
 "archetype_effects": [
  {
   "archetype": "initiator",
   "direction": "up",
   "magnitude": "minor",
   "why": "A fixed, 1s-faster Rejuvenator drop (7.5->6.5s, no lead penalty) rewards the team that sets up and starts the Mid-Boss pit, with less reaction time for a collapsing enemy."
  },
  {
   "archetype": "tank/frontline",
   "direction": "up",
   "magnitude": "minor",
   "why": "Pit fights are front-loaded and the shorter, deterministic crystal window favours the side that has already committed bodies to the Mid-Boss rather than the side rotating in late."
  },
  {
   "archetype": "late scaler",
   "direction": "down",
   "magnitude": "minor",
   "why": "Two stalling tools are gone — trailing-team Rift resists and the lead-extended crystal delay — so an ahead team's Mid-Boss now converts into a push window with fewer ways for a scaling comp to buy time."
  },
  {
   "archetype": "mobile assassin",
   "direction": "down",
   "magnitude": "minor",
   "why": "Shorter Mid-Boss conversion plus no Rift resists on defence shrink the trailing team's contest playbook, which is where roamers traditionally steal objectives and picks off isolated crystal carriers."
  }
 ],
 "intent_read": "Valve is trimming the comeback layer it stacked in late November. The lead-scaled crystal and the Rift resists both made objective fights feel mushy and gave the trailing team value for merely arriving; flattening the crystal to a fast, symmetric 6.5s and stripping the Rift resists turns objectives back into a commitment check and moves the entire comeback burden onto souls, where it is legible and skill-gated."
}

## Item analysis

{"items": [], "notable_item_stories": []}

## Direct hero changes in this patch (grouped by hero; heroes not listed had no direct changes)



## Knowledge base: the heroes in this batch plus their matchup partners (pre-patch)

Vindicta:
  name: Vindicta
  role: poke/siege carry
  archetypes:
  - poke/siege
  - gun carry
  tier: B
  trend: falling
  why: "Max-range poke carry squeezed twice by carry-scaling exclusions \u2014 no\
    \ share of this patch's +4% base gun on top of the 11-26 per-boon bullet trim\
    \ \u2014 while Sharpshooter falloff +18% and the 42m orb keep her edge damage\
    \ and safe farm short. Trooper siege damage after 10m also pressures structures\
    \ she used to chip from range; the gun core is intact, so she is a weaker version\
    \ of the same hero."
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
  notes: 'Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun damage
    a second patch running while lane opponents gained it and +25 HP; troopers now
    deal up to +25% to objectives after 10m, eroding her ranged structure chip.

    Minor Update - 11-26-2026 (indirect): Sharpshooter falloff +20->+18%, orb drop
    45->42m with 7% less pickup range, exclusion from the +5% per-boon bullet growth,
    and a cheaper Cheat Death for everyone else.

    Halloween 2026 + Gameplay Update (10-30, indirect): High-Velocity Rounds velocity
    60->45% removes the max-range guarantee her gun core buys first and air drag 0.35->0.5
    taxes every airborne exit.'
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
  trend: stable
  why: "Regen frontline whose Essence Bomb is a follow-up rather than an opener after\
    \ the 11-26 cuts, so the Extra Regen/Mystic Regeneration shell and Soul Exchange\
    \ carry the kit. The richer, faster Haunt cycle suits a sustain shell that clears\
    \ camps without backing off, but she is now on the +4% base-gun exclusion list\
    \ \u2014 a relative loss on the gun-bruiser line, not the Soul Exchange one."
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
  notes: "Minor Update - 11-29-2026 (indirect): richer, faster Haunt cycle feeds her\
    \ sustain clear, but she joins the +4% base-gun exclusion list while her lane\
    \ opponents gain it.\nMinor Update - 11-27-2026 (indirect): Baba (near-even 50%\
    \ lane) got Threadsap 12->18 and Granny Long Legs 0.6->0.9 spirit scaling; Apollo,\
    \ whom she beats 63%, took small Riposte buffs.\nMinor Update - 11-26-2026 (direct):\
    \ Essence Bomb 90->85 damage, 1.35->1.3 scaling, arm time 0.65->0.8s, self damage\
    \ 30->50% and T2 +50->+45 \u2014 the bomb is a follow-up, not an opener; Mystic\
    \ Reverb no longer launders Spellbreaker, so Tankbuster is the post-20m slot."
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
  why: "Melee tank who owns the routes ranged kits cannot contest \u2014 Tough Crates\
    \ and Barrel Mimics \u2014 and now gets them on a 165s respawn while the richer\
    \ Haunt cycle pays his Siphon sustain clear. He is on the +4% base-gun exclusion\
    \ list, so his damage relative to gun heroes slips, and Hunter's Aura's LOS gate\
    \ plus Apollo's melee-proc Riposte still cost him a window on the engage."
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
  notes: 'Minor Update - 11-29-2026 (indirect): crates 180->165s densify the heavy-melee
    crate route only melee tanks can sweep, and the richer Haunt cycle feeds his Siphon
    clear; he is excluded from the +4% base gun.

    Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee hits
    (20s cd, longer T2 debuff), so his brawl into a lane Apollo already wins 51% costs
    more.

    Halloween 2026 + Gameplay Update (10-30, direct): base gun damage +5% and Siphon
    Life T3 +18->+22 DPS; the Shoulder Charge fix removes his free hold on enemies
    who never hit a wall and Hunter''s Aura is now LOS-gated.'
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
Bebop:
  name: Bebop
  role: hook initiator
  archetypes:
  - initiator
  - burst caster
  tier: C
  trend: stable
  why: 'Single-target hook initiator who now wins the level-1 trade for free (+4%
    base gun, not on the exclusion list) and whose Kelvin lane got softer with the
    move-speed and Arctic Beam changes. His real problems are untouched: souls sit
    in spread corridors, Steam Vents hand hooked targets a disengage, and the hook
    combo still procs Light Melee value.'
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
  notes: 'Minor Update - 11-29-2026 (indirect): not on the 11-hero exclusion list,
    so the +4% base gun is a free lane-trade and gun-build gain, and Kelvin (47%,
    one of his worst lanes) lost 0.2m move speed plus Arctic Beam''s slow starting
    at 25% and ramping over 2.5s; the hook''s spirit procs still pay Light Melee value
    and spread-corridor farm is untouched.

    Minor Update - 11-26-2026 (direct): Grapple Arm counts as Light Melee for Spirit
    Strike/Spirit Snatch/Melee Lifesteal/Lifestrike instead of full Heavy Melee value,
    thinning the hook combo''s item damage; orb drop 45m->42m and 7% smaller pickup
    range push laners into hook range, a partial offset.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give every hooked
    target a free disengage he cannot chase, and a spread corridor farm offers a single-target
    hook nothing to punish.'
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
  trend: stable
  why: 'Best peel in the game plus a 53.7% support win rate, and the +4% base gun
    lands squarely on her Monster Rounds/Titanic/Tesla core while +25 base HP partly
    refunds the health-per-boon cut. The Seven lane (46%) got worse, not better: the
    Haunt payout 71->85 funds his one-cycle clear.'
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
  notes: "Minor Update - 11-29-2026 (indirect): +4% base gun (she is not excluded)\
    \ lands on her primary Gun Ivy core and +25 base HP partly refunds the 11-26 health-per-boon\
    \ cut; the counterweight is Seven \u2014 her 46% lane and the patch's biggest\
    \ jungle winner \u2014 taking the same gun buff.\nMinor Update - 11-26-2026 (direct):\
    \ Health per boon -6% on top of the global base-HP shift; Stone Form's -25s cooldown\
    \ moves T2->T3 while the +0.75s stun moves to T2 and T3 spirit scaling drops 1.5->1.2;\
    \ Air Drop's 300 barrier moves T1->T2. Witchmail's CDR no longer wasted while\
    \ Air Drop damage-locks her; Capacitor shock 43->37 hits her late gun slot.\n\
    Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72% and 2-stack\
    \ 57.8%->54.7% partially reverse the 10-30 tether-heal crush; one Healbane on\
    \ the team is now the right amount. Mo & Krill's Scorn/Burrow buffs make his displacement\
    \ harder to heal through."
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
Silver:
  name: Silver
  role: gun tank carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: D
  trend: rising
  why: 'Front-line gun tank who now wins the level-1 trade outright: she takes the
    full +4% base gun while four of her five listed losing lanes (Lady Geist, Holliday,
    Haze, Abrams) sit on the exclusion list, and 165s crate respawns feed her heavy-melee
    sustain route. She still loses the attrition lane to Lady Geist and folds to anti-heal
    stacking.'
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
  - base gun +4% applies to her while four listed losing lanes (Lady Geist, Holliday,
    Haze, Abrams) are excluded
  - Tough Crate respawn 180->165s on her Melee Lifesteal route
  countered_by:
  - CC/debuff spam (Mo & Krill, Bebop, Paradox, The Doorman)
  - kiting and slows
  - anti-heal stacking (Decay -55%, Toxic Bullets 40%, Healbane) vs her Melee Lifesteal/Restorative
    Shot sustain
  - anti-tank bruisers (Shiv) and enemy Tankbuster buyers
  - Hunter's Aura no longer shreds through walls; Spirit Shielding 18->15%
  - matches up badly vs Lash and Drifter
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-29 Minor: no direct change; not on the base gun exclusion list so she\
    \ takes the full +4% while Lady Geist, Holliday, Haze and Abrams gain nothing,\
    \ crate respawn 180->165s raises Tough Crate uptime on her heavy-melee route,\
    \ and nearby objective share 25->40% pays the body on the structure. D -> C, trend\
    \ held rising.\nMinor Update - 11-27-2026 (indirect): Apollo's Riposte now procs\
    \ on melee hits (20s cd, longer T2 debuff), making Silver's heavy-melee trades\
    \ into him riskier.\n11-26 Minor: fix-driven up. Lycan Claws and Go For The Throat\
    \ now hit invisible enemies, Tail Whack hits targets in Steam Vents, Boot Kick\
    \ resumes after Kinetic Carbine. She is not on the excluded gun-carry list, so\
    \ she gets the +5% bullet damage growth per boon, and three listed losing lanes\
    \ (Lady Geist, Holliday, Mina) took direct nerfs \u2014 held D, trend stable ->\
    \ rising."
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
  notes: "11-29 Minor: no direct change; Medium Haunt 71->85 with 1.5%/min growth\
    \ and faster respawns raise her AoE spirit clear income, crate respawn 180->165s\
    \ supports the heavy-melee crate route she opens without a gun build, and nearby\
    \ objective share 25->40% pays the Bell Tower/Sunken Plaza zone fights she wants.\
    \ Baba's new light-melee spirit damage strengthens a listed frontline loss (41%).\
    \ Held C/stable.\n11-27 Minor: no direct change; Baba's Threadsap 12->18 and Granny\
    \ Long Legs 0.6->0.9 scaling strengthen a listed frontline loss (41% vs Baba),\
    \ the only cross-hero pressure on her \u2014 held D, trend stable.\n11-04 Minor:\
    \ no direct change; Healbane's stacked heal-cut ceiling 82.2->72% is the one item-side\
    \ relief for her Radiant Regeneration/Mystic Regeneration/Healing Booster stack,\
    \ while Baba's resist/melee cuts soften a listed loss and Rat King's buffs worsen\
    \ another \u2014 held B, trend falling -> stable."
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
  trend: stable
  why: Marksman-healer pinned to the Titanic Magazine mag-dump by -30% bullet velocity,
    and that close-range build is exactly where the +4% base gun and +25 HP land;
    Vindicta and Holliday, two of her four listed losses, sit on the exclusion list.
    Still 0 base regen on a 730-HP frame with no dash.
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
  notes: "11-29 Minor: no direct change; not on the exclusion list so she takes the\
    \ full +4% base gun on her mag-dump primary while Vindicta and Holliday gain nothing,\
    \ and +25 base HP is a real buffer on a 0-regen 730-HP frame. The -30% bullet\
    \ velocity from 11-26 is unchanged. A held, trend falling -> stable.\n11-26 Minor:\
    \ bullet velocity -30% with steeper long-range falloff and Leech Therapy projectile\
    \ speed -15%; Healing Needles no longer grants a Spellslinger/Radiant Regeneration\
    \ charge. She is not on the excluded list, so she keeps the +5% bullet damage\
    \ growth per boon, and health snacks 180->120s blunt the lane tax \u2014 A ->\
    \ B, trend stable -> falling.\n11-04 Minor: B held. Bullet damage +8%, Lurking\
    \ Terrors fear buildup 2->1.75s and vertical angle 50->65% \u2014 faster, wider\
    \ lockdown steadies a falling A-tier; single-source anti-heal still answers her\
    \ healing-based sustain."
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
Graves | 57.3 | 42.3 | 1239376
Paige | 56.3 | 29.2 | 855817
Lady Geist | 55.7 | 40.0 | 1172913
Kelvin | 55.7 | 18.4 | 539386
Seven | 55.5 | 35.1 | 1029605
Baba | 55.4 | 11.7 | 341705
Rat King | 54.6 | 37.6 | 1103080
Haze | 54.2 | 43.8 | 1283975
Victor | 53.2 | 30.7 | 901120
Deadman Danny | 53.2 | 21.4 | 627583
Warden | 51.6 | 19.2 | 563787
Ivy | 51.6 | 22.4 | 656105
Nurse Harrow | 51.5 | 23.2 | 680448
Abrams | 51.5 | 34.6 | 1014192
Lash | 51.4 | 34.2 | 1001311
Dynamo | 51.3 | 26.6 | 779900
McGinnis | 50.3 | 15.5 | 455511
Drifter | 50.3 | 42.6 | 1249932
Apollo | 49.6 | 30.0 | 879218
Vindicta | 49.4 | 28.9 | 845919
Wraith | 49.0 | 31.8 | 933124
Billy | 48.9 | 39.5 | 1156757
Holliday | 48.8 | 24.8 | 727021
Infernus | 48.6 | 34.8 | 1020675
Bebop | 48.4 | 41.7 | 1223336
Mo & Krill | 48.4 | 15.6 | 455969
Grey Talon | 48.1 | 19.1 | 559445
Calico | 48.1 | 16.8 | 492701
Solomon | 48.0 | 12.3 | 361452
Violet | 47.8 | 18.5 | 542329
Celeste | 47.6 | 31.1 | 910169
Yamato | 47.2 | 25.7 | 752690
Paradox | 46.9 | 33.8 | 990227
Vyper | 46.5 | 14.9 | 435332
Silver | 46.5 | 30.5 | 894588
The Doorman | 46.0 | 19.3 | 565936
Shiv | 45.7 | 34.4 | 1007062
Rem | 45.7 | 30.7 | 899957
Viscous | 45.6 | 14.5 | 423960
Venator | 45.6 | 41.2 | 1206892
Sinclair | 45.5 | 12.7 | 373540
Mina | 44.9 | 37.1 | 1087275
Pocket | 44.3 | 19.8 | 579452
Mirage | 43.3 | 11.9 | 349507

## Heroes to analyze in this call

Silver, Celeste, Rat King, Baba, Solomon, Deadman Danny, Violet, Nurse Harrow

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
