# Task: update hero knowledge-base entries after this patch

Patch: Minor Update - 11-27-2026 (2026-11-28)

## Synthesis

{
 "patch_size": "hotfix",
 "size_why": "Ten lines, all of them hero-kit edits on two heroes (Apollo, Baba) — no systems, no items, no map. The label undersells it only because Baba was already S-tier and her main poke got roughly 50% stronger.",
 "headline": "Baba, already the best frontline in the game, got her poke and her heavy melee buffed; Apollo's parry now punishes melee hits.",
 "meta_thesis": {
  "previous": "Whoever opens the fight wins: damage amps feed every damage type, base HP fell 8%, anti-burst and anti-CC cooldowns went up, catch-up gold is thinner, and the six dedicated gun carries lost per-boon growth.",
  "new": "Structurally unchanged — the 11-26 burst-favored, thin-catch-up tempo still stands untested. The only movement is at the edges: the S-tier resist-wall frontline now also deals damage, and the melee bruiser archetype 11-26 promoted picks up a new tax in Apollo's Riposte.",
  "relationship": "continuation",
  "why": "No soul income, objective, respawn, movement or jungle line moved, so nothing re-prices tempo. Baba's Threadsap 12->18 and Granny Long Legs 0.6->0.9 scaling, plus Riposte's melee proc, are kit-level edits inside the existing meta."
 },
 "winners": [
  {
   "hero": "Baba",
   "why": "Threadsap 12+0.26 -> 18+0.3 per bullet on a 28->26s cooldown is roughly 50% more poke, and Granny Long Legs spirit scaling 0.6->0.9 turns her heavy melee into a damage source — the 11-26 resist-wall nerfs get repaid in output.",
   "indirect": false
  },
  {
   "hero": "Apollo",
   "why": "Riposte procs on melee hits again, on a 22->20s cooldown with a +1->+1.25s T2 debuff, so the parry is now a lane tool against bruisers, not just an ability-burst deflect.",
   "indirect": false
  }
 ],
 "losers": [
  {
   "hero": "Drifter",
   "why": "His melee-heavy brawl is exactly what the new Riposte trigger punishes, and he currently wins the Apollo lane 59% — that edge is the one being trimmed.",
   "indirect": true
  },
  {
   "hero": "Abrams",
   "why": "Melee brawl into a 20s-cooldown Riposte that now fires on melee hits, in a lane Apollo already wins 51%.",
   "indirect": true
  },
  {
   "hero": "Paradox",
   "why": "Baba is her worst lane at 38% and just got Threadsap damage, cooldown and Granny Long Legs scaling — the D-tier hole gets deeper.",
   "indirect": true
  },
  {
   "hero": "Billy",
   "why": "Close-range melee brawl (Spirit Snatch, Close Quarters) now eats a parry proc it could previously ignore.",
   "indirect": true
  },
  {
   "hero": "Lady Geist",
   "why": "Still S at 56%, but both Baba (a near-even lane) and Apollo (a 63% win for her) got buffed — two of her wins got harder in the same patch.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The Riposte melee proc is an anti-bruiser change disguised as an Apollo buff — it taxes the entire heavy-melee archetype that 11-26 deliberately promoted.",
   "why": "11-26 made Melee Resist count boon bullet resist and let heavy melee resolve while immobilized; one patch later the parry hero gets a melee trigger back, which hits Drifter, Abrams, Billy, Silver, Shiv and Calico at once.",
   "confidence": 0.65
  },
  {
   "claim": "Baba's buff is compensation, not a new direction — she was S-tier before the 11-26 resist-wall trims and is S-tier after, now with damage on top.",
   "why": "Threadsap 12->18 base is a ~50% jump on the per-bullet number, and base bullet resist -7% -> -4% gives back survivability she lost; the net is a stronger version of the same hero.",
   "confidence": 0.6
  },
  {
   "claim": "Granny Long Legs 0.6->0.9 spirit scaling quietly re-opens the Tough Crate route for Baba.",
   "why": "Crates are Heavy Melee only and pay ~12% less since 11-26; a heavy melee that now scales 50% harder on spirit makes the crate-and-hub route worth running again on a hero who already builds spirit.",
   "confidence": 0.5
  },
  {
   "claim": "This patch has almost no indirect winners — it is a two-hero edit, so any tier movement beyond Baba and Apollo is noise.",
   "why": "Zero item and zero system lines means no archetype gets re-priced; the only cross-hero effect is Riposte's melee proc, and it is purely negative for melee bruisers.",
   "confidence": 0.7
  }
 ],
 "uncertainties": [
  "Whether Riposte's melee proc actually moves win rates: it is a parry window, so the value depends on bruisers walking into it rather than on the trigger existing.",
  "Whether Baba's Threadsap buff changes anything measurable at all — she was already top win rate, and a hero at the ceiling often just converts a buff into ban/pick pressure.",
  "Whether the melee proc is a re-add of a trigger removed on 11-26 or a genuinely new one; the notes do not say, and it changes how much of a correction this is.",
  "Whether the 11-26 systems (thin catch-up, burst-favored amps, Haunt tax) are actually settling as intended — this patch gives no new evidence either way."
 ],
 "what_to_watch": [
  "Apollo's win rate specifically into Drifter, Abrams and Billy in the first week — that is the clean test of the melee proc.",
  "Baba's win rate and pick rate: if she climbs off an already-top number, the Threadsap buff was too much.",
  "Whether melee bruisers start itemizing around parry windows (baiting Riposte before committing) or just stop picking into Apollo.",
  "Whether Baba players shift item priority toward spirit and cooldown (Compress Cooldown, Superior Cooldown) to exploit both buffed abilities.",
  "Any sign that Valve is holding systems changes back for a larger patch — two consecutive hero-only updates suggests a bigger swing is queued."
 ],
 "biggest_changes": [
  {
   "kind": "hero",
   "subject": "Baba",
   "title": "Baba's main poke hits about 50% harder",
   "why": "Threadsap goes from 12+0.26 to 18+0.3 damage per bullet on a 28->26s cooldown.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Apollo",
   "title": "Riposte now procs when you melee Apollo",
   "why": "The parry triggers on melee hits, so bruisers can no longer brawl him for free.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Baba",
   "title": "Granny Long Legs heavy melee scales 0.6 to 0.9",
   "why": "Spirit scaling up 50% with a 32->30s cooldown makes her heavy melee a real damage and crate tool.",
   "effect": "up"
  },
  {
   "kind": "hero",
   "subject": "Apollo",
   "title": "Riposte cooldown down to 20 seconds",
   "why": "22->20s with a +1->+1.25s T2 debuff means the parry is up for nearly every bruiser engage.",
   "effect": "up"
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
  "hero": "Lady Geist",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Baba \u2014 a near-even 50% lane for her \u2014 got Threadsap 12->18 damage and Granny Long Legs spirit scaling 0.6->0.9.",
   "Apollo, whom she beats 63%, took small Riposte buffs (cooldown 22->20s, T2 debuff +1->+1.25s), a slightly harder win rather than a threat."
  ],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Still S at 56%, but Baba and Apollo \u2014 two of her wins \u2014 both got buffed this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Abrams",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits, so Abrams' melee brawl triggers it \u2014 and Apollo already beats him 51%.",
   "Apollo also got Riposte cooldown 22->20s and T2 debuff +1->+1.25s, sharpening the same lane."
  ],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Apollo's Riposte now procs on melee hits, so his brawl into Apollo is worse; otherwise unchanged.",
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
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo, who beats Wraith 58%, got Riposte cooldown 22->20s and a longer T2 debuff \u2014 a small push on an already-losing lane."
  ],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No direct change, but Apollo (a 58% counter) got buffed \u2014 she keeps sliding.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Paradox",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Baba \u2014 Paradox's worst lane at 38% \u2014 got Threadsap 12->18 damage, cooldown 28->26s and Granny Long Legs spirit scaling 0.6->0.9."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Baba \u2014 her worst lane at 38% \u2014 got a real buff, deepening the D-tier hole.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Calico",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits (cooldown 22->20s, T2 debuff +1->+1.25s), giving an enemy Apollo a counter-tool against her melee-spirit dive that did not exist when it only triggered off bullets."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Melee burst intact, but Apollo's Riposte now punishes your melee dives.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Shiv",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits (cooldown 22->20s, T2 debuff +1->+1.25s) \u2014 a direct anti-melee tool against the knife-exchange bruiser, and Apollo is a matchup Shiv currently wins (52%)."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Knife exchange unchanged, but Apollo's Riposte now procs on your melee.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Drifter",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits, so Drifter's melee-heavy brawl into Apollo (a matchup he wins 59%) is riskier."
  ],
  "build_changes": [
   "Don't open melee trades into Apollo's Riposte window; bait the parry before committing Spirit Strike."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Apollo's Riposte now punishes melee hits, so your melee trades into him cost more.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Billy",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits, taxing Billy's close-range melee brawl (Spirit Snatch/Close Quarters) into that lane."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Apollo's Riposte now punishes melee hits, a small tax on your close-range brawl.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Apollo",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.7,
  "direct_reasons": [
   "Riposte now procs on melee hits, adding a trigger it lost when the bullet proc was removed on 11-26.",
   "Riposte cooldown 22s->20s and T2 debuff +1s->+1.25s make the parry window cheaper and the punish longer."
  ],
  "indirect_reasons": [
   "Punishes melee bruisers (Drifter, Billy) that previously only had to fear the ability-damage deflect."
  ],
  "build_changes": [
   "Value Riposte as a real melee-trade tool in lane again; the shorter cooldown makes it worth holding for a bruiser's engage, not just ability burst."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Riposte now also procs on melee hits, on a 22s->20s cooldown with a longer T2 debuff - better into bruisers.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Trigger",
    "old": null,
    "new": null,
    "text": "Now procs on melee hits",
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "Cooldown",
    "old": "22s",
    "new": "20s",
    "text": null,
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "T2 debuff",
    "old": "+1s",
    "new": "+1.25s",
    "text": null,
    "effect": "good",
    "ability": "Riposte"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Silver",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Apollo's Riposte now procs on melee hits (plus 22\u219220s cooldown, T2 debuff +1\u2192+1.25s) \u2014 a direct punish for a melee-core gun tank running Melee Lifesteal/Stalker."
  ],
  "build_changes": [
   "No change to her own shell; just respect Apollo's parry window before committing heavy melee into him."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing for Silver directly, but Apollo's melee-proc Riposte makes her melee trades into him riskier.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Current hero entries (this batch only)

Lady Geist:
  name: Lady Geist
  role: spirit bruiser
  archetypes:
  - tank/frontline
  - late scaler
  - spirit carry
  tier: S
  trend: falling
  why: 'Regen frontline whose nuke no longer opens the trade: Essence Bomb lost damage,
    scaling, arm time and T2 in one patch and now costs 50% self damage, so the Soul
    Exchange finisher and the Extra Regen/Mystic Regeneration shell carry the kit.
    The 56.5% win rate and the 11-04 anti-heal cap keep her alive; silence-plus-burst
    before Soul Exchange still ends her.'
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
  notes: "Minor Update - 11-26-2026 (direct): Essence Bomb 90->85 damage, 1.35->1.3\
    \ spirit scaling, arm time 0.65->0.8s, self damage 30->50% and T2 +50->+45 \u2014\
    \ the bomb is now a follow-up, not an opener. Mystic Reverb no longer launders\
    \ Spellbreaker's reduction, so Tankbuster is the better post-20m slot into Spellbreaker\
    \ buyers.\nMinor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ with 20% faster decay makes her Extra Regen/Mystic Regeneration/Radiant Regeneration\
    \ core harder to fully suppress; she buys no Healbane, so the trim is pure upside,\
    \ and Drifter's anti-heal bruiser variant is hit.\nHalloween 2026 + Gameplay Update\
    \ (10-30, direct): Essence Bomb 1.22->1.35 spirit scaling only pays the Soul-Exchange\
    \ line; Radiant Regeneration becomes in-combat-only at 65->40/1.7->1.4/0.35->0.25\
    \ on a 98%-buy slot, and Decay's incoming-heal penalty deepens -50->-55% on a\
    \ core slot she fights out of.\nShh... This Won't Hurt a Bit. (10-20, indirect):\
    \ harder camps plus Barrel Mimic fights make farm a sustain check her regen stack\
    \ passes, and container Bullet/Spirit Resist rolls add free frontline stats; the\
    \ same dive heroes still eat her."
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
    - Rem
    - Silver
    - Calico
    - Apollo
    - Pocket
    loses_to:
    - Ivy
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Rem 65%,
    Silver 65%, Calico 65%, Apollo 63%, Pocket 61%. Worst: Ivy 50%, Warden 50%.'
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
    \ Crates and Barrel Mimics \u2014 and the patch's in-fight props (Torment Pulse\
    \ +4% melee resist, Battle Vest 18->22%, Bullet Lifesteal) suit his brawl better\
    \ than his old aura did. Hunter's Aura's LOS gate is the cost: it no longer shreds\
    \ through walls on the Shoulder Charge approach, so his engage pays one window\
    \ later than it used to."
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
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): base gun damage +5% and
    Siphon Life T3 +18->+22 DPS are small fight-length gains, but the Shoulder Charge
    fix removes his free hold on enemies who never hit a wall; Hunter''s Aura is now
    LOS-gated, so Battle Vest/Bullet Lifesteal (which never turn off) compete for
    the same slot.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Barrel Mimics convert breakable-chaining
    into a sustain check his heavy-melee + Siphon core passes, making the uncontestable
    crate route safer than it is for squishy gun clearers.

    Paint the Town (10-16, indirect): his melee core remains the cheap route into
    the Haunt/crate farm and the objective-parry change keeps dives on him risky;
    frontline up, anti-tank Shiv his real counter.'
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
    - Venator
    - Mo & Krill
    - Shiv
    - Grey Talon
    - Silver
    loses_to:
    - Nurse Harrow
    - Lady Geist
    - Seven
    - Warden
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    66%, Mo & Krill 61%, Shiv 59%, Grey Talon 59%, Silver 56%. Worst: Nurse Harrow
    40%, Lady Geist 45%, Seven 45%, Warden 48%, Kelvin 48%.'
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
  why: 'Fire-rate gun carry whose kiting is gone: move speed 7.2->6.8m, sprint 1.6->1.2m,
    regen 2->1 and Card Trick generation -20% remove the spacing and sustain her M1
    plan runs on, and she is excluded from the +5% per-boon bullet growth every other
    gun hero got. Dispel Magic at 52s gives her one cleanse per fight instead of two.'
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
  notes: "Minor Update - 11-26-2026 (direct): move speed 7.2m->6.8m, sprint 1.6m->1.2m,\
    \ health regen 2->1, Card Trick generation -20% and Full Auto T3 spirit 0.045->0.03\
    \ in one patch; she is also excluded from the +5% per-boon bullet growth and Dispel\
    \ Magic 45->52s cuts her 85%-buy sustain slot to one cleanse per fight.\nHalloween\
    \ 2026 + Gameplay Update (10-30, direct): Card Trick heal 60->45 and Project Mind\
    \ 46->50s with a slower 0.75->1s initial cast trim the only sustain and the repositioning\
    \ her survival plan runs on; her fire-rate gun core (Monster Rounds/Quicksilver\
    \ Reload/Rapid Rounds/Swift Striker/Ricochet) is untouched.\n09-16: Card Trick\
    \ heal 75->60, heal scaling 0.75->0.5, resist shred -8->-7% (T3 -5->-4%), T3 slow\
    \ +20->+15%; Mercurial Magnum + Spiritual Overflow gutted and Plated Armor now\
    \ blanks Full Auto spirit damage \u2014 on-hit-spirit core weakened, lean pure\
    \ gun.\nCreator-cited Capacitor/Slowing Hex appear in none of the top-15 item\
    \ slots; usage says the real core was spirit on-hit (Quicksilver Reload 100%,\
    \ Mercurial Magnum 93%) \u2014 Magnum now weakened."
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
    - Infernus
    - Paradox
    - Mina
    - Calico
    - Dynamo
    loses_to:
    - Vyper
    - Apollo
    - Lady Geist
    - Kelvin
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Infernus
    55%, Paradox 55%, Mina 54%, Calico 54%, Dynamo 53%. Worst: Vyper 40%, Apollo 42%,
    Lady Geist 42%, Kelvin 44%, Warden 45%.'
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
  why: 'Pick/sniper initiator whose carbine burst was trimmed on top of her item nerfs:
    Kinetic Carbine 125->110% max damage and T3 +55->+40% cut what a pick converts,
    and Express Shot growth plus Sharpshooter falloff weaken the crit line further.
    The ability-burst line (Slowing Hex/Compress Cooldown/Tankbuster) is now the only
    line worth committing to; anything that closes distance still kills her.'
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
  notes: "Minor Update - 11-26-2026 (direct): Kinetic Carbine max damage 125->110%\
    \ and T3 +55->+40% cut the burst her picks convert, on top of Express Shot growth\
    \ and Sharpshooter falloff +20->+18% on the crit line; the amp rework raises the\
    \ ability-burst line's flat damage, so Slowing Hex/Compress Cooldown/Tankbuster\
    \ is now the primary path.\nHalloween 2026 + Gameplay Update (10-30, direct):\
    \ Paradoxical Swap 110->95s adds a pick per fight cycle; Express Shot -5% secondary-fire\
    \ damage and HVR velocity 60->45% cut the carbine crit burst \u2014 ability burst\
    \ (Slowing Hex/Compress Cooldown/Tankbuster) now outranks the HVR/Express Shot\
    \ crit line.\nShh... This Won't Hurt a Bit. (10-20, indirect): instant casts tighten\
    \ her carbine->swap combo, and Barrel Mimics leave squishy crate clearers stationary\
    \ for picks; mobile divers still close on her.\nPaint the Town (10-16, indirect):\
    \ new districts, more hiding spots and Steam-Vent invisibility sharpen her roamer\
    \ pick setups and keep her ahead of Bebop in that slot; the sniper line still\
    \ folds to mobile divers."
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
    - Apollo
    - Drifter
    - Vindicta
    loses_to:
    - Baba
    - Kelvin
    - Seven
    - Graves
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    58%, Grey Talon 53%, Apollo 52%, Drifter 52%, Vindicta 52%. Worst: Baba 38%, Kelvin
    38%, Seven 39%, Graves 41%, Lady Geist 42%.'
  confidence: 0.72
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
    \ now slashes on contact with the first hero hit and T3 is +100 damage / 60% CDR\
    \ \u2014 and three of her worst lanes (Lady Geist, Wraith, Paradox) were directly\
    \ nerfed in the same patch. Stacked-HP frontlines still cap her."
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
  notes: 'Minor Update - 11-26-2026 (direct): Leaping Slash hits on contact with the
    first hero instead of after passing them, T3 +90->+100 damage and 50->60% CDR;
    Witchmail''s CDR is no longer wasted while Ava damage-locks her, turning a dead
    slot into a real buy. Lady Geist, Wraith and Paradox all took direct nerfs.

    Halloween 2026 + Gameplay Update (10-30, direct): Leaping Slash T3 +60->+90 damage
    and Ava T3 6->8s sharpen her melee-spirit burst and second pick; the raised non-hero
    comeback gold + tick souls punish a snowball that stalls.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): districts and vent invisibility
    extend her roam; cat form still can''t heavy-melee Tough Crates, and the frontline
    meta gives her more unburstable bodies.'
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
    - Shiv
    - Mina
    loses_to:
    - Lady Geist
    - Haze
    - Holliday
    - Abrams
    - Wraith
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    56%, Grey Talon 55%, Shiv 52%, Mina 51%. Worst: Lady Geist 35%, Haze 41%, Holliday
    45%, Abrams 45%, Wraith 46%.'
  confidence: 0.62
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
  why: "The knife exchange still wins (Serrated Knives rage 3.5%->4% current HP, +T3\
    \ spirit scaling) and 11-04's weaker stacked anti-heal buys back some buffer for\
    \ Radiant Regeneration/Spirit Lifesteal, but Radiant Regeneration is still in-combat-only\
    \ at 65->40 and Healbane's kill-heal was cut \u2014 he starts fights smaller than\
    \ pre-10-30."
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
  notes: "Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ with 20% faster decay means the Radiant Regeneration + Spirit Lifesteal shell\
    \ is less punishable by a team's second/third anti-heal source; his own single\
    \ Healbane is unchanged.\nHalloween 2026: Serrated Knives rage 3.5%->4% + T3 spirit\
    \ scaling up, Killing Blow recast 16->12s, alt-fire per boon -5%; Radiant Regeneration\
    \ went in-combat-only at 65->40 and Healbane kill-heal 275->170, so his pre-fight\
    \ buffer is gone \u2014 Torment Pulse +4% melee resist is the offset.\nShh...\
    \ This Won't Hurt a Bit. (10-20, indirect): harder camps reward his regen stack\
    \ and the rising frontline feeds current-HP Serrated Knives, but vents hand divers\
    \ a free approach before he ramps."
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
    - Drifter
    - Pocket
    - Venator
    - Apollo
    - Mo & Krill
    loses_to:
    - Holliday
    - McGinnis
    - Abrams
    - Vindicta
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    55%, Pocket 54%, Venator 53%, Apollo 52%, Mo & Krill 52%. Worst: Holliday 41%,
    McGinnis 41%, Abrams 41%, Vindicta 41%, Lady Geist 42%.'
  confidence: 0.6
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
  why: "Blind-pickable spirit-melee bruiser whose case improved with no line in the\
    \ notes: Kelvin (39%) and Ivy (42%) \u2014 two of his worst lanes \u2014 both\
    \ took direct trims, and 30% harder Haunts reward his Melee Lifesteal sustain\
    \ where they punish squishier one-cycle clearers. Still no hard CC or closing\
    \ mobility, so lane bullies keep him off the top tiers."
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
  notes: '11-26: no direct change; Kelvin (Arctic Beam 0.38->0.32, T2 0.6->0.5, +1s
    cd) and Ivy (-6% HP per boon) both trimmed, harder Haunts favour his lifesteal
    sustain, and heavy melee now resolves when immobilised (crate access protected).

    11-04: Healbane 2-source cut 57.8->54.7% devalues the anti-heal bruiser variant;
    Apollo''s Riposte disarm and Mo & Krill''s Scorn 1.2x->1.3x harden two losing
    lanes.

    Halloween 2026: base gun damage +3%, Bloodscent T3 +11%->+12% amp, Eternal Night
    T3 +2.5->2.75s; Haunt bounty/growth +10% raises his crate/vent roam income and
    multi-source anti-heal now composes with his built-in heal cut.'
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
    - Apollo
    - Venator
    - Pocket
    - Wraith
    - Mina
    loses_to:
    - Warden
    - Kelvin
    - Ivy
    - Lash
    - Dynamo
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Apollo
    59%, Venator 56%, Pocket 54%, Wraith 53%, Mina 52%. Worst: Warden 40%, Kelvin
    42%, Ivy 43%, Lash 43%, Dynamo 45%.'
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
  why: "Lane-bully frontline whose Blasted amp now actually lands on every bullet\
    \ and against barriers \u2014 a straight restore of the gun half of his all-in\
    \ \u2014 backed by the Rising Ram max-HP window and the 25s Blasted cooldown.\
    \ He still bleeds to the ranged-kite lanes (Seven, Lash, Paige, Holliday at 46-47%)\
    \ and to stacking anti-heal, and the harder troopers make his early dive costlier."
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
  notes: '11-26: Blasted bullet amp now applies vs barriers and no longer skips every
    other bullet at low weapon damage, Bashdown resolves faster when immobilised,
    Rising Ram resumes after Kinetic Carbine Time-Stop; he also gains the +5% per-boon
    bullet growth (not on the exclusion list) against Buff Container Bullet Resist
    rises.

    10-30 Halloween + Gameplay Update: Rising Ram T3 +10%->+15% max HP for 16s->20s
    and Blasted 27->25s; Torment Pulse +4% melee resist plus the Radiant Regeneration/Healbane
    trims on Shiv help, but tick souls to the two poorest blunt the lane lead he converts.

    10-20 Shh...: no direct change; harder Haunt camps reward sustained frontline
    presence, but Mo & Krill still owns the front-line slot and ranged corridor clear
    beats his all-in.'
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
    - Drifter
    - Vindicta
    - Yamato
    - Venator
    - Grey Talon
    loses_to:
    - Kelvin
    - Seven
    - Lady Geist
    - Paige
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    55%, Vindicta 54%, Yamato 54%, Venator 54%, Grey Talon 54%. Worst: Kelvin 42%,
    Seven 45%, Lady Geist 46%, Paige 47%, Lash 48%.'
  confidence: 0.58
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
  trend: stable
  why: 'Lane-bully initiator pushed from parry-punish toward spirit burst: Riposte
    now deflects ability damage and the Pommel Hit carries 100 + 1.5 spirit flat damage
    (which the amp rework boosts), but it no longer triggers off bullets and the disarm
    and immobilise are gone, so gun carries stop being punished for shooting him.
    Flawless Advance 26s->30s and the T2 swap away from melee-resist shred mean he
    trades the tank-bruiser matchup for raw spirit damage.'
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
  - Riposte deflects ability damage; Pommel Hit 100 + 1.5 spirit flat damage scales
    with the new amp rules
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - gun carries that can now shoot into Riposte freely (no bullet trigger, no disarm)
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-26: Riposte no longer triggers off bullets (bullets only reflected during\
    \ the window) but now deflects ability damage; Pommel Hit is knockup + 50% slow\
    \ + 2s stamina lock with 100+1.5 spirit damage, losing disarm and melee-resist\
    \ shred; Flawless Advance 26->30s, Riposte T1 -9s, Disengaging Sigil 11s with\
    \ cooldown starting immediately.\n11-04: Riposte Pommel Hit adds a disarm, T2\
    \ +0.6->+0.7s; Itani Lo Sahn T3 +50->+60%; Pummel ends the target's preexisting\
    \ parry (wording unclear). Still an immobilize, not a stun.\n10-30 Halloween +\
    \ Gameplay Update: Riposte Pommel Hit is now an immobilize + parry disable, not\
    \ a stun \u2014 0.8->1.5s with dash reliability fixes and CC refunds; he loses\
    \ the channel interrupt (Seven/Bebop/Harrow ults) and Healing Booster's gutting\
    \ thins his sustain."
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
    - Mina
    - Abrams
    loses_to:
    - Lady Geist
    - Drifter
    - Holliday
    - Lash
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    58%, Mina 53%, Abrams 51%. Worst: Lady Geist 37%, Drifter 41%, Holliday 42%, Lash
    46%, Haze 47%.'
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
    \ Claws and Go For The Throat now connect on invisible targets, Tail Whack hits\
    \ Steam Vents \u2014 and who is not on the excluded list, so she keeps the +5%\
    \ per-boon bullet growth the pure carries lost; still loses the attrition lane\
    \ to Lady Geist and Haze."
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
  notes: "11-26 Minor: fix-driven up. Lycan Claws and Go For The Throat now hit invisible\
    \ enemies, Tail Whack hits targets in Steam Vents, Boot Kick resumes after Kinetic\
    \ Carbine. She is not on the excluded gun-carry list, so she gets the +5% bullet\
    \ damage growth per boon, and three listed losing lanes (Lady Geist, Holliday,\
    \ Mina) took direct nerfs \u2014 held D, trend stable -> rising.\n\n10-30 Halloween\
    \ + Gameplay Update: S -> A. Hunter's Aura now requires line of sight (no through-wall\
    \ shred) and Spirit Shielding 18->15% trim her core slots; anti-heal stacking\
    \ attacks her Melee Lifesteal/Restorative Shot. Offsets: Go For The Throat now\
    \ counts Point Blank/Opening Rounds, Point Blank slow 2->2.5s, Bola grounding\
    \ fixes, and Rat King's nerf eases her worst matchup.\n\n10-16 Paint the Town:\
    \ no direct change; the contested, earlier soul economy rewards her front-line\
    \ tempo and Weighted Bola anti-air, so tier S holds."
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
    - Lash
    - Paradox
    - Shiv
    loses_to:
    - Lady Geist
    - Holliday
    - Abrams
    - Haze
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    54%, Wraith 52%, Lash 52%, Paradox 51%, Shiv 51%. Worst: Lady Geist 35%, Holliday
    41%, Abrams 44%, Haze 45%, Bebop 47%.'
  confidence: 0.62
  released_on: null
  provisional: false


## What to do

Produce the post-patch knowledge base state for the heroes in this batch. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **hero_updates**: for each mover, the fields that changed. Allowed fields: role, archetypes, trend, why, core_items, builds (full replacement list of {name, damage, core_items, popularity, notes}), enabled_by, countered_by, notes. When an item change kills or creates a build, update `builds`, not just `notes`. Set `last_changed_patch` to "Minor Update - 11-27-2026" for heroes that had direct changes. `why` is 1-2 sentences of present-tense state ("strong because X; weak to Y"), not a changelog. `notes` may hold a short changelog line (keep the last 3 lines, newest first). Do not write `tier`, `matchups` or `matchup_notes`: they come from measured match data. Do not touch heroes not in this batch.

   For each hero, output only the fields whose value actually changes. Omit any field that stays the same — omitted fields are kept as-is in the KB. Include `builds` only if at least one build is created, killed, or its core items change; when you include it, it is a full replacement list. Include `matchups` only if a matchup changes.
2. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "hero_updates": {"Hero Name": {"trend": "falling", "why": "...", "core_items": ["..."], "last_changed_patch": "...", "notes": "..."}},
  "change_log": ["Hero Name: trend stable -> falling (Card Trick heal nerfs + Veil Walker loss)", "..."]
}
