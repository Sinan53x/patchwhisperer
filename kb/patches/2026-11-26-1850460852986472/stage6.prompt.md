# Task: update the knowledge base after this patch

Patch: Minor Update - 11-26-2026 (2026-11-26)

## Synthesis

{
 "patch_size": "major",
 "size_why": "The damage-amp/penalty rework (amps now apply to all weapon, melee and spirit damage including flat item and ability damage, stacking diminishingly) plus moving 8% of base HP into boons rewrites the math of every trade in the game — that is a systems rework, not tuning. The hero count is large but most of it is small; the systems layer is what moves tiers.",
 "headline": "Fights got shorter and the jungle got meaner: burst up, anti-burst down, one-cycle camp clearing taxed, and only six heroes missed the new per-boon gun growth.",
 "meta_thesis": {
  "previous": "Games were won by converting a lead into Guardians and Walkers before the comeback economy paid, off-lane Haunt farm funded both sides, and trimmed anti-heal stacking made the mid-fight longer while the outlier frontlines got shaved.",
  "new": "Fights are now decided by who opens: amps hit all damage, base HP is 8% lower, and the two items that answered burst and CC both got longer cooldowns. The jungle is a sustain grind instead of a one-cycle farm, and the pure gun carries lost their private per-boon growth, so hybrid bruisers convert the lead the trimmed comeback economy no longer refunds.",
  "relationship": "shift",
  "why": "The tempo direction is the same (first kill 125->175, comeback souls -5%, Rift trailing max moved to a 20% deficit) but the 11-04 story of a longer mid-fight reverses: damage-amp stacking now feeds flat ability and item damage, base health falls 8%, and Cheat Death 90->105s plus Dispel Magic 45->52s remove the reset buttons that made long fights survivable."
 },
 "winners": [
  {
   "hero": "Venator",
   "why": "Hex-Lined Snap Trap can no longer be destroyed before arming or by weapon-damage abilities, Melee Resist now counts boon bullet resist, and Gutshot drops 23s->20s — his first real buff in months and it deletes the one hero who answered him.",
   "indirect": false
  },
  {
   "hero": "Calico",
   "why": "Leaping Slash now hits on contact with the first hero instead of after passing them, T3 goes +90->+100 damage and 50->60% CDR, Witchmail stops wasting CDR under Ava, and three of her worst lanes (Lady Geist, Wraith, Paradox) were all directly nerfed.",
   "indirect": false
  },
  {
   "hero": "Warden",
   "why": "+8% health per boon directly cancels the global HP redistribution, Willpower T1 adds +50 barrier, and Last Stand jumps to 90% hero / 15% non-hero lifesteal — a fight-swinging ult in a patch where fights are shorter.",
   "indirect": false
  },
  {
   "hero": "Rat King",
   "why": "Rule, Ratannia! knockup +35% and banner 4m->5m sharpen the ult that forces the hub fight the tempo meta wants, and Pestments T2 bullet return 15%->20% tops it off.",
   "indirect": false
  },
  {
   "hero": "Mo & Krill",
   "why": "Ammo 20->25, Scorn now counts barrier-absorbed damage toward its heal, and two of his listed losing lanes (Holliday ammo 10->8, Lady Geist Essence Bomb 90->85) took direct hits.",
   "indirect": true
  }
 ],
 "losers": [
  {
   "hero": "Wraith",
   "why": "Move speed 7.2m->6.8m, sprint 1.6m->1.2m, health regen 2->1, Card Trick generation -20% and Full Auto T3 0.045->0.03 spirit in one patch, on top of being excluded from the +5% per-boon bullet growth — the kiting that her fire-rate plan runs on is gone.",
   "indirect": false
  },
  {
   "hero": "Deadman Danny",
   "why": "Third straight Strix Salvo cut (25s->26s, 0.681->0.62 scaling) plus Chimera Mk1 radius 8m->6.5m removes a fifth of the AoE on a hero who has to commit into groups, and 8% less base HP hurts a 730-HP flyer most.",
   "indirect": false
  },
  {
   "hero": "Lady Geist",
   "why": "Essence Bomb cut on five axes at once — 90->85 damage, 1.35->1.3 scaling, arm time 0.65s->0.8s, self damage 30%->50%, T2 +50->+45 — the nuke no longer opens the trade; the 56.5% win rate and regen shell are what keep her alive.",
   "indirect": false
  },
  {
   "hero": "Mina",
   "why": "Love Bites spirit scaling 1.85->1.5 is roughly a fifth off her burst (T2's new +0.35 only partly repays it), base regen 2->1.5, Sanguine Retreat T3 range 4m->3m, and Dispel Magic 45->52s thins the near-mandatory cleanse her dive needs.",
   "indirect": false
  },
  {
   "hero": "Vindicta",
   "why": "Sharpshooter falloff 20->18%, orb drop 45m->42m with 7% less pickup range, exclusion from the per-boon bullet growth, and cheaper Cheat Death for everyone else — she loses poke, farm and her anti-burst plan in one patch.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The patch's single largest relative hero nerf is the exclusion list on the +5% per-boon bullet growth: Haze, Holliday, Venator, Vindicta, Warden and Wraith are the only heroes who fall a level behind on gun scaling every boon, and three of them were already the tier's best shooters.",
   "why": "The note reads as a general buff; it is a targeted correction to the six dedicated gun carries, which is why Haze and Vindicta drop without a single line naming them.",
   "confidence": 0.62
  },
  {
   "claim": "Cheat Death 90->105s and Dispel Magic 45->52s are the patch's real burst buff, worth more than any single caster's numbers.",
   "why": "Amp stacking now feeds flat ability and item damage while base HP falls 8%, so the two slots that answered CC-plus-burst got worse exactly when burst got better — Celeste, Sinclair and Mina's kit all benefit from the hole, not their own lines.",
   "confidence": 0.6
  },
  {
   "claim": "Graves's biggest loss is not the 5% fire rate: it is that Venator's traps can no longer be destroyed before arming, which deletes the one unique utility that made her the answer to him.",
   "why": "Her gun window still exists at ~25 minutes; the matchup lever is what vanished, so her pick rate should fall against Venator specifically rather than overall.",
   "confidence": 0.55
  },
  {
   "claim": "The Haunt spirit resist (+10% vs +5% bullet) quietly kills spirit one-cycle camp clearing, not gun clearing — Seven, McGinnis and Infernus's spirit lines pay more than a gun-farm bruiser does.",
   "why": "30% harder Haunt abilities plus asymmetric resist means the farm route now rewards sustain and lifesteal over speed, which is the opposite of what funded the 11-04 one-cycle clearers.",
   "confidence": 0.5
  }
 ],
 "uncertainties": [
  "Graves still shows 57.5% WR in the snapshot against the KB's 48.5%/21% pick, and nothing in this patch reconciles it — her nerfs are real but her tier is guesswork.",
  "Whether Dispel Magic at 52s costs Mirage and Wraith a tier or merely a slot; it is in seven cores, so the win-rate delta will be readable within a week.",
  "Whether the Haunt changes push spirit clearers out of the jungle entirely or just toward Spirit Lifesteal as the second buy.",
  "Whether Baba's third resist cut (0.05->0.02) finally dents her — measured data says the last two did not, and Feed The Birds went 450->650.",
  "Whether Midboss at 12500 base HP becomes a 12-15 minute team objective or stays a 20-minute one, given it now hits 30% harder and halves fire-rate reduction effectiveness."
 ],
 "what_to_watch": [
  "Dispel Magic purchase rate and its win-rate delta — if it holds near-85% share on Wraith and Mina, the cooldown hit is cosmetic.",
  "Venator's pick rate specifically into Graves, to confirm the trap utility was the matchup rather than his numbers.",
  "First objective taken after first blood, as the cleanest read on whether richer first-kill souls (125->175) really accelerate conversion.",
  "Warden's win rate — he is the frontline that gained HP per boon while everyone else lost base HP, the cleanest test of the new HP curve.",
  "Whether Haze and Vindicta players pivot to their ability-side lines now that per-boon gun growth skips them."
 ],
 "biggest_changes": [
  {
   "kind": "system",
   "subject": "Damage amp and penalty stacking",
   "title": "Damage amps now boost all damage types",
   "why": "Amps and penalties apply to weapon, melee and spirit damage including flat item and ability damage, raising burst ceilings for every caster and assassin.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Health curve and per-boon power",
   "title": "Everyone squishier early; six carries miss gun growth",
   "why": "Base health cut 8% and moved into boons, while bullet damage growth per boon rises 5% for everyone except Haze, Holliday, Venator, Vindicta, Warden and Wraith.",
   "effect": "down"
  },
  {
   "kind": "system",
   "subject": "Haunts (jungle)",
   "title": "Haunts hit 30% harder and resist more",
   "why": "Haunt abilities do 30% more damage with +5% bullet and +10% spirit resist for 5% less bounty, so fast one-cycle clearing now costs real HP.",
   "effect": "down"
  },
  {
   "kind": "item",
   "subject": "Dispel Magic",
   "title": "Dispel Magic cooldown up to 52 seconds",
   "why": "The near-mandatory cleanse on seven heroes now fires once per fight instead of twice, in the patch that raised burst.",
   "effect": "down"
  },
  {
   "kind": "hero",
   "subject": "Wraith",
   "title": "Wraith loses move speed, regen and card generation",
   "why": "Move speed 7.2m->6.8m, sprint 1.6m->1.2m, regen 2->1, Card Trick generation -20% and Full Auto T3 scaling 0.045->0.03.",
   "effect": "down"
  },
  {
   "kind": "hero",
   "subject": "Venator",
   "title": "Venator traps can't be shot before they arm",
   "why": "Hex-Lined Snap Trap is immune to weapon-damage abilities until armed, deleting the counterplay he lost a tier to.",
   "effect": "up"
  },
  {
   "kind": "system",
   "subject": "Midboss",
   "title": "Midboss easier to start, much deadlier to fight",
   "why": "Health drops from 15600+234/min to 12500+250/min but damage rises 30% and fire-rate reductions are half as effective against it.",
   "effect": "neutral"
  }
 ]
}

## Hero analysis (movers only)

[
 {
  "hero": "Infernus",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Bullet damage growth per boon +5% applies to him (not on the excluded gun-carry list), lifting the burn-gun line's late curve.",
   "Damage-amp rework makes Escalating Exposure/Mystic Vulnerability amps apply to flat burn and item damage, raising his DoT ceiling.",
   "Enemy Dispel Magic cooldown 45->52s means his burn sticks longer before a cleanse.",
   "Haunt spirit resist +10% and bounty -5% trim his one-cycle camp clear slightly, and 8% lower base HP hurts his low-HP kiting early."
  ],
  "build_changes": [
   "Escalating Exposure gains relative value over raw spirit stacking now that amps hit flat damage.",
   "Faster health-snack respawns (180->120s) make his jungle route more forgiving; lean on them instead of early regen buys."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Napalm's initial radius goes 0.5m->0.75m so the throw connects more often; nothing else moved, still C.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Initial radius",
    "old": "0.5m",
    "new": "0.75m",
    "text": null,
    "effect": "good",
    "ability": "Napalm"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Seven",
  "in_notes": false,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [],
  "indirect_reasons": [
   "Haunts hit 30% harder and gain 10% spirit resist, so the fastest one-cycle clearer now bleeds HP and clears slower on the exact camps his identity is built on.",
   "Haunt bounty -5% and comeback souls -5% cut both his income and his catch-up lever.",
   "8% lower base HP makes his pre-AoE dive deaths more frequent.",
   "Damage-amp rework helps his Escalating Exposure/Mystic Vulnerability stacking, partially offsetting."
  ],
  "build_changes": [
   "Spirit Lifesteal and sustain become more load-bearing against the harder camps; consider taking it before the second damage item.",
   "Monster Rounds/Cultist Sacrifice farm line is worth less per camp now \u2014 do not over-invest."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Jungle got meaner and pays less \u2014 Seven's farm engine is taxed, not broken.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Vindicta",
  "in_notes": false,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.62,
  "direct_reasons": [],
  "indirect_reasons": [
   "Sharpshooter falloff +20%->+18% nerfs her late gun-poke capstone.",
   "Orb drop 45m->42m and 7% pickup cut remove the safe max-range farm that funds her.",
   "She is excluded from the +5% bullet growth per boon every other hero got \u2014 a relative loss.",
   "8% lower base HP and the Cheat Death cooldown 90->105s nerf both hurt a squishy flyer's anti-burst plan."
  ],
  "build_changes": [
   "Sharpshooter is a weaker capstone; weigh Burst Fire or a defensive slot earlier.",
   "Counterspell stays mandatory \u2014 the anti-burst items around her got worse, not better."
  ],
  "tier_before": "B",
  "tier_after": "C",
  "one_liner": "Range poke lost its item and its farm in the same patch; Vindicta slides.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Lady Geist",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.62,
  "direct_reasons": [
   "Essence Bomb damage 90->85 and spirit scaling 1.35->1.3 cut her main nuke.",
   "Essence Bomb self damage 30%->50% raises the HP cost of her own poke.",
   "Arm time 0.65s->0.8s makes the bomb easier to walk out of, and T2 +50->+45 trims the talent."
  ],
  "indirect_reasons": [
   "Mystic Reverb now counts Spellbreaker's reduction \u2014 a small hit to her post-20m burst capstone.",
   "8% lower base HP hurts a frontline bruiser's early trades, though her regen core and faster health snacks offset.",
   "Damage-amp rework raises her spirit burst ceiling."
  ],
  "build_changes": [
   "Essence Bomb is a weaker opener \u2014 lean harder on the Soul Exchange finisher and regen shell.",
   "Mystic Reverb loses value into Spellbreaker buyers; consider Tankbuster in that slot."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Bomb nerfed on every axis, but the 56.5% win rate and regen shell survive.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Damage",
    "old": "90",
    "new": "85",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Spirit scaling",
    "old": "1.35",
    "new": "1.3",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Arm time",
    "old": "0.65s",
    "new": "0.8s",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "Self damage",
    "old": "30%",
    "new": "50%",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   },
   {
    "label": "T2",
    "old": "+50 Damage",
    "new": "+45 Damage",
    "text": null,
    "effect": "bad",
    "ability": "Essence Bomb"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Wraith",
  "in_notes": true,
  "direction": "down",
  "magnitude": "major",
  "confidence": 0.68,
  "direct_reasons": [
   "Move speed 7.2m->6.8m and sprint 1.6m->1.2m gut the kiting her fire-rate gun plan runs on.",
   "Health regen 2->1 removes her lane sustain.",
   "Card Trick card generation -20% cuts her signature damage uptime.",
   "Full Auto T3 spirit scaling 0.045->0.03 trims her late scaling."
  ],
  "indirect_reasons": [
   "Dispel Magic 45->52s hits her 85%-buy sustain-gun build \u2014 one cleanse per fight now.",
   "She is excluded from the +5% bullet growth per boon, a relative loss to every other gun hero.",
   "Orb pickup range -7% and 8% lower base HP hurt her farm and her early trades."
  ],
  "build_changes": [
   "Dispel Magic is less reliable; consider Spirit Lifesteal or a cheaper defensive slot for the second anti-focus item.",
   "Card generation nerf makes Quicksilver Reload/Rapid Rounds uptime more important."
  ],
  "tier_before": "B",
  "tier_after": "C",
  "one_liner": "Move speed, sprint, health regen, card generation and Full Auto T3 scaling all cut in one patch - Wraith is benched.",
  "verdict": "bench",
  "rows": [
   {
    "label": "Move speed",
    "old": "7.2m",
    "new": "6.8m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Sprint speed",
    "old": "1.6m",
    "new": "1.2m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Health regen",
    "old": "2",
    "new": "1",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Card generation",
    "old": null,
    "new": null,
    "text": "Reduced by 20%",
    "effect": "bad",
    "ability": "Card Trick"
   },
   {
    "label": "Full Auto T3",
    "old": "+0.045 spirit",
    "new": "+0.03 spirit",
    "text": null,
    "effect": "bad",
    "ability": "Full Auto"
   }
  ],
  "change_kind": "nerf",
  "change_size": "major"
 },
 {
  "hero": "McGinnis",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Medicinal Specter bullet-blocking regression fixed \u2014 a pure fix, no power change."
  ],
  "indirect_reasons": [
   "Bullet damage growth +5% per boon lifts her gun-turret primary build.",
   "Damage-amp rework makes Mystic Vulnerability/Escalating Exposure amps apply to turret and flat damage, helping the spirit-turret line.",
   "Haunt damage +30% barely touches her \u2014 turrets clear grouped camps from cover without taking the hits.",
   "8% lower base HP hurts her early lane trades."
  ],
  "build_changes": [
   "Spirit-turret line gains a bit from the amp rework; Escalating Exposure is a better mid-game buy now."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Medicinal Specter's bullet-blocking regression is fixed; no power change, she stays B.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bullet block",
    "old": null,
    "new": null,
    "text": "Fixed regression blocking bullets",
    "effect": "neutral",
    "ability": "Medicinal Specter"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Paradox",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Kinetic Carbine max damage 125%->110% and T3 +55%->+40% cut the burst her picks convert."
  ],
  "indirect_reasons": [
   "Express Shot growth nerf and Sharpshooter falloff +20%->+18% hit her carbine-sniper core, already the weaker of her two lines.",
   "Orb drop 42m and 7% pickup cut remove her safe max-range farm.",
   "Damage-amp rework raises her ability-burst line (Mystic Burst/Tankbuster flat damage), the offset.",
   "She is excluded from the +5% bullet growth per boon."
  ],
  "build_changes": [
   "Commit to the ability-burst line (Slowing Hex/Compress Cooldown/Tankbuster) over the HVR/Express Shot crit line.",
   "Sharpshooter and Express Shot are weaker slots \u2014 do not buy both."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Carbine burst trimmed on top of her item nerfs; ability-burst is the only line left.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Max damage",
    "old": "125%",
    "new": "110%",
    "text": null,
    "effect": "bad",
    "ability": "Kinetic Carbine"
   },
   {
    "label": "T3",
    "old": "+55% max damage",
    "new": "+40% max damage",
    "text": null,
    "effect": "bad",
    "ability": "Kinetic Carbine"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Kelvin",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [
   "Arctic Beam spirit scaling 0.38->0.32, T2 +0.6->+0.5, cooldown 28->29s and slower max debuff (2->2.5s) all trim his damage/slow tool.",
   "Ice Path T3 35%->30% spirit is a small nerf; the adjacent-piece break is a wash."
  ],
  "indirect_reasons": [
   "Healing Nova spirit scaling 1.1->1.25 is a real throughput buff on his spirit-support shell.",
   "Haunt damage +30% is a relative gain for a dome/sustain healer; faster health snacks help too.",
   "8% lower base HP hurts his early lane."
  ],
  "build_changes": [
   "Healing Nova is a better buy now; Arctic Beam is a utility slow, not a damage line."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Arctic Beam trimmed, but Healing Nova and the sustain meta keep him strong.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Spirit scaling",
    "old": "0.38",
    "new": "0.32",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "T2",
    "old": "+0.6 spirit",
    "new": "+0.5 spirit",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Cooldown",
    "old": "28s",
    "new": "29s",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Max debuff",
    "old": "2s",
    "new": "2.5s",
    "text": null,
    "effect": "bad",
    "ability": "Arctic Beam"
   },
   {
    "label": "Ice Path T3",
    "old": "35% Spirit",
    "new": "30% Spirit",
    "text": null,
    "effect": "bad",
    "ability": "Ice Path"
   },
   {
    "label": "Ice Path",
    "old": null,
    "new": null,
    "text": "Adjacent pieces break together",
    "effect": "neutral",
    "ability": "Ice Path"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Haze",
  "in_notes": false,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "She is excluded from the +5% bullet growth per boon \u2014 a relative loss to every other gun hero.",
   "Orb drop 42m and 7% pickup cut hurt her farm-carry line.",
   "Capacitor shock damage 43->37 trims her Ricochet late pivot.",
   "8% lower base HP and the Cheat Death cooldown nerf hurt her survivability; richer first blood helps her roamer/ganker mode."
  ],
  "build_changes": [
   "Ricochet/Capacitor pivot is weaker \u2014 stay on the Fixation single-target core longer.",
   "Faster health snacks help her farm route more than the orb cut hurts it."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Fixation untouched, but she misses the per-boon gun growth everyone else got.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Holliday",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Ammo 10->8 is roughly a 20% magazine cut on a gun-hybrid.",
   "Bullet damage per boon 1.144->1.05 lowers her sustained gun damage.",
   "Crackshot spirit scaling 1.116->0.9 trims her pick burst."
  ],
  "indirect_reasons": [
   "She is excluded from the +5% bullet growth per boon.",
   "Richer first blood (125->175) rewards her pick-off playstyle.",
   "Damage-amp rework raises her Mystic Burst spirit burst; 8% lower base HP hurts her commit-heavy entry."
  ],
  "build_changes": [
   "Ammo cut makes reload/charge items (Extra Charge, Rapid Recharge) more important than raw damage.",
   "Crackshot scaling nerf pushes value toward the spirit-pick line over gun hybrid."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Magazine and per-boon gun damage both cut; her pick burst is thinner.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Ammo",
    "old": "10",
    "new": "8",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Bullet per boon",
    "old": "1.144",
    "new": "1.05",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Crackshot scaling",
    "old": "1.116",
    "new": "0.9",
    "text": null,
    "effect": "bad",
    "ability": "Crackshot"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Bebop",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [
   "Grapple Arm now counts as a Light Melee for Spirit Strike, Spirit Snatch, Melee Lifesteal and Lifestrike instead of granting their full Heavy Melee value, so the hook combo's item procs lose damage."
  ],
  "indirect_reasons": [
   "Orb drop range 45m->42m plus 7% smaller ground pickup range push laners closer to the wave, which is exactly the range his hook punishes.",
   "Cheat Death cooldown 90s->105s makes the anti-burst reset rarer on the carries his hook combo kills.",
   "Lady Geist and Kelvin, both listed Bebop losses, took direct nerfs (Essence Bomb 1.35->1.3 scaling and 90->85 damage; Arctic Beam 28s->29s and 0.38->0.32 scaling).",
   "Mo & Krill, who Bebop beats, gained ammo 20->25 and a Scorn barrier-heal fix."
  ],
  "build_changes": [
   "Delay Spirit Strike/Spirit Snatch relative to Headshot Booster/Headhunter; they no longer get heavy-melee value off Grapple."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Grapple Arm now counts as Light Melee for Spirit Strike, Spirit Snatch, Melee Lifesteal and Lifestrike instead of paying full Heavy Melee value, thinning the hook combo's item procs.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Grapple melee",
    "old": null,
    "new": null,
    "text": "Grapple counts as Light Melee for items",
    "effect": "bad",
    "ability": "Grapple Arm"
   }
  ],
  "change_kind": "nerf",
  "change_size": "minor"
 },
 {
  "hero": "Calico",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Leaping Slash now slashes on contact with the first hero in its path instead of after passing them, so the burst hit lands reliably.",
   "Leaping Slash T3 +90->+100 damage and 50->60% cooldown reduction on hero hit sharpen both the burst and the reset."
  ],
  "indirect_reasons": [
   "Witchmail's CDR is no longer wasted while Ava damage-locks her, turning a dead slot into a real buy.",
   "The amp rework pushes spirit-damage reductions onto flat item and ability damage, which suits her spirit-melee burst, and 8% lower base HP shortens her kill window.",
   "Three of her listed losses took direct nerfs: Lady Geist (Essence Bomb), Wraith (move speed 7.2->6.8m, Card Trick generation -20%), Paradox (Kinetic Carbine 125->110%).",
   "Tempo shift toward early conversion rewards her dive timing; Haunts hitting 30% harder punishes squishier one-cycle clearers more than her."
  ],
  "build_changes": [
   "Witchmail is now a live option through Ava instead of a wasted slot."
  ],
  "tier_before": "C",
  "tier_after": "B",
  "one_liner": "Leaping Slash lands on contact and hits harder, and three of her worst lanes got nerfed.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Hit timing",
    "old": null,
    "new": null,
    "text": "Slashes on contact with the first hero hit",
    "effect": "good",
    "ability": "Leaping Slash"
   },
   {
    "label": "T3 damage",
    "old": "+90",
    "new": "+100",
    "text": null,
    "effect": "good",
    "ability": "Leaping Slash"
   },
   {
    "label": "T3 CDR",
    "old": "50%",
    "new": "60%",
    "text": null,
    "effect": "good",
    "ability": "Leaping Slash"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Grey Talon",
  "in_notes": false,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Sharpshooter falloff 20->18% trims his gun-poke capstone in the same patch orb drop fell 45m->42m and ground pickup range lost 7%.",
   "8% lower base HP hurts an immobile flyer's lane, and the poke/siege archetype is down moderate across the systems layer.",
   "Offsetting: he is not on the excluded list, so he does get the +5% bullet damage growth per boon that Vindicta and Warden miss.",
   "Four of his listed losses were nerfed this patch: Lady Geist, Ivy, Holliday and Kelvin."
  ],
  "build_changes": [
   "Take the hybrid owl weapon half further into per-boon growth and fight at mid range instead of max range; max-range last-hitting is no longer safe."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Sharpshooter and the orb-range cut squeeze his poke, but he still gains the per-boon bullet growth.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mo & Krill",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.6,
  "direct_reasons": [
   "Ammo 20->25 extends his gun cycle by a fifth.",
   "Scorn now counts barrier-absorbed damage when converting bonus damage into healing.",
   "Combo no longer flings him away from tethered or roped targets, and Burrow passes under the Luggage Cart."
  ],
  "indirect_reasons": [
   "Holliday, a listed Mo & Krill loss, took ammo 10->8, bullet damage per boon 1.144->1.05 and Crackshot spirit scaling 1.116->0.9.",
   "Lady Geist, another listed loss, lost Essence Bomb damage 90->85 and spirit scaling 1.35->1.3.",
   "Lash, who beats him, had Death Slam's ledge and bridge geometry fixed so the slam lands more often.",
   "8% lower base HP thins his early frontline body, and Haunts hitting 30% harder taxes his jungle path."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Free ammo, a Scorn heal fix and two nerfed counters \u2014 small but all in the right direction.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Ammo",
    "old": "20",
    "new": "25",
    "text": null,
    "effect": "good",
    "ability": null
   },
   {
    "label": "Scorn healing",
    "old": null,
    "new": null,
    "text": "Counts damage absorbed by barriers",
    "effect": "good",
    "ability": "Scorn"
   },
   {
    "label": "Combo",
    "old": null,
    "new": null,
    "text": "No longer flung off tethered or roped targets",
    "effect": "good",
    "ability": "Combo"
   },
   {
    "label": "Burrow",
    "old": null,
    "new": null,
    "text": "Passes under Doorman's Luggage Cart",
    "effect": "good",
    "ability": "Burrow"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Ivy",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Health per boon cut 6% on top of the global shift of base HP into boons, so she is smaller at every boon level.",
   "Stone Form's -25s cooldown moves from T2 to T3 while the +0.75s stun moves to T2, and T3 spirit scaling drops 1.5->1.2.",
   "Air Drop's 300 barrier moves from T1 to T2 while the +32% slow moves to T1, delaying her engage protection by an upgrade."
  ],
  "indirect_reasons": [
   "Witchmail's CDR is no longer wasted while Air Drop damage-locks her, so it finally pays on her.",
   "Capacitor shock damage 43->37 lands on the late utility slot in her gun core.",
   "Health Nova spirit scaling 1.1->1.25 rewards the spirit-support line her gun-first build skips, so it widens the split rather than closing it."
  ],
  "build_changes": [
   "Take Stone Form's stun at T2 and the cooldown at T3 \u2014 the peel window arrives earlier, the uptime later.",
   "Witchmail is worth a slot now that Air Drop no longer wastes its CDR."
  ],
  "tier_before": "A",
  "tier_after": "B",
  "one_liner": "Health per boon down 6% and Air Drop's 300 barrier pushed from T1 to T2, while Stone Form's -25s cooldown moves to T3.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Stone Form T2",
    "old": "-25s Cooldown",
    "new": "+0.75s Stun Duration",
    "text": null,
    "effect": "good",
    "ability": "Stone Form"
   },
   {
    "label": "Stone Form T3",
    "old": "+0.75s Stun + spirit scaling",
    "new": "-25s Cooldown + spirit scaling",
    "text": null,
    "effect": "neutral",
    "ability": "Stone Form"
   },
   {
    "label": "T3 scaling",
    "old": "+1.5",
    "new": "+1.2",
    "text": null,
    "effect": "bad",
    "ability": "Stone Form"
   },
   {
    "label": "Air Drop T1",
    "old": "300 Barrier to Ivy",
    "new": "+32% Slow for 3s on enemies hit",
    "text": null,
    "effect": "bad",
    "ability": "Air Drop"
   },
   {
    "label": "Air Drop T2",
    "old": "+32% Slow for 3s",
    "new": "300 Barrier to Ivy",
    "text": null,
    "effect": "good",
    "ability": "Air Drop"
   },
   {
    "label": "Health per boon",
    "old": null,
    "new": null,
    "text": "Reduced by 6%",
    "effect": "bad",
    "ability": null
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Warden",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Health per boon +8% directly offsets the global shift of base HP into boons.",
   "Willpower T1 now adds +50 barrier on top of its existing effect.",
   "Last Stand hero lifesteal 75%->90% and non-hero lifesteal 10%->15%."
  ],
  "indirect_reasons": [
   "He is on the excluded list, so he does not receive the +5% bullet damage growth per boon every other hero got \u2014 a relative loss on a gun carry.",
   "The tempo shift toward early conversion works against a late gun scaler who wants the game to reach his spike.",
   "Lady Geist, a listed Warden loss, took Essence Bomb nerfs (90->85 damage, 1.35->1.3 scaling)."
  ],
  "build_changes": [
   "Last Stand at 90% hero lifesteal is now a real fight-swinging ultimate; pair it with Battle Vest/Bullet Lifesteal, which never turn off, rather than leaning pure gun stats."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "+8% health per boon, +50 barrier on Willpower T1, and Last Stand lifesteal up to 90% hero / 15% non-hero.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Willpower T1",
    "old": null,
    "new": null,
    "text": "Now also increases the barrier by +50",
    "effect": "good",
    "ability": "Willpower"
   },
   {
    "label": "Hero lifesteal",
    "old": "75%",
    "new": "90%",
    "text": null,
    "effect": "good",
    "ability": "Last Stand"
   },
   {
    "label": "Non-hero lifesteal",
    "old": "10%",
    "new": "15%",
    "text": null,
    "effect": "good",
    "ability": "Last Stand"
   },
   {
    "label": "Health per boon",
    "old": null,
    "new": null,
    "text": "Increased by 8%",
    "effect": "good",
    "ability": null
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Yamato",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Shadow Transformation no longer wastes stamina and an air dash while transforming.",
   "Shadow Transformation no longer causes issues casting her other abilities as the transformation ends."
  ],
  "indirect_reasons": [
   "Mystic Reverb now counts Spellbreaker's reduction, cutting the post-20m Tankbuster/Reverb capstone in her spirit-burst line.",
   "Four of her listed losses were nerfed: Vindicta (Sharpshooter 20->18%), Lady Geist (Essence Bomb), Ivy (health per boon -6%) and Holliday (ammo 10->8, bullet growth 1.144->1.05).",
   "8% lower base HP early cuts both ways for a dive assassin but favours whoever lands the opener, which her kit does."
  ],
  "build_changes": [
   "Against Spellbreaker buyers the Reverb finisher is less reliable; shift that gold toward raw spirit burst and Tankbuster."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Two Shadow Transformation fixes: transforming no longer wastes stamina and an air dash, and her other abilities no longer break as it ends.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Stamina",
    "old": null,
    "new": null,
    "text": "No longer wastes stamina or an air dash",
    "effect": "good",
    "ability": "Shadow Transformation"
   },
   {
    "label": "Casting",
    "old": null,
    "new": null,
    "text": "Fixed abilities breaking as it ends",
    "effect": "good",
    "ability": "Shadow Transformation"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Lash",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.65,
  "direct_reasons": [
   "Death Slam now lifts enemies on surfaces like the Patron-base bridge and no longer snags on ledges, signs and cliff edges.",
   "Flog now hits enemies hidden in Steam Vents, which still grant invisibility.",
   "He now sees which individual Death Slam latches lose line of sight during the channel."
  ],
  "indirect_reasons": [
   "Sharpshooter falloff 20->18% cuts the Gun Lash variant's capstone.",
   "Dispel Magic 45s->52s hits his situational bruiser-flex defensive slot only.",
   "Four of his five listed losses took direct nerfs: Lady Geist (Essence Bomb), Kelvin (Arctic Beam cooldown and scaling), Ivy (health per boon) and Bebop (Grapple melee value); Venator, whom he beats, got buffed.",
   "The tempo shift toward early conversion suits an initiator who wants fights now."
  ],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Death Slam now lifts enemies on bridges and ledges cleanly, Flog hits Steam Vent campers, and he sees which latches lose line of sight.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Geometry",
    "old": null,
    "new": null,
    "text": "Lifts enemies on bridges and ledges cleanly",
    "effect": "good",
    "ability": "Death Slam"
   },
   {
    "label": "Vent hits",
    "old": null,
    "new": null,
    "text": "Now hits enemies hidden in Steam Vents",
    "effect": "good",
    "ability": "Flog"
   },
   {
    "label": "LOS readout",
    "old": null,
    "new": null,
    "text": "Shows which latches lose line of sight",
    "effect": "good",
    "ability": "Death Slam"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Viscous",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.55,
  "direct_reasons": [
   "Alt Fire ammo reduced 5->4.",
   "Now has 10% headshot resist, and Puddle Punch now hits enemies under low ceilings and inside Steam Vents.",
   "Goo Ball and Splatter no longer bounce off small ledges like curbs and stairs."
  ],
  "indirect_reasons": [
   "Express Shot secondary-fire growth -10% trims the weapon half of his spirit-hybrid primary shell.",
   "Mo & Krill, a listed loss, gained ammo 20->25 and a Scorn heal fix; Lash, another listed loss, got Death Slam and Flog fixes.",
   "8% lower base HP early thins a frontline tank, and Haunts hitting 30% harder cost his non-sustain clear more than a regen kit."
  ],
  "build_changes": [
   "Splatter is now the payload; do not count on Express Shot to scale the hybrid line."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "10% headshot resist and Puddle Punch now hitting under low ceilings and in Steam Vents, offset by one fewer alt-fire shot.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Headshot resist",
    "old": null,
    "new": null,
    "text": "Now has 10% headshot resist",
    "effect": "good",
    "ability": null
   },
   {
    "label": "Alt fire ammo",
    "old": "5",
    "new": "4",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Puddle Punch",
    "old": null,
    "new": null,
    "text": "Hits under low ceilings and in Steam Vents",
    "effect": "good",
    "ability": "Puddle Punch"
   },
   {
    "label": "Goo Ball",
    "old": null,
    "new": null,
    "text": "No longer bounces off curbs like a wall",
    "effect": "good",
    "ability": "Goo Ball"
   },
   {
    "label": "Splatter",
    "old": null,
    "new": null,
    "text": "No longer bounces off small ledges",
    "effect": "neutral",
    "ability": "Splatter"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Pocket",
  "in_notes": false,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [],
  "indirect_reasons": [
   "Dispel Magic 45s->52s removes the second cleanse from the cloak-skirmish shell that bails him out of an all-in.",
   "Majestic Leap can no longer be reactivated while Cursed, cutting his escape exactly when the CC lands.",
   "Spirit Burn debuff duration 8s->7s trims his Affliction build's late slot.",
   "Comeback souls cut ~5% with a richer first kill erodes the slow-economy ramp that had him rising, even as the amp rework and 8% lower base HP favour his burst.",
   "Venator, who beats him, gained Gutshot 23s->20s and a T3 pure damage amp."
  ],
  "build_changes": [
   "Treat Dispel Magic as a one-per-fight tool and add a second defensive slot (Witchmail or Spirit Shielding) instead of relying on the cleanse."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Three of his four bail-out tools got worse in the patch that also trimmed comeback souls.",
  "verdict": "bench",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Mirage",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Dust Devil's cooldown now starts immediately instead of waiting for the T3 recast, and it resumes after Paradox's Kinetic Carbine rather than freezing.",
   "Traveler's alt-cast now targets his healing area."
  ],
  "indirect_reasons": [
   "Dispel Magic 45s->52s hits an item in his 80-96% core, and his only listed anti-CC answer is now one per fight.",
   "Tempo shift toward early conversion and souls sitting off lanes keep punishing a slow split-pusher.",
   "8% lower base HP plus 10% stronger troopers make his thin lane worse.",
   "Mo & Krill, the silence-lock tank he already loses to, gained ammo 20->25 and a Scorn barrier-heal fix."
  ],
  "build_changes": [
   "Treat Dispel Magic as a single-use slot at 52s; consider Spirit Shielding for the second anti-CC need."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Dust Devil's cooldown now starts immediately and resumes after Kinetic Carbine, and Traveler's alt-cast targets his healing area.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Cooldown",
    "old": null,
    "new": null,
    "text": "Starts immediately, resumes after time-stop",
    "effect": "good",
    "ability": "Dust Devil"
   },
   {
    "label": "Alt-cast",
    "old": null,
    "new": null,
    "text": "Targets your healing area",
    "effect": "good",
    "ability": "Traveler"
   },
   {
    "label": "Change",
    "old": null,
    "new": null,
    "text": "Mirage: Dust Devil - Fixed the cooldown not starting until the T3 recast was used or expired",
    "effect": "neutral",
    "ability": null
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Vyper",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Bullet damage growth per boon rises 5% for every hero except Haze, Holliday, Venator, Vindicta, Warden and Wraith \u2014 Vyper is not on that list, so she closes the late gun curve on her own archetype.",
   "Her listed counter Apollo lost Riposte's bullet trigger and the disarm, and Flawless Advance went 26s->30s, so close-range gun pressure is punished less.",
   "The 45m->42m orb drop and 7% pickup-range cut hurt edge-farming poke more than her Close Quarters opener.",
   "Permanent Buff Container Bullet Resist tiers rise to 0.5/1/1.5%, taxing her damage type all game; troopers hit heroes 10% harder, which makes her early dives costlier."
  ],
  "build_changes": [
   "Play in-wave: the range and orb changes don't touch the Close Quarters/Rapid Rounds brawl, so don't pivot to poke items."
  ],
  "tier_before": "D",
  "tier_after": "C",
  "one_liner": "Gains the per-boon gun growth the six dedicated carries were excluded from, and Apollo can no longer disarm her.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Sinclair",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Vexing Bolt no longer does reduced damage to objectives, which restores the structure pressure the 10-05 cut removed."
  ],
  "indirect_reasons": [
   "The damage-amp rework makes amps apply to flat ability and item damage, lifting a burst caster's ceiling, and 8% lower base HP lets his burst kill earlier.",
   "The Spellslinger/Radiant Regeneration charge re-pointing went to Danny, Mina, Solomon, Venator and Violet \u2014 not him, so his kit gains nothing from that redistribution.",
   "His counters in the measured data are divers (Lash, Yamato, Calico); none of them were trimmed this patch."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Vexing Bolt is back to full objective damage, but the 10-05 kit-steal nerfs still cap him.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Objectives",
    "old": null,
    "new": null,
    "text": "No longer reduced damage to objectives",
    "effect": "good",
    "ability": "Vexing Bolt"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Mina",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.7,
  "direct_reasons": [
   "Love Bites bonus-damage spirit scaling cut 1.85->1.5 is roughly a fifth off her main burst nuke, only partly repaid by T2's new +0.35 scaling.",
   "Base health regen 2->1.5 and Sanguine Retreat T3 range 4m->3m trim the sustain and reach her dive needs.",
   "Rake's heal on kill now scales with Heal Amp (buff), but the T3 recast-delay fix removes the free faster 2nd->3rd cast (nerf)."
  ],
  "indirect_reasons": [
   "Dispel Magic 45s->52s hits the ~96-100% dispel backbone she uses to clear the CC that ends her dive.",
   "Sanguine Retreat's recast now grants charges on Spellslinger/Radiant Regeneration, feeding her ability cycle \u2014 the one real gain.",
   "Spirit Burn 8s->7s trims her minority gun-weave path, and Mystic Reverb is now correctly cut by Spellbreaker.",
   "Apollo \u2014 a listed 42% loss \u2014 lost Riposte's immobilize and disarm, softening that lane a little."
  ],
  "build_changes": [
   "Level Love Bites T2 (+0.35 scaling) before other talents to claw back the cut.",
   "Value charge items (Spellslinger/Radiant Regeneration) now that Sanguine Retreat recast grants charges."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Love Bites scaling 1.85->1.5 cuts her burst, base regen drops 2->1.5, and Sanguine Retreat's T3 range 4m->3m.",
  "verdict": "bench",
  "rows": [
   {
    "label": "Scaling",
    "old": "1.85",
    "new": "1.5",
    "text": null,
    "effect": "bad",
    "ability": "Love Bites"
   },
   {
    "label": "T2",
    "old": null,
    "new": null,
    "text": "Also +0.35 spirit scaling",
    "effect": "good",
    "ability": "Love Bites"
   },
   {
    "label": "Base regen",
    "old": "2",
    "new": "1.5",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "T3 range",
    "old": "+4m",
    "new": "+3m",
    "text": null,
    "effect": "bad",
    "ability": "Sanguine Retreat"
   },
   {
    "label": "Reload",
    "old": null,
    "new": null,
    "text": "Can reload while holding bonus bullets",
    "effect": "good",
    "ability": "Sanguine Retreat"
   },
   {
    "label": "Recast delay",
    "old": null,
    "new": null,
    "text": "2nd to 3rd cast now has delay",
    "effect": "bad",
    "ability": "Sanguine Retreat"
   },
   {
    "label": "Rake heal",
    "old": null,
    "new": null,
    "text": "Heal on kill scales with Heal Amp",
    "effect": "good",
    "ability": "Rake"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Drifter",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [],
  "indirect_reasons": [
   "Kelvin \u2014 his worst measured lane at 39% \u2014 lost Arctic Beam spirit scaling 0.38->0.32, T2 0.6->0.5, +1s cooldown and Ice Path T3 35->30%.",
   "Ivy, a listed 42% loss, is down 6% health per boon.",
   "Haunts hit 30% harder with +5% bullet and +10% spirit resist, which is a sustain check his Melee Lifesteal/Spirit Strike shell passes and squishier clearers do not.",
   "Heavy melee now resolves immediately when immobilized, protecting his heavy-melee crate access; Melee Lifesteal and Stalker were untouched."
  ],
  "build_changes": [
   "Keep the spirit-melee core; the anti-heal variant stays a soft pick because one Healbane source is already enough."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Nothing direct, but Kelvin and Ivy \u2014 two of his worst lanes \u2014 both got trimmed while the jungle got harder in his favour.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Venator",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.65,
  "direct_reasons": [
   "Hex-Lined Snap Trap can no longer be destroyed until armed and is no longer destroyed by weapon-damage abilities, which deletes the Graves trap-clearing counter that cost him a tier.",
   "Melee Resist now includes Bullet Resist gained from boons, paying his Battle Vest/Bullet Lifesteal bruiser shell.",
   "Gutshot cooldown 23s->20s plus ledge-grab, Steam Vent and wall-stun fixes, and Consecrating Grenade/Snap Trap no longer snag on curbs and stairs.",
   "Rejuvenator bounty is now split evenly across the team instead of going to whoever punches the crystal \u2014 a personal income cut."
  ],
  "indirect_reasons": [
   "Graves, the hero whose gun ate his traps, also took 5% less fire rate and 6.7m->6.5m move speed.",
   "Abrams' Shoulder Charge slow fix and Billy's Blasted bullet-amp fix sharpen two measured losses (37% and 43%).",
   "The Sharpshooter falloff +20%->18% and the 42m orb drop hurt his listed Vindicta loss (42%) more than they hurt him."
  ],
  "build_changes": [
   "Traps are now safe to pre-place into Graves and weapon-damage abilities; stop holding them for fight setup.",
   "Keep the Battle Vest/Bullet Lifesteal shell \u2014 the Melee Resist fix finally pays the bullet resist you already buy."
  ],
  "tier_before": "D",
  "tier_after": "C",
  "one_liner": "Traps can't be pre-destroyed by weapons any more, so his Graves counter is gone and he gets his first real buff in months.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Arming",
    "old": null,
    "new": null,
    "text": "Not destructible before arming",
    "effect": "good",
    "ability": "Hex-Lined Snap Trap"
   },
   {
    "label": "Destroy",
    "old": null,
    "new": null,
    "text": "Immune to weapon-damage abilities",
    "effect": "good",
    "ability": "Hex-Lined Snap Trap"
   },
   {
    "label": "T3",
    "old": null,
    "new": null,
    "text": "Now amplifies your pure damage",
    "effect": "good",
    "ability": "Hex-Lined Snap Trap"
   },
   {
    "label": "Melee Resist",
    "old": null,
    "new": null,
    "text": "Now includes boon Bullet Resist",
    "effect": "good",
    "ability": null
   },
   {
    "label": "Cooldown",
    "old": "23s",
    "new": "20s",
    "text": null,
    "effect": "good",
    "ability": "Gutshot"
   },
   {
    "label": "Ledge grab",
    "old": null,
    "new": null,
    "text": "Grab breaks before knockback",
    "effect": "good",
    "ability": "Gutshot"
   },
   {
    "label": "Bounces",
    "old": null,
    "new": null,
    "text": "No longer bounces off curbs",
    "effect": "good",
    "ability": "Consecrating Grenade"
   },
   {
    "label": "Rejuv bounty",
    "old": null,
    "new": null,
    "text": "Split evenly across the team",
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Change",
    "old": null,
    "new": null,
    "text": "Venator: Hex-Lined Snap Trap - T3 now amplifies your pure damage",
    "effect": "neutral",
    "ability": null
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "The Doorman",
  "in_notes": true,
  "direction": "down",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Doorway's second-door placement outline now stays visible while the first door waits, a real usability gain for the kidnap line.",
   "Luggage Cart no longer vanishes when it touches a Paradox Time Wall (fix)."
  ],
  "indirect_reasons": [
   "Door Recall no longer grants a charge on Spellslinger/Radiant Regeneration, cutting charge uptime on the Bell spam he builds toward.",
   "Vortex Web and Slowing Hex got tooltips only \u2014 his two worst-WR buys (45.1%, 45.3%) are unchanged in power.",
   "Nothing in the systems layer moves his delayed engage; tempo punishes setup heroes harder, not less."
  ],
  "build_changes": [
   "Stop buying charge items for the Bell rotation \u2014 Door Recall no longer feeds them."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Doorway's second-door outline now stays visible while the first door waits, and Luggage Cart no longer vanishes on a Paradox Time Wall.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Doorway",
    "old": null,
    "new": null,
    "text": "Second-door outline always visible",
    "effect": "good",
    "ability": "Doorway"
   },
   {
    "label": "Time Wall",
    "old": null,
    "new": null,
    "text": "Cart survives Paradox Time Wall",
    "effect": "neutral",
    "ability": "Luggage Cart"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Billy",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Blasted's bullet damage amp now applies against barriers and no longer skips every other bullet at low weapon damage \u2014 a straight DPS fix on his gun half.",
   "Bashdown now resolves the slam faster when he is immobilized, matching the global heavy-melee change.",
   "Rising Ram resumes the charge after Kinetic Carbine's Time-Stop instead of freezing in place (fix)."
  ],
  "indirect_reasons": [
   "His listed Holliday loss took ammo 10->8 and bullet damage per boon 1.144->1.05.",
   "He is not one of the six excluded gun carries, so he gains the +5% per-boon bullet growth; Buff Container Bullet Resist rising to 1.5% per stack cuts back against it.",
   "Haunt damage +30% favours a frontline that trades HP over one that one-cycles camps."
  ],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Blasted's bullet amp now actually works on every bullet and against barriers \u2014 a straight DPS fix.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Barriers",
    "old": null,
    "new": null,
    "text": "Bullet amp now works vs barriers",
    "effect": "good",
    "ability": "Blasted"
   },
   {
    "label": "Low damage",
    "old": null,
    "new": null,
    "text": "Amp no longer skips bullets",
    "effect": "good",
    "ability": "Blasted"
   },
   {
    "label": "Immobilized",
    "old": null,
    "new": null,
    "text": "Slam resolves faster",
    "effect": "good",
    "ability": "Bashdown"
   },
   {
    "label": "Time-Stop",
    "old": null,
    "new": null,
    "text": "Charge resumes after Time-Stop",
    "effect": "good",
    "ability": "Rising Ram"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Graves",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Cycle rate up 5% means 5% less fire rate on a gun carry, and move speed 6.7m->6.5m trims the kiting she needs to reach her ~25-minute window.",
   "Ghouls do 25% less damage to objectives, cutting her split-push line.",
   "Split Shot's weapon damage bonus on multi-hero hits is now granted (fix/buff)."
  ],
  "indirect_reasons": [
   "Her unique utility into Venator is gone: his traps can no longer be destroyed by weapon-damage abilities and cannot be destroyed before arming.",
   "Her listed Holliday and Lady Geist losses both lost damage (ammo 10->8, per-boon bullet 1.144->1.05; Essence Bomb 90->85).",
   "Haunts hit 30% harder with +5%/+10% resists, which taxes a low-HP crate-and-camp route."
  ],
  "build_changes": [
   "Lean the summoner core (Echo Shard, Superior Duration) \u2014 ghouls are no longer an objective tool, so value them for fights only."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "5% less fire rate, 6.7m->6.5m move speed and 25% weaker ghouls on objectives; still strong, no longer the best gun.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Fire rate",
    "old": null,
    "new": null,
    "text": "5% slower cycle rate",
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Move speed",
    "old": "6.7m",
    "new": "6.5m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Ghouls",
    "old": null,
    "new": null,
    "text": "25% less damage to objectives",
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Split Shot",
    "old": null,
    "new": null,
    "text": "Bonus applies on multi-hero hits",
    "effect": "good",
    "ability": null
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Apollo",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.6,
  "direct_reasons": [
   "Riposte no longer triggers off bullets \u2014 only abilities and items \u2014 so gun carries stop eating a Pommel Hit; bullets are merely reflected during the window.",
   "Pommel Hit is now a knockup plus 50% slow and 2s stamina lock instead of an immobilize, and the disarm and melee-resist shred are gone: he loses the hard-CC window and the gun-carry punish.",
   "Pommel Hit gains 100 + 1.5 spirit flat damage, Riposte now deflects ability damage, and only the enemy who hit you can be pommelled.",
   "Flawless Advance cooldown 26s->30s, Riposte T1 -8s->-9s, Riposte T2 swapped from melee resist/immobilize duration to +100 damage/+1s debuff; Disengaging Sigil 12s->11s with its cooldown now starting immediately."
  ],
  "indirect_reasons": [
   "8% lower base HP shortens the burst window he has to survive before Riposte is back.",
   "His listed Holliday loss took ammo 10->8 and bullet damage per boon 1.144->1.05; his listed Lady Geist loss took a small Essence Bomb trim."
  ],
  "build_changes": [
   "Buy spirit power: the new Pommel Hit is 100 + 1.5 spirit flat damage, which the old kit never gave him.",
   "Riposte T2 is now damage/duration, not melee-resist shred \u2014 don't level it expecting the tank-bruiser trade."
  ],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Riposte no longer punishes gunfire and the disarm/immobilize is gone; in exchange he gets 100+1.5 spirit damage and ability deflect.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Bullets",
    "old": null,
    "new": null,
    "text": "No longer triggers off bullets",
    "effect": "bad",
    "ability": "Riposte"
   },
   {
    "label": "Reflect",
    "old": null,
    "new": null,
    "text": "Reflects all bullets during window",
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "Deflect",
    "old": null,
    "new": null,
    "text": "Deflects ability damage and returns Pommel Hit",
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "Pommel CC",
    "old": null,
    "new": null,
    "text": "Knockup and 50% slow, no immobilize",
    "effect": "bad",
    "ability": "Riposte"
   },
   {
    "label": "Pommel damage",
    "old": null,
    "new": null,
    "text": "100 + 1.5 spirit on impact",
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "T1",
    "old": "-8s cooldown",
    "new": "-9s cooldown",
    "text": null,
    "effect": "good",
    "ability": "Riposte"
   },
   {
    "label": "T2",
    "old": "-25% melee resist, +0.7s immobilize",
    "new": "+100 damage, +1s debuff",
    "text": null,
    "effect": "neutral",
    "ability": "Riposte"
   },
   {
    "label": "Cooldown",
    "old": "26s",
    "new": "30s",
    "text": null,
    "effect": "bad",
    "ability": "Flawless Advance"
   },
   {
    "label": "Cooldown",
    "old": "12s",
    "new": "11s",
    "text": null,
    "effect": "good",
    "ability": "Disengaging Sigil"
   },
   {
    "label": "Change",
    "old": null,
    "new": null,
    "text": "Apollo: Disengaging Sigil - Fixed the cooldown not starting until the T3 recast was used or expired",
    "effect": "neutral",
    "ability": null
   }
  ],
  "change_kind": "rework",
  "change_size": "moderate"
 },
 {
  "hero": "Rem",
  "in_notes": false,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.45,
  "direct_reasons": [],
  "indirect_reasons": [
   "Healing Nova spirit scaling 1.1->1.25 is throughput on the spirit-stacking heal build he actually runs.",
   "Haunts hit 30% harder, raising the value of his percent-max-HP heal on the farm route, though health snacks respawning 180s->120s cheapen part of his job.",
   "His listed 34% Lady Geist loss took a small Essence Bomb trim (90->85 damage, 1.35->1.3 scaling).",
   "The Spellslinger/Radiant Regeneration charge re-pointing went to Danny, Mina, Solomon, Venator and Violet \u2014 not him."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Healing Nova scaling 1.1->1.25 is the only direct touch; the harsher jungle raises his sustain value.",
  "verdict": "watch",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Silver",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Lycan Claws and Go For The Throat now hit invisible enemies and Tail Whack hits targets inside Steam Vents \u2014 fix-driven, but they remove real whiffs on her two damage tools.",
   "Boot Kick resumes after Paradox's Kinetic Carbine Time-Stop instead of dying in place."
  ],
  "indirect_reasons": [
   "She is not on the excluded gun-carry list, so she receives the +5% bullet damage growth per boon on the Stalker/Point Blank/Grit gun-tank shell.",
   "Three of her five listed losing lanes got direct nerfs: Lady Geist (Essence Bomb 90->85, scaling 1.35->1.3), Holliday (ammo 10->8, bullet damage per boon 1.144->1.05) and Mina (Love Bites 1.85->1.5, regen 2->1.5).",
   "Bebop's Grapple Arm now counts as a Light Melee for item procs instead of full heavy value, trimming the burst of another listed loss.",
   "The 8% base HP cut lands on a frontline that trades early, but her Restorative Shot/Melee Lifesteal sustain core is untouched and faster health snacks cover the lane."
  ],
  "build_changes": [
   "No swap forced: none of her slots moved. Just note her late gun curve now improves per boon where the pure carries' does not, so extend fights rather than rush them."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Fix-only notes: Lycan Claws and Go For The Throat now connect on invisible targets, Tail Whack hits Steam Vents, and Boot Kick resumes after Kinetic Carbine.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Invis targets",
    "old": null,
    "new": null,
    "text": "Lycan Claws now hits invisible enemies",
    "effect": "good",
    "ability": "Lycan Claws"
   },
   {
    "label": "Invis targets",
    "old": null,
    "new": null,
    "text": "Go For The Throat now hits invisible enemies",
    "effect": "good",
    "ability": "Go For The Throat"
   },
   {
    "label": "Steam Vents",
    "old": null,
    "new": null,
    "text": "Tail Whack now hits enemies in vents",
    "effect": "good",
    "ability": "Tail Whack"
   },
   {
    "label": "Time-Stop",
    "old": null,
    "new": null,
    "text": "Boot Kick resumes after Kinetic Carbine",
    "effect": "good",
    "ability": "Boot Kick"
   },
   {
    "label": "Tooltip",
    "old": null,
    "new": null,
    "text": "Bola lists disabled and interrupted abilities",
    "effect": "neutral",
    "ability": "Entangling Bola"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Celeste",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Radiant Daggers' spirit amp now applies to flat Spirit Damage (Stalker and similar), a genuine damage fix on the ability her whole burst window runs through.",
   "Light Eater now hits enemies hidden in Steam Vents."
  ],
  "indirect_reasons": [
   "The amp rework makes amps apply to all weapon, melee and spirit damage including flat item/ability damage, and 8% base HP off every hero raises her one-rotation kill ceiling.",
   "Cheat Death 90->105s and Dispel Magic 45->52s remove anti-burst and anti-CC answers from the targets she dives.",
   "Her highest-WR item, Witchmail (60.6%), is untouched \u2014 the Air Drop/Ava CDR fix does not change her but nothing takes the slot away.",
   "Harder Haunts (30% more ability damage, 5% less bounty) keep the jungle closed to a low-HP caster with no camp route."
  ],
  "build_changes": [
   "Keep Spirit Lifesteal + Torment Pulse as the sustain layer; the amp fix means spirit-side item damage now scales with her amp, so spirit buys are slightly better than raw regen."
  ],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Radiant Daggers' amp now applies to flat spirit damage (Stalker etc.) and Light Eater hits targets inside Steam Vents - two fixes, no numbers moved.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Amp fix",
    "old": null,
    "new": null,
    "text": "Spirit amp now applies to flat spirit damage",
    "effect": "good",
    "ability": "Radiant Daggers"
   },
   {
    "label": "Steam Vents",
    "old": null,
    "new": null,
    "text": "Now hits enemies hidden in vents",
    "effect": "good",
    "ability": "Light Eater"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
 },
 {
  "hero": "Rat King",
  "in_notes": true,
  "direction": "up",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [
   "Rule, Ratannia! knockup duration +35% and banner move speed 4m->5m \u2014 the ult he uses to force hub fights gets longer lockdown and faster engage.",
   "Royal Pestments T2 bullet return 15%->20%, plus the T3 fix so it works against >250-damage shotgun hits."
  ],
  "indirect_reasons": [
   "He is not on the excluded list, so his Monster Rounds/High-Velocity Rounds/Opening Rounds gun-bruiser shell gets the +5% bullet damage growth per boon.",
   "Heavy crates drop from 46+3.6/minute to 36+4.0/minute \u2014 his 116-heavy-melee route of guaranteed ~58-soul crates pays about 12% less until the ~25-minute crossover.",
   "Kelvin, one of the sustain supports that blanks his damage window, lost Arctic Beam spirit scaling (0.38->0.32, T2 0.6->0.5) and a second of cooldown.",
   "Haunts hit 30% harder, which a 800-HP regen frontline absorbs better than the squishy clearers he contests camps against."
  ],
  "build_changes": [
   "Stop opening with crate sweeps: value the lane and Haunt income first and treat heavy crates as a post-25-minute income line.",
   "Fill a vitality/heal slot (Extra Health/Fortitude) sooner than before \u2014 the base-HP cut thins the opening he used to win outright."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Longer knockup and a faster banner on the ult he uses to force hub fights; Pestments T2 bullet return up to 20% plus the >250-damage shotgun fix.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Ult move speed",
    "old": "4m",
    "new": "5m",
    "text": null,
    "effect": "good",
    "ability": "Rule, Ratannia!"
   },
   {
    "label": "Knockup",
    "old": null,
    "new": null,
    "text": "Duration increased by 35%",
    "effect": "good",
    "ability": "Rule, Ratannia!"
   },
   {
    "label": "T2",
    "old": "15%",
    "new": "20%",
    "text": null,
    "effect": "good",
    "ability": "Royal Pestments"
   },
   {
    "label": "T3 fix",
    "old": null,
    "new": null,
    "text": "Now works vs >250-damage shotgun hits",
    "effect": "good",
    "ability": "Royal Pestments"
   }
  ],
  "change_kind": "buff",
  "change_size": "moderate"
 },
 {
  "hero": "Baba",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.45,
  "direct_reasons": [
   "Spirit resist scaling 0.05->0.02 is the third straight cut to the resist wall that carries her bruiser play.",
   "Threadsap duration 16s->10s with T2 +8s->+6s costs most of her sustained window; the 8->12 spirit damage per bullet only partly repays it.",
   "Granny Long Legs got worse where it matters \u2014 getting parried now stuns her, heavy melee no longer hits through walls, and melee cooldowns match normal melees (heavy only 0.1s faster).",
   "Feed The Birds is the offset: max damage 450->650 and range 18m->20m, but time-to-max 3.5s->4s and the pigeon is blocked by invulnerable/unstoppable targets."
  ],
  "indirect_reasons": [
   "Two of her listed counters were nerfed directly: Kelvin (Arctic Beam scaling 0.38->0.32, cooldown 28->29s) and Holliday (ammo 10->8, bullet damage per boon 1.144->1.05, Crackshot scaling 1.116->0.9).",
   "Her whole core is untouched by the item patch \u2014 Spiritual Overflow is tooltip-only, so nothing she buys moved.",
   "8% base HP off everyone thins her early brawl, but 30%-harder Haunts are survivable for a regen-melee clearer, unlike the squishy one-cycle clearers."
  ],
  "build_changes": [
   "Buy duration/cooldown uptime (Duration Extender, Compress Cooldown) over more spirit \u2014 your damage window is shorter, not smaller.",
   "Watch the brew icons now that segments are always colored and hold the cast for the brew you need; do not open blind."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Ult now hits for 650, but her resist wall and Threadsap duration got cut again \u2014 weaker, still the top win rate.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Spirit resist",
    "old": "0.05",
    "new": "0.02",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Move speed",
    "old": "6.5m",
    "new": "6.4m",
    "text": null,
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Duration",
    "old": "16s",
    "new": "10s",
    "text": null,
    "effect": "bad",
    "ability": "Threadsap"
   },
   {
    "label": "Duration T2",
    "old": "+8s",
    "new": "+6s",
    "text": null,
    "effect": "bad",
    "ability": "Threadsap"
   },
   {
    "label": "Damage per bullet",
    "old": "8",
    "new": "12",
    "text": null,
    "effect": "good",
    "ability": "Threadsap"
   },
   {
    "label": "Parried",
    "old": null,
    "new": null,
    "text": "Getting parried now stuns you",
    "effect": "bad",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Wall hits",
    "old": null,
    "new": null,
    "text": "Heavy melee no longer hits through walls",
    "effect": "bad",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Melee timing",
    "old": null,
    "new": null,
    "text": "Heavy melee 0.1s faster, cooldowns match normal",
    "effect": "neutral",
    "ability": "Granny Long Legs"
   },
   {
    "label": "Range",
    "old": "18m",
    "new": "20m",
    "text": null,
    "effect": "good",
    "ability": "Feed The Birds"
   },
   {
    "label": "Max damage",
    "old": "450",
    "new": "650",
    "text": null,
    "effect": "good",
    "ability": "Feed The Birds"
   },
   {
    "label": "Time to max",
    "old": "3.5s",
    "new": "4s",
    "text": null,
    "effect": "bad",
    "ability": "Feed The Birds"
   },
   {
    "label": "Pigeon",
    "old": null,
    "new": null,
    "text": "Blocked by invulnerable or unstoppable targets",
    "effect": "bad",
    "ability": "Feed The Birds"
   },
   {
    "label": "Channel UI",
    "old": null,
    "new": null,
    "text": "Shows lost lock-ons and range",
    "effect": "good",
    "ability": "Feed The Birds"
   },
   {
    "label": "Zipline",
    "old": null,
    "new": null,
    "text": "Brew can be started on a zipline",
    "effect": "good",
    "ability": "Baba's Brew"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "moderate"
 },
 {
  "hero": "Solomon",
  "in_notes": true,
  "direction": "up",
  "magnitude": "minor",
  "confidence": 0.4,
  "direct_reasons": [
   "Setup Bishop T2 now opens the second-bishop recast window without a recall \u2014 more double-bishop uptime on the ability that is now his damage.",
   "Rook Battery no longer disappears on Paradox Time Wall or Violet's Living Ink, and rooks reflect off heavy crates instead of being destroyed."
  ],
  "indirect_reasons": [
   "Move King and Move Piece now grant Spellslinger/Radiant Regeneration charges, a charge-item line his kit could not cycle before.",
   "Both of his listed losing lanes got stronger, not weaker: Rat King (+35% knockup, 4m->5m banner speed) and Celeste (amp now hits flat spirit damage).",
   "The amp rework pushing amps onto flat ability and item damage helps a caster whose damage is ability-flat, but 8% base HP off and +10% trooper damage make his HVR/Opening Rounds lane crutch worse."
  ],
  "build_changes": [
   "If you were skipping charge items, Spellslinger is now testable off Move King/Move Piece \u2014 but keep Superior Cooldown/Greater Expansion as the backbone and skip the gun-lane path."
  ],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Rooks survive Time Wall, Living Ink and heavy crates, and Setup Bishop T2 opens the second-bishop recast without a recall - fix-driven, no numbers moved.",
  "verdict": "watch",
  "rows": [
   {
    "label": "T2 recast",
    "old": null,
    "new": null,
    "text": "Second bishop without recalling",
    "effect": "good",
    "ability": "Setup Bishop"
   },
   {
    "label": "Rook durability",
    "old": null,
    "new": null,
    "text": "Survives Time Wall/Ink, reflects off crates",
    "effect": "good",
    "ability": "Rook Battery"
   },
   {
    "label": "Change",
    "old": null,
    "new": null,
    "text": "Solomon: Setup Bishop - Upgrading to T2 with a bishop already deployed now opens the recast window for the second bishop instead of requiring a recall",
    "effect": "neutral",
    "ability": null
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Deadman Danny",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [
   "Strix Salvo cooldown 25s->26s and spirit scaling 0.681->0.62 is a third consecutive cut to his main mark damage.",
   "Chimera Mk1 explosion radius 8m->6.5m shrinks the overheat-dive AoE by roughly a fifth on a kit that dives into groups.",
   "Jetpack keeps momentum slightly better but switches direction less in air; the Jettison Fuel fix lets it actually trigger Spellslinger/Radiant Regeneration."
  ],
  "indirect_reasons": [
   "8% base HP off every hero is worst for a 730-HP flyer who has to commit to land his marks, and a whiffed dive still costs the 35s+ respawn.",
   "Charge items are now a real line (both Jettison Fuel and Strix Salvo grant charges), but Radiant Regeneration's 10-30 gutting caps how much that pays.",
   "Express Shot's secondary-fire growth cut trims his hybrid charged-shot variant; Indomitable now blocks Baba's pigeon transformation and he is its only listed buyer \u2014 niche upside."
  ],
  "build_changes": [
   "Lean into the spirit mark build with Spellslinger charges rather than the Express Shot hybrid.",
   "Aim Chimera Mk1 as a single-target overheat hit \u2014 6.5m no longer clips a stacked team."
  ],
  "tier_before": "S",
  "tier_after": "A",
  "one_liner": "Third straight Strix scaling cut plus a 6.5m Chimera radius \u2014 the dive still marks, it just finishes less.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Cooldown",
    "old": "25s",
    "new": "26s",
    "text": null,
    "effect": "bad",
    "ability": "Strix Salvo"
   },
   {
    "label": "Spirit scaling",
    "old": "0.681",
    "new": "0.62",
    "text": null,
    "effect": "bad",
    "ability": "Strix Salvo"
   },
   {
    "label": "Radius",
    "old": "8m",
    "new": "6.5m",
    "text": null,
    "effect": "bad",
    "ability": "Chimera Mk1"
   },
   {
    "label": "Overheat",
    "old": null,
    "new": null,
    "text": "Shorter air return after impact",
    "effect": "neutral",
    "ability": "Chimera Mk1"
   },
   {
    "label": "Jetpack",
    "old": null,
    "new": null,
    "text": "Slightly more momentum preserved",
    "effect": "good",
    "ability": null
   },
   {
    "label": "Jetpack",
    "old": null,
    "new": null,
    "text": "Less mid-air direction switching",
    "effect": "neutral",
    "ability": null
   },
   {
    "label": "Charges",
    "old": null,
    "new": null,
    "text": "Jettison Fuel now triggers charge items",
    "effect": "good",
    "ability": "Jettison Fuel"
   },
   {
    "label": "Indicator",
    "old": null,
    "new": null,
    "text": "Low-HP enemies show a health bar",
    "effect": "good",
    "ability": "Close The Deal"
   },
   {
    "label": "Change",
    "old": null,
    "new": null,
    "text": "Deadman Danny: Chimera Mk1 - Reduced distance that Danny returns to the air after impacting an enemy while overheating",
    "effect": "neutral",
    "ability": null
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Nurse Harrow",
  "in_notes": true,
  "direction": "down",
  "magnitude": "moderate",
  "confidence": 0.55,
  "direct_reasons": [
   "Bullet velocity -30% with a steeper long-range falloff (tagged neutral, but it is a hit for a marksman who stacks gun damage into charges).",
   "Leech Therapy projectile speed -15% makes her heal/damage leech easier to sidestep."
  ],
  "indirect_reasons": [
   "Healing Needles no longer grants a Spellslinger/Radiant Regeneration charge, removing a charge cycle from her ability uptime.",
   "She is not on the excluded list, so she does get the +5% bullet damage growth per boon \u2014 a partial offset that keeps the Titanic mag-dump close-range build live.",
   "8% base HP off everyone is worst for her 0-regen, 730-HP frame, though health snacks respawning 180s->120s blunts the lane tax."
  ],
  "build_changes": [
   "Play closer: the velocity cut pushes the Titanic Magazine mag-dump over long-range poke, and don't value Ricochet for reach any more.",
   "Lean on Superior Cooldown/Duration ability uptime instead of the charge-item cycle Healing Needles can no longer feed."
  ],
  "tier_before": "A",
  "tier_after": "B",
  "one_liner": "-30% bullet velocity is the real note: a marksman-healer who now has to fight closer to land anything.",
  "verdict": "watch",
  "rows": [
   {
    "label": "Bullet velocity",
    "old": null,
    "new": null,
    "text": "-30%, steeper long-range falloff",
    "effect": "bad",
    "ability": null
   },
   {
    "label": "Projectile speed",
    "old": null,
    "new": null,
    "text": "-15% projectile speed",
    "effect": "bad",
    "ability": "Leech Therapy"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 }
]

## Item analysis

{
 "items": [
  {
   "item": "Express Shot",
   "direction": "nerf",
   "magnitude": "moderate",
   "summary": "Second straight cut to the per-boon growth on secondary fire, so this is a late-scaling loss on a pick-damage item, not a lane loss. Paradox's carbine crit line already lost to her ability-burst line on 10-30; this widens that gap, and Viscous's hybrid shell loses its late poke scaling while his Splatter numbers were the thing that got buffed.",
   "affected_heroes": [
    {
     "hero": "Paradox",
     "relationship": "core",
     "effect": "down",
     "why": "Express Shot sits in her primary carbine-sniper core, which the KB already says is outranked by Slowing Hex/Compress Cooldown ability burst."
    },
    {
     "hero": "Viscous",
     "relationship": "core",
     "effect": "down",
     "why": "Express Shot is in his primary spirit-hybrid shell; the growth cut trims the weapon half while Splatter carries the kit."
    },
    {
     "hero": "Deadman Danny",
     "relationship": "situational",
     "effect": "down",
     "why": "Only in his secondary hybrid charged-shot line, which is already the weaker of his two builds."
    }
   ],
   "build_shift": "Growth-stat cuts push the item later in the buy order or out entirely; on Paradox the freed slot goes to the ability-burst line.",
   "rows": [
    {
     "label": "Growth per boon",
     "old": null,
     "new": null,
     "text": "Secondary fire weapon damage growth -10%",
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Sharpshooter",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "Two points of falloff range is cosmetic alone, but it lands on the same patch that cut orb drop to 42m and pickup range 7% — the max-range poke archetype loses damage at the edge and the safe farm that funded it at the same time.",
   "affected_heroes": [
    {
     "hero": "Vindicta",
     "relationship": "core",
     "effect": "down",
     "why": "Sharpshooter is her late gun-poke capstone and her whole identity is damage at max range."
    },
    {
     "hero": "Grey Talon",
     "relationship": "core",
     "effect": "down",
     "why": "Primary hybrid-owl build ends on Sharpshooter; he has no camp or crate route to replace the lost poke value."
    },
    {
     "hero": "Paradox",
     "relationship": "core",
     "effect": "down",
     "why": "In her carbine-sniper core, which is already the weaker of her two lines."
    },
    {
     "hero": "Lash",
     "relationship": "situational",
     "effect": "down",
     "why": "Only in the Gun Lash variant, which the KB already calls nerfed for him."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Falloff range",
     "old": "+20%",
     "new": "+18%",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Capacitor",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "Roughly a 14% shock-damage cut on a T3 weapon item that already lives in the weak T4 gun tier the reader flagged — the damage was never why you bought it, so this mostly confirms it as a utility slot. The tooltip is the real change: knowing which dash it disables turns a blind buy into a targeted one against specific mobile heroes.",
   "affected_heroes": [
    {
     "hero": "Ivy",
     "relationship": "core",
     "effect": "down",
     "why": "Capacitor is the late utility spike in her primary gun core; the stun/utility is the point, so the damage cut is survivable."
    },
    {
     "hero": "Haze",
     "relationship": "situational",
     "effect": "down",
     "why": "Only in her Ricochet/late pivot, which the KB says lives on weak T4 gun items and is a fallback, not a win condition."
    },
    {
     "hero": "Wraith",
     "relationship": "situational",
     "effect": "neutral",
     "why": "KB notes Capacitor appears in none of her top-15 slots, so her real fire-rate build is untouched."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Shock damage",
     "old": "43",
     "new": "37",
     "text": null,
     "effect": "bad",
     "ability": null
    },
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Shows which movement abilities it disables",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Spiritual Overflow",
   "direction": "neutral",
   "magnitude": "minor",
   "summary": "Pure readability — a build-up icon on the target. No power change, so it does not rescue an item whose on-hit identity was gutted on 09-16 and whose spirit-power floor was patched on 10-30.",
   "affected_heroes": [
    {
     "hero": "Infernus",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Already dropped from his gun build for Swift Striker/Titanic Magazine; a UI icon does not bring it back."
    },
    {
     "hero": "Baba",
     "relationship": "core",
     "effect": "neutral",
     "why": "Spirit power buys her less healing than it used to per the KB; the icon changes nothing about that."
    },
    {
     "hero": "Warden",
     "relationship": "core",
     "effect": "neutral",
     "why": "No stat change."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Build-up icon on the target",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Majestic Leap",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "Removes an out while Cursed — and Curse is exactly the CC that ends a low-HP caster's engage. Small, but it is a lost option on the hero who buys it as his engage/escape.",
   "affected_heroes": [
    {
     "hero": "Pocket",
     "relationship": "core",
     "effect": "down",
     "why": "Majestic Leap is his engage/escape in the cloak-skirmish shell; losing the slam reactivation under Curse trims his bail-out."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Cursed",
     "old": null,
     "new": null,
     "text": "Can no longer reactivate the slam",
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Healing Nova",
   "direction": "buff",
   "magnitude": "minor",
   "summary": "Spirit scaling up rewards the spirit-stacking healer and does nothing for the gun-support build that already left the item on 10-30. It widens the split the KB already describes rather than reversing it.",
   "affected_heroes": [
    {
     "hero": "Kelvin",
     "relationship": "core",
     "effect": "up",
     "why": "Spirit-support healer; the scaling bump is throughput on his actual stat line."
    },
    {
     "hero": "Rem",
     "relationship": "core",
     "effect": "up",
     "why": "Same spirit-support shell, same scaling gain."
    },
    {
     "hero": "Ivy",
     "relationship": "situational",
     "effect": "neutral",
     "why": "KB says her gun-first build should skip it; a spirit-scaling buff does not change that."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Spirit scaling",
     "old": "1.1",
     "new": "1.25",
     "text": null,
     "effect": "good",
     "ability": null
    }
   ]
  },
  {
   "item": "Dispel Magic",
   "direction": "nerf",
   "magnitude": "moderate",
   "summary": "+7s is the largest single-item hit in the patch to a near-mandatory slot: seven heroes run it, and the second cleanse inside one fight cycle is now gone. That lands in the same patch the amp rework raised burst ceilings and 8% base HP came off, so the answer to CC-plus-burst is both more needed and less available.",
   "affected_heroes": [
    {
     "hero": "Wraith",
     "relationship": "core",
     "effect": "down",
     "why": "Dispel Magic is 85% of her sustain-gun build and her only answer to being focused; longer cooldown means one cleanse per fight."
    },
    {
     "hero": "Mina",
     "relationship": "core",
     "effect": "down",
     "why": "Near-universal dispel backbone (~96-100% share) that clears the CC which otherwise ends her dive."
    },
    {
     "hero": "Pocket",
     "relationship": "core",
     "effect": "down",
     "why": "Cloak-skirmish shell leans on it to bail out of the all-in; the cooldown is the whole point."
    },
    {
     "hero": "Abrams",
     "relationship": "core",
     "effect": "down",
     "why": "CC/sustain tank layer; he eats the longer cooldown on every engage."
    },
    {
     "hero": "Apollo",
     "relationship": "core",
     "effect": "down",
     "why": "Spirit support/utility package pairs Locket with Dispel; the cleanse window is thinner."
    },
    {
     "hero": "Mirage",
     "relationship": "core",
     "effect": "down",
     "why": "In his near-universal 80-96% core; he already loses to silence-lock comps."
    },
    {
     "hero": "Lash",
     "relationship": "situational",
     "effect": "down",
     "why": "Bruiser-flex defensive layer only, so the hit is smaller for him."
    }
   ],
   "build_shift": "At 52s it competes harder with cheaper defensive slots (Witchmail, Spirit Shielding) for the same anti-CC job.",
   "rows": [
    {
     "label": "Cooldown",
     "old": "45s",
     "new": "52s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Witchmail",
   "direction": "buff",
   "magnitude": "minor",
   "summary": "A pure fix, but it converts Witchmail from a non-buy into a live option on two heroes whose damage-lock windows were eating the cooldown reduction. It does not touch the heroes who already buy it as their fat-tank slot.",
   "affected_heroes": [
    {
     "hero": "Ivy",
     "relationship": "new_option",
     "effect": "up",
     "why": "Air Drop's damage-lock no longer wastes the CDR, so the item finally pays on her."
    },
    {
     "hero": "Calico",
     "relationship": "new_option",
     "effect": "up",
     "why": "Same fix through Ava; Witchmail becomes a real buy rather than a wasted slot."
    },
    {
     "hero": "Celeste",
     "relationship": "core",
     "effect": "neutral",
     "why": "Her highest-WR item (60.6%) is untouched — the fix names only Air Drop and Ava."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Air Drop",
     "old": null,
     "new": null,
     "text": "CDR no longer wasted while damage-locked",
     "effect": "good",
     "ability": "Air Drop"
    },
    {
     "label": "Ava",
     "old": null,
     "new": null,
     "text": "CDR no longer wasted while damage-locked",
     "effect": "good",
     "ability": "Ava"
    }
   ]
  },
  {
   "item": "Indomitable",
   "direction": "buff",
   "magnitude": "minor",
   "summary": "Narrow but real: a defensive item now hard-blocks one specific transformation, which is the kind of hard counter that gets bought in a targeted slot rather than as a stat item.",
   "affected_heroes": [
    {
     "hero": "Deadman Danny",
     "relationship": "core",
     "effect": "up",
     "why": "His only KB-listed buyer; the item now answers a transformation it previously ignored."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Feed The Birds",
     "old": null,
     "new": null,
     "text": "Now blocks the pigeon transformation",
     "effect": "good",
     "ability": "Feed The Birds"
    }
   ]
  },
  {
   "item": "Rebuttal",
   "direction": "buff",
   "magnitude": "minor",
   "summary": "Restores intended behavior — a blocked ability now actually grants the damage buff. KB has it in no build, so treat the direction as real but the meta impact as unproven.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Counterspell",
     "old": null,
     "new": null,
     "text": "Blocking now grants the damage buff",
     "effect": "good",
     "ability": "Counterspell"
    }
   ]
  },
  {
   "item": "Cheat Death",
   "direction": "nerf",
   "magnitude": "moderate",
   "summary": "A 17% cooldown increase on the anti-burst reset, in the patch that made damage amps apply to flat ability and item damage and cut base HP 8%. The defensive answer to burst got worse exactly when burst got better — that is a real shift in the burst-caster matchup, not a rounding error.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Cooldown",
     "old": "90s",
     "new": "105s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Phantom Strike",
   "direction": "rework",
   "magnitude": "minor",
   "summary": "Tooltip clarity on which flying abilities it interrupts. No numbers moved, but it makes the anti-flyer slot legible — relevant in a patch where flyers already pay the air-drag and bola tax.",
   "affected_heroes": [
    {
     "hero": "Abrams",
     "relationship": "situational",
     "effect": "neutral",
     "why": "His CC/sustain tank layer; the tooltip helps him pick the right target, the item is unchanged."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Shows which flying abilities it interrupts",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Slowing Hex",
   "direction": "rework",
   "magnitude": "minor",
   "summary": "Tooltip only. It is a near-every-game pick tool on seven heroes, and knowing exactly which dash it disables makes it easier to justify against specific mobile kits rather than as a default.",
   "affected_heroes": [
    {
     "hero": "Paige",
     "relationship": "core",
     "effect": "neutral",
     "why": "Core tempo-support pick tool; no numbers changed."
    },
    {
     "hero": "Paradox",
     "relationship": "core",
     "effect": "neutral",
     "why": "Her ability-burst line's pick setup; unchanged."
    },
    {
     "hero": "Bebop",
     "relationship": "core",
     "effect": "neutral",
     "why": "Hook-combo follow-up; unchanged."
    },
    {
     "hero": "Billy",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Spirit shred/slow variant only."
    },
    {
     "hero": "Silver",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Utility/anti-CC bruiser splash."
    },
    {
     "hero": "The Doorman",
     "relationship": "situational",
     "effect": "neutral",
     "why": "KB flags it as one of his worst-WR buys (45.3%); a tooltip does not fix that."
    },
    {
     "hero": "Wraith",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Not in her top-15 slots per KB."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Shows which movement abilities it disables",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Spirit Burn",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "A 12.5% cut to DoT duration on a single-target item that already lost its AoE on 07-28. It trims the late slot on two spirit carries without removing it.",
   "affected_heroes": [
    {
     "hero": "Pocket",
     "relationship": "core",
     "effect": "down",
     "why": "Late buy in his Affliction build (after Tankbuster); shorter burn is less Affliction-adjacent pressure."
    },
    {
     "hero": "Mina",
     "relationship": "situational",
     "effect": "down",
     "why": "Only in her minority gun-weave shred path, which already loses the tank matchup."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Debuff duration",
     "old": "8s",
     "new": "7s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Mystic Reverb",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "Only bites against Spellbreaker holders, but it is a genuine damage loss where it applies — the reverb no longer launders the reduction. Small, situational, and it slightly devalues the burst capstone on the heroes who buy it.",
   "affected_heroes": [
    {
     "hero": "Yamato",
     "relationship": "core",
     "effect": "down",
     "why": "Mystic Reverb is her post-20m burst capstone; Spellbreaker now correctly cuts the reverb."
    },
    {
     "hero": "Lady Geist",
     "relationship": "core",
     "effect": "down",
     "why": "Same capstone slot, same interaction."
    },
    {
     "hero": "Mina",
     "relationship": "situational",
     "effect": "down",
     "why": "Only if she reaches the Reverb line."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Spellbreaker",
     "old": null,
     "new": null,
     "text": "Reverb now counts the ability's reduction",
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Scourge",
   "direction": "neutral",
   "magnitude": "minor",
   "summary": "Target indicator only. No change to the max-health AoE that makes it the tanky-AoE enabler.",
   "affected_heroes": [
    {
     "hero": "Mo & Krill",
     "relationship": "core",
     "effect": "neutral",
     "why": "Best enabler on tanky AoE heroes; unchanged."
    },
    {
     "hero": "Mirage",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Only in the historical Echo Shard tornado line."
    },
    {
     "hero": "Billy",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Not in his top-15 buys per KB."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Instant cast indicator on the targeted ally",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Vortex Web",
   "direction": "neutral",
   "magnitude": "minor",
   "summary": "Tooltip only, on an item the KB already flags as the Doorman's worst-WR buy. Clarity does not fix a 45.1% item.",
   "affected_heroes": [
    {
     "hero": "The Doorman",
     "relationship": "situational",
     "effect": "neutral",
     "why": "Kidnap-build staple with a 45.1% WR; the tooltip does not change its value."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Tooltip",
     "old": null,
     "new": null,
     "text": "Shows which movement abilities it disables",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Restorative Locket",
   "direction": "neutral",
   "magnitude": "minor",
   "summary": "Interaction fixes with unnamed abilities. No throughput change, so the 09-16 heal-per-boon and stack-range trims still stand.",
   "affected_heroes": [
    {
     "hero": "Apollo",
     "relationship": "core",
     "effect": "neutral",
     "why": "Carries his sustain now that Healing Booster is out of the shell; unchanged numbers."
    },
    {
     "hero": "Celeste",
     "relationship": "core",
     "effect": "neutral",
     "why": "In her sustain-burst shell; unchanged numbers."
    }
   ],
   "build_shift": "",
   "rows": [
    {
     "label": "Fixes",
     "old": null,
     "new": null,
     "text": "Fixed interactions with listed abilities",
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Spellslinger / Radiant Regeneration",
   "direction": "rework",
   "magnitude": "moderate",
   "summary": "Charge-granting items now pay the right abilities: Danny, Mina, Solomon, Venator and Violet gain a charge they were not getting, while Doorman and Nurse Harrow lose one. This is a quiet redistribution of value on two items that were already gated by the 10-30 Radiant Regeneration gutting — the heroes on the good side of the list get a real reason to buy them back.",
   "affected_heroes": [
    {
     "hero": "Deadman Danny",
     "relationship": "new_option",
     "effect": "up",
     "why": "Jettison Fuel and Strix Salvo both now grant charges, so charge items finally cycle on his dive rotation."
    },
    {
     "hero": "Mina",
     "relationship": "core",
     "effect": "up",
     "why": "Sanguine Retreat recast now grants charges, feeding the Quicksilver Reload/ability-cycle backbone she already runs."
    },
    {
     "hero": "The Doorman",
     "relationship": "situational",
     "effect": "down",
     "why": "Door Recall no longer grants a charge, cutting charge uptime on his Bell-carry spam."
    },
    {
     "hero": "Venator",
     "relationship": "new_option",
     "effect": "up",
     "why": "Ira Domini now grants a charge."
    }
   ],
   "build_shift": "Charge items become a Danny/Mina consideration and a Doorman de-prioritisation; Radiant Regeneration's 10-30 gutting still caps the ceiling.",
   "rows": [
    {
     "label": "Jettison Fuel",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Jettison Fuel"
    },
    {
     "label": "Strix Salvo",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Strix Salvo"
    },
    {
     "label": "Door Recall",
     "old": null,
     "new": null,
     "text": "No longer grants a charge",
     "effect": "bad",
     "ability": "Door Recall"
    },
    {
     "label": "Sanguine Retreat",
     "old": null,
     "new": null,
     "text": "Recast now grants charges",
     "effect": "good",
     "ability": "Sanguine Retreat"
    },
    {
     "label": "Healing Needles",
     "old": null,
     "new": null,
     "text": "No longer grants a charge",
     "effect": "bad",
     "ability": "Healing Needles"
    },
    {
     "label": "Move King",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Move King"
    },
    {
     "label": "Move Piece",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Move Piece"
    },
    {
     "label": "Ira Domini",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Ira Domini"
    },
    {
     "label": "Living Ink",
     "old": null,
     "new": null,
     "text": "Now grants a charge",
     "effect": "good",
     "ability": "Living Ink"
    }
   ]
  }
 ],
 "notable_item_stories": [
  "The anti-burst and anti-CC slots got worse in the same patch that raised burst ceilings: Dispel Magic +7s and Cheat Death +15s land right as the amp rework makes amps apply to flat ability and item damage. Expect burst casters to convert more of their windows.",
  "The max-range poke package lost on both axes at once — Sharpshooter falloff, Express Shot growth, Capacitor shock, plus the 42m orb drop and 7% pickup cut. Vindicta, Grey Talon and Paradox are being squeezed from the item side as well as the systems side.",
  "Charge-granting items (Spellslinger, Radiant Regeneration) were quietly re-pointed: Danny, Mina, Solomon, Venator and Violet now cycle them, Doorman and Nurse Harrow do not. Check whether the buyers actually exist before pricing it."
 ]
}

## Current meta.md

# Meta state
Last patch: Minor Update - 11-04-2026 (2026-11-05)

## Thesis
Games are still won by converting a lead into Guardians and Walkers before the comeback economy pays the trailing team, and off-lane Haunt farm is still the income engine for both sides. What changed is the mid-fight: stacked anti-heal is weaker, so kit healers and self-sustain bruisers hold their bars longer, and the outlier frontlines (Baba, Celeste, Deadman Danny) were trimmed. One-cycle camp clearers who spend a lead early and late scalers with a farm floor remain the winners — the fight just lasts longer now.

## Economy and systems
- Comeback: non-hero comeback gold capped at 30% (was 26%), tick souls routed to the two lowest-econ players, deficit-scaled secure rate up to 50% faster on contested Haunt souls. Sitting on a lead is a losing line.
- Kill income stays contested: the Soul Bag must be last-hit after the kill. Bounties: Guardian +10%, Walker +5%, objective share 30->25% (09-16, holds).
- Objective parries no longer reset the parry cooldown — Guardian/Shrine dives are one-shot.
- Respawn 38s at 20m. Global slows -20%; air drag ratio 0.5 — airborne exits slower, ground kiting stronger, flyers taxed.
- Steam Vents keep invisibility and add +150% stamina regen. Cast-on-press holds; Healing Snacks 10% max HP.
- Anti-heal: Healbane's first source is unchanged, but stacking is trimmed (2 sources 57.8->54.7%, 4 sources 82.2->72%, stacks decay 20% faster). Anti-heal is a slot again, not a team coverage plan.

## Map
Lanes renamed; four districts plus off-lane corridors. All neutrals are one of nine Haunt types that group and chase — bounty and growth +10%, HP and damage +10%. Tough Crates (58 souls, Heavy Melee only), Barrel Mimics, Sinner's Sacrifice variants, and Buff Containers rolling permanent Move Speed, Bullet/Spirit Resist and ability range; a Halloween candy-cauldron layer rewards Heavy Melee. Hubs: Sunken Plaza (~5-8 min, stamina strip) and Bell Tower (8+, ~280 souls, one rope, three vaults, map-wide bell). Green lane holds a roof/tree above the bridge. Arch Mother's side owns Sunken Plaza plus the theater.

## Archetype standing
- AoE one-cycle camp clearers: up — richer Haunts barely cost them HP (Seven, Infernus, McGinnis, Mina, Yamato).
- In-fight lifesteal bruisers: up — lifesteal cluster buffed while out-of-combat regen was cut (Victor, Infernus, Drifter).
- Dedicated healers: up, reversing 10-30 — the stacking system that blanked them is capped, so Kelvin, Ivy, Rem, Paige and Nurse Harrow all hold longer.
- Heavy-melee frontline/tanks: stable — Baba's resist scaling 0.7->0.5 and melee -10%/boon trim the wall, but Mo & Krill's Scorn/Burrow/Combo buffs replace it (Abrams, Mo & Krill, Billy, Shiv).
- Out-of-combat regen sustain: still down but relieved — Radiant Regeneration is combat-only, yet stacked anti-heal no longer fully suppresses it (Baba, Shiv, Lady Geist, Violet).
- Max-range poke/gun carries: down — HVR velocity, Express Shot and air drag still bite; Celeste lost 5m of cast range and most of her silence (Vindicta, Grey Talon, Paige).
- Roamers/pick assassins: mixed — slower tunnels and Shadow Weave setup, but Apollo's Riposte now disarms gun carries and Deadman Danny's execute fell to +55% (Lash, Holliday, Paradox, Calico, Apollo).
- Lane bullies: slightly down — the comeback floor blunts snowball conversion (Paige, Apollo).
- Late scalers: up — comeback gold and tick souls fund the slow curve (Pocket, Mirage, Warden).
- Flyers: down — air drag 0.5 plus reliable grounding; Deadman Danny's Salvo scaling and jetpack heal both cut (Grey Talon, Celeste, Vindicta, Deadman Danny).

## Watchlist
- Healbane purchases per team: if the average falls toward one, the coverage plan is dead and kit healers rebound further.
- Kelvin, Ivy and Rem win rates — the cleanest read on whether the stacking cap is worth ~3 points of heal throughput.
- Deadman Danny pick and win rate: a fifth off the execute should show fast on a dive hero.
- Celeste's T3 talent pick rate: if players abandon the silence talent, her identity shifted, not just her numbers.
- Mo & Krill pick rate into frontline-heavy lobbies, as the answer to Baba and Viscous.
- Graves snapshot 57.5% WR still conflicts with the KB's 48.5% / 21% — nothing here touches her kit, so recheck.

## Recent history
- Minor Update - 11-04-2026: hero-kit cleanup only — Baba, Celeste and Deadman Danny trimmed, Rat King, Apollo and Mo & Krill fed, Healbane's stacking curve cut.
- Halloween 2026 + Gameplay Update (2026-10-30): comeback levers (30% non-hero cap, tick souls to the two poorest, faster secure when behind), Haunt bounty/growth and HP/damage +10%, Steam Vents add +150% stamina regen, ~30 item moves — regen out, in-fight lifesteal and stacked anti-heal in.
- Shh... This Won't Hurt a Bit (2026-10-20): off-lane corridors and hub fights priced in; Haunt behaviors, Barrel Mimics, Steam Vents, Healing Snacks, instant casts; Graves gun destroys Venator traps.
- Paint the Town (2026-10-16): nine Haunt camp types replace all neutrals, contested Soul Bags, objective-parry cooldown reset removed, permanent-stat Buff Containers, six vote-gated new heroes.
- Minor Update - 10-14-2026: Baba frontline cut; Deadman Danny buff package; Radiant Regeneration third trim.

## Current item entries (changed items only; may be empty for items not yet in the KB)

Capacitor:
  name: Capacitor
  role: CC/utility item
  bought_by:
  - Haze
  - Ivy
  - Wraith
  slot: Weapon
  tier: 3
  notes: "09-16 Plated Armor fix means its on-hit spirit damage is now actually blocked\
    \ \u2014 a small indirect nerf."

Cheat Death: (not in KB yet)
Dispel Magic:
  name: Dispel Magic
  role: cleanse utility item
  bought_by:
  - Abrams
  - Apollo
  - Lash
  - Mina
  - Mirage
  - Pocket
  - Wraith
  slot: Vitality
  tier: 3
  notes: No recent change; near-mandatory sustain/cleanse.

Express Shot:
  name: Express Shot
  role: secondary-fire damage item
  bought_by:
  - Deadman Danny
  - Paradox
  - Viscous
  slot: Weapon
  tier: null
  notes: "10-30: secondary-fire damage -5% and growth trimmed. A pick-damage cut,\
    \ not a DPS cut \u2014 hurts carbine crit burst (Paradox) most."

General: (not in KB yet)
Healing Nova:
  name: Healing Nova
  role: team heal item
  bought_by:
  - Kelvin
  - Rem
  slot: Vitality
  tier: 3
  notes: '10-30 rework: spirit scaling replaces boon scaling (1.1), so it is now a
    spirit-support item and quietly leaves gun-support builds. Ivy''s gun-first build
    should skip it.'

Indomitable:
  name: Indomitable
  role: ''
  bought_by:
  - Deadman Danny
  slot: null
  tier: null
  notes: ''

Majestic Leap:
  name: Majestic Leap
  role: ''
  bought_by:
  - Pocket
  slot: null
  tier: null
  notes: ''

Mystic Reverb:
  name: Mystic Reverb
  role: spirit damage amp
  bought_by:
  - Lady Geist
  - Yamato
  - Mina
  slot: Spirit
  tier: 3
  notes: No recent change.

Phantom Strike:
  name: Phantom Strike
  role: ''
  bought_by:
  - Abrams
  slot: null
  tier: null
  notes: ''

Rebuttal:
  name: Rebuttal
  role: parry item
  bought_by: []
  slot: null
  tier: null
  notes: '10-30: parry cooldown line reads as 1.75->1.25s but is tagged a buff, so
    direction is unresolved. Appears in no KB build; do not price it.'

Restorative Locket:
  name: Restorative Locket
  role: sustain utility item
  bought_by:
  - Apollo
  - Celeste
  slot: Vitality
  tier: 3
  notes: '09-16: heal per boon 0.5->0.45, stack range 35->32m (08-22: spirit resist
    10->8%). Sustain-supports lose throughput alongside the Radiant Regeneration cut.'

Scourge:
  name: Scourge
  role: max-health AoE spirit item
  bought_by:
  - Mo & Krill
  - Mirage
  - Billy
  slot: Spirit
  tier: 3
  notes: '07-28: lost innate debuff resist, active now grants +20%; max-health/s 2.5->2.3%.
    Still the best enabler on tanky AoE heroes and the item ''Scrooge'' refers to.'

Sharpshooter:
  name: Sharpshooter
  role: long-range weapon item
  bought_by:
  - Grey Talon
  - Lash
  - Paradox
  - Vindicta
  slot: Weapon
  tier: 3
  notes: No recent change.

Slowing Hex:
  name: Slowing Hex
  role: CC active
  bought_by:
  - Bebop
  - Billy
  - Paige
  - Paradox
  - Silver
  - The Doorman
  - Wraith
  slot: Spirit
  tier: 3
  notes: '09-16: cooldown 27->29s. Slightly worse uptime, but its slow now bites airborne
    heroes, so it stays a near-every-game pick tool.'

Spirit Burn:
  name: Spirit Burn
  role: spirit DoT item
  bought_by:
  - Mina
  - Pocket
  slot: Spirit
  tier: 3
  notes: '07-28: no longer AoE (single target), target-based cooldown, explosion 110->50.'

Spiritual Overflow:
  name: Spiritual Overflow
  role: spirit proc/steroid item
  bought_by:
  - Baba
  - Infernus
  - Warden
  slot: Spirit
  tier: 3
  notes: '10-30: component spirit power 6->8. A stat-floor patch on an item whose
    on-hit identity was gutted 09-16; does not restore the proc line, and spirit power
    buys Baba less healing than it used to.'

Vortex Web:
  name: Vortex Web
  role: ''
  bought_by:
  - The Doorman
  slot: null
  tier: null
  notes: ''

Witchmail:
  name: Witchmail
  role: tank vitality item
  bought_by:
  - Abrams
  - Billy
  - Celeste
  - Rat King
  - Shiv
  slot: Vitality
  tier: 3
  notes: Core late-game survivability buy that makes fat tanks unkillable.


## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: Minor Update - 11-26-2026 (2026-11-26)`
   - `## Thesis` — 2-4 sentences: how games are won right now (tempo vs scaling, fight shape, what archetypes carry).
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "Minor Update - 11-26-2026: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
