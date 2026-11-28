# Task: verdicts for the reader's hero pool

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

## Hero analysis entries for the pool heroes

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
    - Drifter
    - Haze
    loses_to:
    - Kelvin
    - Ivy
    - Lady Geist
    - Wraith
    - Mina
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Lash 53%,
    Drifter 51%, Haze 50%. Worst: Kelvin 40%, Ivy 42%, Lady Geist 43%, Wraith 45%,
    Mina 47%.'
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
    - Calico
    - Pocket
    - Shiv
    - Silver
    - Victor
    loses_to:
    - Lady Geist
    - Vyper
    - Lash
    - Billy
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Calico
    59%, Pocket 57%, Shiv 56%, Silver 55%, Victor 55%. Worst: Lady Geist 41%, Vyper
    46%, Lash 47%, Billy 48%, Abrams 48%.'
  confidence: 0.68
  released_on: null
  provisional: false
Holliday:
  name: Holliday
  role: mobile assassin
  archetypes:
  - mobile assassin
  - initiator
  tier: B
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
    - Shiv
    - Silver
    - Grey Talon
    - Apollo
    - Paradox
    loses_to:
    - Lady Geist
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 59%,
    Silver 59%, Grey Talon 58%, Apollo 58%, Paradox 56%. Worst: Lady Geist 45%, Lash
    49%.'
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
Warden:
  name: Warden
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: B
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
    - Mina
    - Wraith
    - Shiv
    - Venator
    loses_to:
    - Holliday
    - Lash
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    60%, Mina 55%, Wraith 55%, Shiv 54%, Venator 53%. Worst: Holliday 45%, Lash 46%,
    Haze 50%.'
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
    - Shiv
    - Venator
    - Wraith
    - Bebop
    - Mina
    loses_to:
    - Lady Geist
    - Vindicta
    - Kelvin
    - Ivy
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 55%,
    Venator 54%, Wraith 53%, Bebop 52%, Mina 51%. Worst: Lady Geist 43%, Vindicta
    43%, Kelvin 43%, Ivy 44%, Holliday 46%.'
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
    - Venator
    - Infernus
    - Paradox
    - Shiv
    loses_to:
    - Lady Geist
    - Seven
    - Holliday
    - Graves
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    56%, Venator 54%, Infernus 53%, Paradox 52%, Shiv 52%. Worst: Lady Geist 40%,
    Seven 42%, Holliday 44%, Graves 44%, Ivy 44%.'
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
    - Pocket
    - Wraith
    loses_to:
    - Abrams
    - Lady Geist
    - Bebop
    - Drifter
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    54%, Wraith 51%. Worst: Abrams 34%, Lady Geist 40%, Bebop 43%, Drifter 44%, Lash
    44%.'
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
