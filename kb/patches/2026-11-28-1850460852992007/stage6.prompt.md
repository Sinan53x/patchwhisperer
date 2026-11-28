# Task: update the knowledge base after this patch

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

## Hero analysis (movers only)

[
 {
  "hero": "Infernus",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Nothing changed for him \u2014 same C-tier burn carry, still loses the Kelvin and Ivy lanes.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Seven",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched S-tier farmer; the 11-26 Haunt tax is still his only problem, nothing new here.",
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
  "confidence": 0.75,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No changes; still a B poke carry squeezed by the 11-26 range and orb nerfs.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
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
  "hero": "McGinnis",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Untouched; turret zoning holds at B with nothing moving against her.",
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
  "hero": "Dynamo",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "No changes; Singularity initiator holds A with his core untouched.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Kelvin",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched S healer; nothing in this patch touches his dome or his bad lanes.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Haze",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.7,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No changes; still S at 54%, though Apollo's buff slightly hardens one winning lane.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Holliday",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.7,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No changes; B pick assassin holds, and her Apollo lane (58%) got marginally harder.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Bebop",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched this patch; same hook-combo pick, still outclassed in the roamer slot.",
  "verdict": "keep",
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
  "hero": "Grey Talon",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "No changes; still a sub-50% poke carry with no camp or crate route.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mo & Krill",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched; the same sustained frontline that holds targets without threatening them.",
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
  "hero": "Ivy",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "No changes; still the best peel support, gun core still the build to fund.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Warden",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Untouched; the silence-cage gun carry keeps its 11-26 gains.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Yamato",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No changes; engage reach still capped, on-hit spirit core unchanged.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Lash",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched; spirit stomp core and Death Slam fixes carry over from 11-26.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Viscous",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No changes; hybrid shell still thin on the weapon half.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Pocket",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.8,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; Affliction ramp still slow for the tempo meta.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mirage",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.75,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No changes; split-push still converts to less income in the corridor economy.",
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
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing moved for Vyper this patch; her gun brawl is untouched.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Sinclair",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct or indirect change for Sinclair this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mina",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct or indirect change for Mina this patch.",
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
  "hero": "Venator",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct or indirect change for Venator this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Victor",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No direct or indirect change for Victor this patch.",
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
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No direct or indirect change for Paige this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "The Doorman",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct or indirect change for The Doorman this patch.",
  "verdict": "keep",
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
  "hero": "Graves",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No direct or indirect change for Graves this patch.",
  "verdict": "keep",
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
  "hero": "Rem",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No direct or indirect change for Rem this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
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
 },
 {
  "hero": "Celeste",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No changes touch Celeste; her burst window and sustain shell are exactly as they were.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Rat King",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched \u2014 Rat King keeps his S-tier frontline and crate route with no new pressure.",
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
   "Threadsap damage per bullet 12+0.26 \u2192 18+0.3 and cooldown 28\u219226s \u2014 her main poke hits roughly 50% harder and comes up faster.",
   "Granny Long Legs heavy melee spirit scaling 0.6\u21920.9 with 0.1s faster playout and 32\u219230s cooldown \u2014 the crate-clear/hub-fight tool is now a real damage source.",
   "Base bullet resistance -7% \u2192 -4% and Feed The Birds T1 +4m \u2192 +5m cast range."
  ],
  "indirect_reasons": [],
  "build_changes": [
   "Cooldown caster line (Compress Cooldown, Superior Cooldown, Rapid Recharge) pays more now \u2014 both Threadsap and Granny Long Legs cycle faster.",
   "Granny Long Legs heavy melee is worth leaning on for Tough Crates and grouped hub fights, not just utility."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Threadsap hits ~50% harder and Granny Long Legs scales 0.6\u21920.9 \u2014 the resist-wall nerfs get repaid in damage.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bullet resist",
    "old": "-7%",
    "new": "-4%",
    "text": null,
    "effect": "good",
    "ability": null
   },
   {
    "label": "Cooldown",
    "old": "28s",
    "new": "26s",
    "text": null,
    "effect": "good",
    "ability": "Threadsap"
   },
   {
    "label": "Damage per bullet",
    "old": "12 + 0.26",
    "new": "18 + 0.3",
    "text": null,
    "effect": "good",
    "ability": "Threadsap"
   },
   {
    "label": "Cooldown",
    "old": "32s",
    "new": "30s",
    "text": null,
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Heavy melee",
    "old": null,
    "new": null,
    "text": "0.1s faster to play out",
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Heavy melee scaling",
    "old": "0.6",
    "new": "0.9",
    "text": null,
    "effect": "good",
    "ability": "Granny Long Legs"
   },
   {
    "label": "T1",
    "old": "+4m cast range",
    "new": "+5m cast range",
    "text": null,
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
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "No changes reach Solomon; his cooldown-control zone game is unchanged this patch.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Deadman Danny",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched \u2014 Danny's mark-burst dive is exactly where 11-26 left it.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Violet",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Baba \u2014 a frontline HP stack her DoT can't chew (KB countered_by) \u2014 got Threadsap damage and Granny Long Legs scaling buffs, worsening a matchup already against her."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Nothing for Violet, but the frontline she already struggles to burn (Baba) got a damage buff.",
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
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "No changes touch Harrow; her mag-dump sustain build is unchanged this patch.",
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
Last patch: Minor Update - 11-26-2026 (2026-11-26)

## Thesis
Games are won by whoever opens the fight: damage amps now feed every damage type, base HP fell 8%, and the two items that answered burst and CC both got longer cooldowns. The jungle is a sustain grind rather than a one-cycle farm, and the six dedicated gun carries lost their private per-boon growth, so hybrid bruisers and burst casters convert the lead a thinner comeback economy no longer refunds.

## Economy and systems
- Comeback: non-hero comeback gold capped at 30%, tick souls to the two lowest-econ players, deficit-scaled secure up to 50% faster. But comeback souls are down ~5% and first kill pays 125->175 — richer opening, thinner catch-up. Unstable Rift trailing max now sits at a 20% deficit.
- Kill income: Soul Bag must be last-hit. Guardian +10%, Walker +5%, objective share 25%. Rejuvenator bounty now splits evenly across the team instead of to the crystal puncher.
- Objective parries no longer reset the parry cooldown — Guardian/Shrine dives are one-shot.
- Respawn 38s at 20m.
- Damage amps and penalties apply to weapon, melee and spirit damage including flat item and ability damage, stacking diminishingly — burst ceilings up across the board.
- Health: base HP -8%, moved into boons. Bullet damage growth per boon +5% for everyone except Haze, Holliday, Venator, Vindicta, Warden and Wraith.
- Anti-burst/anti-CC: Cheat Death 90->105s, Dispel Magic 45->52s.
- Movement: global slows -20%, air drag 0.5 — airborne exits slower, ground kiting stronger.
- Anti-heal: Healbane's first source unchanged, stacking trimmed (2 sources 54.7%, 4 sources 72%, stacks decay 20% faster).
- Midboss: 12500 +250/min HP (was 15600+234), +30% damage, fire-rate reductions half as effective.
- Troopers hit heroes 10% harder; Healing Snacks respawn 180->120s.

## Map
Lanes renamed; four districts plus off-lane corridors. All neutrals are one of nine Haunt types that group and chase — now +30% ability damage, +5% bullet and +10% spirit resist, -5% bounty, so fast one-cycle clearing costs real HP. Tough Crates (Heavy Melee only) drop 36+4.0/minute, down from 46+3.6 — the crate route pays ~12% less until ~25 minutes. Orb drop 45m->42m with 7% smaller ground pickup range. Barrel Mimics, Sinner's Sacrifice variants, Buff Containers rolling permanent Move Speed, Bullet/Spirit Resist (bullet resist tiers now 0.5/1/1.5%) and ability range. Steam Vents keep invisibility and +150% stamina regen. Hubs: Sunken Plaza (~5-8 min, stamina strip) and Bell Tower (8+, ~280 souls, one rope, three vaults, map-wide bell). Green lane holds a roof/tree above the bridge; Arch Mother's side owns Sunken Plaza plus the theater.

## Archetype standing
- Burst casters/assassins: up — amps hit flat ability and item damage while base HP fell 8% and Cheat Death/Dispel Magic got worse (Celeste, Sinclair, Mina, Lady Geist).
- In-fight lifesteal bruisers: up — Warden's Last Stand 90% hero lifesteal and the sustain shell pass the harder Haunt check (Warden, Drifter, Infernus).
- AoE one-cycle camp clearers: down — Haunts hit 30% harder with +10% spirit resist; spirit clearers pay most (Seven, McGinnis, Infernus).
- Dedicated healers: stable — Healing Nova scaling 1.1->1.25 and faster snacks offset the HP cut (Kelvin, Rem, Ivy).
- Heavy-melee frontline/tanks: up — Melee Resist now counts boon bullet resist and heavy melee resolves when immobilized, though heavy crates pay less (Abrams, Mo & Krill, Billy, Baba).
- Max-range poke/gun carries: down — Sharpshooter falloff, Express Shot growth, orb range and the per-boon exclusion all bite (Vindicta, Grey Talon, Paradox, Haze).
- Roamers/pick assassins: up — richer first blood and worse anti-burst on their targets (Holliday, Lash, Calico, Venator).
- Late scalers: down — comeback souls -5% and a faster tempo (Pocket, Mirage, Warden).
- Flyers: down — 8% base HP hurts low-HP flyers most (Deadman Danny, Vindicta, Grey Talon).

## Watchlist
- Dispel Magic purchase rate and win delta — if it holds ~85% on Wraith and Mina, the cooldown hit is cosmetic.
- Venator's pick rate specifically into Graves, to confirm the trap utility was the matchup.
- Warden's win rate — the cleanest test of the new HP-per-boon curve.
- Whether Haze and Vindicta pivot to ability-side lines now that per-boon gun growth skips them.
- Midboss timing: 12-15 minute team objective or still a 20-minute one.
- Graves snapshot 57.5% WR still conflicts with the KB's 48.5% / 21% — recheck.

## Recent history
- Minor Update - 11-26-2026: damage amps apply to all damage types, base HP -8% into boons with six gun carries excluded from per-boon growth, Haunts 30% harder, Cheat Death and Dispel Magic cooldowns up.
- Minor Update - 11-04-2026: hero-kit cleanup only — Baba, Celeste and Deadman Danny trimmed, Rat King, Apollo and Mo & Krill fed, Healbane's stacking curve cut.
- Halloween 2026 + Gameplay Update (2026-10-30): comeback levers, Haunt bounty/growth and HP/damage +10%, Steam Vents add +150% stamina regen, ~30 item moves.
- Shh... This Won't Hurt a Bit (2026-10-20): off-lane corridors and hub fights priced in; Haunt behaviors, Barrel Mimics, Steam Vents, Healing Snacks, instant casts; Graves gun destroys Venator traps.
- Paint the Town (2026-10-16): nine Haunt camp types replace all neutrals, contested Soul Bags, objective-parry cooldown reset removed, permanent-stat Buff Containers, six vote-gated new heroes.

## Current item entries (changed items only; may be empty for items not yet in the KB)

(none)

## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: Minor Update - 11-27-2026 (2026-11-28)`
   - `## Thesis` — 2-4 sentences: how games are won right now (tempo vs scaling, fight shape, what archetypes carry).
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "Minor Update - 11-27-2026: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
