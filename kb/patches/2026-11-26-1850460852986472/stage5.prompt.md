# Task: verdicts for the reader's hero pool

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

## Hero analysis entries for the pool heroes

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
  "hero": "Shiv",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.5,
  "direct_reasons": [
   "Killing Blow T3 enemy health threshold 10%->8% narrows his execute.",
   "Bloodletting no longer adds Plated Armor/Spellbreaker-blocked damage to deferred damage, a real survivability fix.",
   "Slice and Dice's T2 spirit resist shred and T3 impact damage swapped tiers."
  ],
  "indirect_reasons": [
   "Four of his five listed losses were nerfed this patch: Baba (spirit resist scaling 0.05->0.02, move speed 6.5->6.4m), Holliday (ammo and bullet growth), Lady Geist (Essence Bomb) and Yamato (fixes only).",
   "8% lower base HP early hurts a bruiser who fights from a regen shell, and Haunts hit 30% harder while paying 5% less.",
   "Cheat Death 90s->105s and Dispel Magic 45s->52s make burst easier to survive, but he buys neither."
  ],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "A tighter execute, but a Bloodletting fix and four nerfed counters keep him roughly where he was.",
  "verdict": "watch",
  "rows": [
   {
    "label": "T3 threshold",
    "old": "10%",
    "new": "8%",
    "text": null,
    "effect": "bad",
    "ability": "Killing Blow"
   },
   {
    "label": "Blocked damage",
    "old": null,
    "new": null,
    "text": "Blocked damage no longer added to deferred damage",
    "effect": "good",
    "ability": "Bloodletting"
   },
   {
    "label": "Talent swap",
    "old": null,
    "new": null,
    "text": "T2 and T3 effects swapped",
    "effect": "neutral",
    "ability": "Slice and Dice"
   }
  ],
  "change_kind": "adjusted",
  "change_size": "minor"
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
 }
]

## Item analysis entries that mention a pool hero

[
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
  "summary": "Two points of falloff range is cosmetic alone, but it lands on the same patch that cut orb drop to 42m and pickup range 7% \u2014 the max-range poke archetype loses damage at the edge and the safe farm that funded it at the same time.",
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
  "summary": "Roughly a 14% shock-damage cut on a T3 weapon item that already lives in the weak T4 gun tier the reader flagged \u2014 the damage was never why you bought it, so this mostly confirms it as a utility slot. The tooltip is the real change: knowing which dash it disables turns a blind buy into a targeted one against specific mobile heroes.",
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
  "summary": "Pure readability \u2014 a build-up icon on the target. No power change, so it does not rescue an item whose on-hit identity was gutted on 09-16 and whose spirit-power floor was patched on 10-30.",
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
  "summary": "Only bites against Spellbreaker holders, but it is a genuine damage loss where it applies \u2014 the reverb no longer launders the reduction. Small, situational, and it slightly devalues the burst capstone on the heroes who buy it.",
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
  "item": "Spellslinger / Radiant Regeneration",
  "direction": "rework",
  "magnitude": "moderate",
  "summary": "Charge-granting items now pay the right abilities: Danny, Mina, Solomon, Venator and Violet gain a charge they were not getting, while Doorman and Nurse Harrow lose one. This is a quiet redistribution of value on two items that were already gated by the 10-30 Radiant Regeneration gutting \u2014 the heroes on the good side of the list get a real reason to buy them back.",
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
]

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
  why: 'Burn carry and one of the patch''s few clean sustain winners: Haunt bounty/growth
    +10% pays a one-cycle burn clear that barely eats the Haunt HP/damage increase,
    and Spirit Lifesteal (+2 spirit/+2%), Toxic Bullets'' 40% heal-cut and Napalm
    T2 lifesteal 15->20% all feed his farm-and-kite shell. He still folds to displacement-plus-burst
    that negates low-HP kiting (Dynamo, Bebop), and the slower comeback economy means
    his late spike now arrives on time more often.'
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): Napalm T2 lifesteal 15->20
    and Concussive Combustion T3 +0.4 spirit scaling lift the Dashfernus line; Spirit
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
    beats: []
    loses_to:
    - Lady Geist
    - Ivy
    - Wraith
    - Drifter
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 42%, Ivy 43%, Wraith 44%, Drifter 47%, Abrams 47%.'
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
  why: 'Fire-rate gun carry with a high floor and no growth path: the 09-16 spirit
    on-hit gutting pushed her fully onto fire-rate M1, and this patch only trims her
    Card Trick heal 60->45 and Project Mind (46->50s, initial cast 0.75->1s) without
    touching the gun core. Cheap anti-gun defence got better in the same patch (Bullet
    Resilience 30->35%, Return Fire''s 10% bullet resist now on the tooltip), so she
    outclasses no one in her slot.'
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Card Trick heal 60->45\
    \ and Project Mind 46->50s with a slower 0.75->1s initial cast trim the only sustain\
    \ and the repositioning her survival plan runs on; her fire-rate gun core (Monster\
    \ Rounds/Quicksilver Reload/Rapid Rounds/Swift Striker/Ricochet) is untouched.\n\
    09-16: Card Trick heal 75->60, heal scaling 0.75->0.5, resist shred -8->-7% (T3\
    \ -5->-4%), T3 slow +20->+15%; Mercurial Magnum + Spiritual Overflow gutted and\
    \ Plated Armor now blanks Full Auto spirit damage \u2014 on-hit-spirit core weakened,\
    \ lean pure gun.\nCreator-cited Capacitor/Slowing Hex appear in none of the top-15\
    \ item slots; usage says the real core was spirit on-hit (Quicksilver Reload 100%,\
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
    - Calico
    - Infernus
    - Paradox
    - Mina
    - Shiv
    loses_to:
    - Baba
    - Apollo
    - Vyper
    - Lady Geist
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Calico
    56%, Infernus 56%, Paradox 56%, Mina 55%, Shiv 53%. Worst: Baba 36%, Apollo 42%,
    Vyper 43%, Lady Geist 44%, Kelvin 46%.'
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
  trend: stable
  why: 'Carbine pick/sniper who traded pick quality for frequency: Paradoxical Swap
    at 95s buys her an extra pick per fight cycle, but Express Shot -5% secondary
    fire and HVR 60->45% velocity weaken the crit-carbine burst that pick converts.
    The ability-burst line gains relative value over the crit line; anything that
    closes distance still kills her.'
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Paradoxical Swap 110->95s\
    \ adds a pick per fight cycle; Express Shot -5% secondary-fire damage and HVR\
    \ velocity 60->45% cut the carbine crit burst \u2014 ability burst (Slowing Hex/Compress\
    \ Cooldown/Tankbuster) now outranks the HVR/Express Shot crit line.\nShh... This\
    \ Won't Hurt a Bit. (10-20, indirect): instant casts tighten her carbine->swap\
    \ combo, and Barrel Mimics leave squishy crate clearers stationary for picks;\
    \ mobile divers still close on her.\nPaint the Town (10-16, indirect): new districts,\
    \ more hiding spots and Steam-Vent invisibility sharpen her roamer pick setups\
    \ and keep her ahead of Bebop in that slot; the sniper line still folds to mobile\
    \ divers."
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
    popularity: primary
    notes: Stack weapon range and headshot damage and farm picks off Kinetic Carbine
      at max range; Headhunter/Express Shot reward carbine crits.
  - name: Ability burst
    damage: spirit
    core_items:
    - Slowing Hex
    - Mystic Burst
    - Tankbuster
    - Compress Cooldown
    popularity: secondary
    notes: Pulse Grenade + carbine spirit burst, Compress Cooldown to cycle Time Wall/Swap,
      Tankbuster for %HP damage into tanks; Slowing Hex sets up picks and peels dives.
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
    - Infernus
    - Venator
    - Vindicta
    loses_to:
    - Baba
    - Kelvin
    - Seven
    - Graves
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    54%, Grey Talon 53%, Infernus 53%, Venator 53%, Vindicta 53%. Worst: Baba 38%,
    Kelvin 39%, Seven 40%, Graves 42%, Lady Geist 42%.'
  confidence: 0.72
  released_on: null
  provisional: false
Haze:
  name: Haze
  role: gun carry
  archetypes:
  - gun carry
  tier: S
  trend: stable
  why: "Tempo gun carry whose own damage is untouched \u2014 Fixation still decides\
    \ her games \u2014 but the answers to it got cheaper: Return Fire now returns\
    \ Fixation damage on frontline tanks who already bought it, Bullet Resilience\
    \ is 30->35%, and Smoke Bomb T3 no longer dispels undispellable debuffs. Same\
    \ carry, one fewer escape and a real counter-slot on the enemy front line."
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
  notes: "Halloween 2026 + Gameplay Update (10-30, direct): Smoke Bomb T3 no longer\
    \ dispels undispellable debuffs (e.g. Specter Crash), and Return Fire now returns\
    \ Fixation damage plus shows its 10% bullet resist on the tooltip, handing frontline\
    \ tanks the anti-Haze slot they were already buying; Bullet Resilience 30->35%\
    \ adds a second cheap answer.\n09-16 (indirect): Plated Armor's on-hit fix now\
    \ blanks Tesla Bullets spirit damage, weakening her Ricochet/Tesla late pivot.\n\
    Role reframed per reader: farm-carry is meta-dependent, not her identity \u2014\
    \ historically a Smoke Bomb roamer/ganker on isolated targets, and T4 weakness\
    \ gates the late-scaler label."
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
    - Shiv
    - Calico
    - Silver
    - Victor
    - Pocket
    loses_to:
    - Lady Geist
    - Baba
    - Vyper
    - Nurse Harrow
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 56%,
    Calico 56%, Silver 56%, Victor 55%, Pocket 55%. Worst: Lady Geist 41%, Baba 43%,
    Vyper 45%, Nurse Harrow 46%, Kelvin 47%.'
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
  trend: rising
  why: "Mobile lasso assassin built for the widened map: Steam Vent invisibility plus\
    \ Barrel Mimic pauses create more stationary targets, and the map-wide Bell Tower\
    \ call is a scheduled, pre-plannable pick window. 11-04 stiffens a tank frontline\
    \ she plays into often \u2014 Mo & Krill's Sand Blast T2 slow/dash cut to -28%,\
    \ bigger Burrow radius and +10 Combo HP per kill punish her commit-heavy entry\
    \ harder."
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
  last_changed_patch: Minor Update - 09-16-2026
  notes: "Minor Update - 11-04-2026 (indirect): Mo & Krill \u2014 a matchup she currently\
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
    - Grey Talon
    - Apollo
    - Paradox
    - Silver
    loses_to:
    - Lady Geist
    - Lash
    - Wraith
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 61%,
    Grey Talon 56%, Apollo 56%, Paradox 56%, Silver 55%. Worst: Lady Geist 44%, Lash
    49%, Wraith 50%.'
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
    - Pocket
    - Drifter
    - Venator
    - Apollo
    - Nurse Harrow
    loses_to:
    - Baba
    - Holliday
    - Abrams
    - Lady Geist
    - Yamato
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    57%, Drifter 54%, Venator 53%, Apollo 51%, Nurse Harrow 51%. Worst: Baba 38%,
    Holliday 39%, Abrams 42%, Lady Geist 42%, Yamato 43%.'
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
  trend: stable
  why: 'The kit got real: Alchemical Flask travels 40% faster, Willpower +20% speed
    and Last Stand T2 is 50 DPS at -40s cooldown, so his debuff-and-cage window lands
    on reaction. But Shadow Weave now demands 6s of pre-stealth and HVR lost a quarter
    of its velocity, so he still has no answer to the clock that kills a late gun
    scaler.'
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026: flask 40% faster travel (weapon damage -30% from -25%),\
    \ Willpower +15->+20% speed, Last Stand T2 +40.5->50 DPS with -40s cooldown; Shadow\
    \ Weave reworked into a 6s pre-stealth ambush item and HVR velocity 60->45% \u2014\
    \ kit up, items down, tier holds C.\nShh... This Won't Hurt a Bit. (10-20, indirect):\
    \ Steam Vents give every hero the invis-engage he pays Shadow Weave for, flattening\
    \ his one unique tool while tempo still ends games before his late gun spike.\n\
    Paint the Town: no direct line; contested Soul Bags and earlier Bell Tower/Sunken\
    \ Plaza objectives close games even faster, deepening the wait a late gun scaler\
    \ cannot afford \u2014 no core item moved."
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
    - Paradox
    - Wraith
    - Bebop
    loses_to:
    - Lady Geist
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    52%, Wraith 52%, Bebop 52%. Worst: Lady Geist 48%, Haze 50%.'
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
  why: Still the camp-clear and objective-path champion, but Flying Slash 26->23m
    and Shadow Transformation at T2/160s cap her engage reach; Celeste's nerfs open
    one lane while Mo & Krill's Scorn/Burrow buffs keep the sustain tank that outlasts
    her burst.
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '11-04: no direct change; Celeste''s silence/range/ult nerfs soften her worst
    lane, but Mo & Krill''s Scorn/Burrow buffs keep the sustain tank that outlasts
    her burst.

    Halloween 2026: Flying Slash 26->23m (T3 +15->+8m) with the mark visible on cast,
    Shadow Transformation 150->160s and moved to T2, Power Slash +6% spirit scaling.
    Hunter''s Aura LOS gate and Healbane kill-heal 275->170 trim her late spirit line;
    Torment Pulse +4% melee resist helps her commit.

    Shh... This Won''t Hurt a Bit. (10-20): Flying Strike creates paths against solid
    targets (turrets, Shrines, objectives) for extra mobility/objective access; parry
    no longer resets on objectives, so her Shrine/Walker dive is one-shot.'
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
    - Bebop
    - Mina
    - Paradox
    loses_to:
    - Vindicta
    - Lady Geist
    - Ivy
    - Holliday
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Shiv 57%,
    Venator 55%, Bebop 53%, Mina 52%, Paradox 52%. Worst: Vindicta 45%, Lady Geist
    45%, Ivy 46%, Holliday 47%, Abrams 47%.'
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
  why: 'Split-push hybrid the patch buried: souls moved off lanes into corridors and
    shared objectives, so sidelane pressure converts to less income, and Mo & Krill''s
    Scorn/Burrow/Combo buffs strengthen the silence-lock tank he already loses to.
    Farm corridors instead; Djinn''s Mark picks isolated camp clearers.'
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
  last_changed_patch: Minor Update - 07-28-2026
  notes: "11-04: no direct change; Mo & Krill's Scorn/Burrow/Combo buffs strengthen\
    \ the silence-lock tank he already loses to; keep one Healbane, not two.\nShh...\
    \ This Won't Hurt a Bit. (10-20, indirect): souls moved off the lanes into corridors\
    \ and shared objectives, so split-push converts to less income; Steam Vents give\
    \ roamers a free approach on his map-play.\nPaint the Town: no direct change;\
    \ contested Soul Bags and earlier hub objectives worsen a slow split-pusher, and\
    \ rising M&K/Lash dive him off his map-play \u2014 beaten by the meta, not the\
    \ notes."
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
  why: 'Mobile burst assassin with good farm shape, but her single-target rotation
    still cannot kill the tank front line, and both worst matchups got harder: Mo
    & Krill''s Scorn/Burrow buffs and Ivy''s rebound from the anti-heal cap. Yamato
    still owns the mobile-burst niche.'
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
  last_changed_patch: Minor Update - 07-28-2026
  notes: '11-04: no direct change; Mo & Krill''s Scorn/Burrow buffs and Ivy''s rebound
    from the anti-heal stack cut harden her two worst matchups.

    10-20 Shh...: no direct change; grouped Haunt camps and new districts suit her
    AoE clear and dive routes, but the tank frontline she cannot kill got better.

    09-29 City Never Sleeps: no direct change; camp/uptime patch rewards grouped-camp
    AoE clear and new-district mobility, but her damage gap is unchanged.'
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
    - Grey Talon
    - Venator
    - Silver
    - Infernus
    loses_to:
    - Lady Geist
    - Seven
    - Apollo
    - Lash
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    55%, Grey Talon 53%, Venator 53%, Silver 51%, Infernus 51%. Worst: Lady Geist
    41%, Seven 41%, Apollo 42%, Lash 42%, Ivy 44%.'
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
  trend: stable
  why: Blind-pickable spirit-melee bruiser whose roaming income got richer, but the
    anti-heal bruiser variant lost its edge with Healbane's 2-source cut 57.8->54.7%,
    and Apollo's Riposte disarm plus Mo & Krill's Scorn buff harden two losing lanes.
    Still no hard CC or closing mobility, so lane bullies cap him at B.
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
  notes: '11-04: Healbane 2-source cut 57.8->54.7% devalues the anti-heal bruiser
    variant; Apollo''s Riposte disarm and Mo & Krill''s Scorn 1.2x->1.3x harden two
    losing lanes.

    Halloween 2026: base gun damage +3%, Bloodscent T3 +11%->+12% amp, Eternal Night
    T3 +2.5->2.75s; Haunt bounty/growth +10% raises his crate/vent roam income and
    multi-source anti-heal now composes with his built-in heal cut.

    10-20 Shh...: no direct change; Steam Vents, new hiding spots and heavy-melee
    Tough Crates extend his stealth-roam and give his melee core uncontestable crate
    income.'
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
    - Pocket
    - Apollo
    - Bebop
    - Calico
    loses_to:
    - Kelvin
    - Ivy
    - Vindicta
    - Lash
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    56%, Pocket 55%, Apollo 54%, Bebop 54%, Calico 54%. Worst: Kelvin 39%, Ivy 42%,
    Vindicta 44%, Lash 44%, Seven 45%.'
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
  trend: falling
  why: "Gun-bruiser whose zoning just gained a popular hard counter \u2014 Graves'\
    \ gun deletes his pre-placed traps \u2014 while permanent Bullet Resist rolls\
    \ tax his gun and spread corridors add flank angles on a slow body. He still out-tanks\
    \ fellow gun carries, but he is no longer a safe default."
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
  last_changed_patch: Shh... This Won't Hurt a Bit.
  notes: "10-20 Shh...: Graves' gun destroys his traps \u2014 the pre-placed lane-vision/zoning\
    \ habit now has a popular counter; tier A->B. Against a Graves, hold traps for\
    \ fight setup instead of pre-placing them.\n09-16: Ira Domini now works with Ricochet/Split\
    \ Shot (3 bolts); Weakening Headshot -13->-12% nudges his lane shred relative\
    \ to buffed Hollow Point.\nTwo-build reality: gun bruiser primary (70-90% shares),\
    \ ~40% grenade pivot is the secondary late option."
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
    - Vindicta
    - Billy
    - Ivy
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    57%, Wraith 51%. Worst: Abrams 37%, Lady Geist 38%, Vindicta 42%, Billy 43%, Ivy
    43%.'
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
  trend: stable
  why: Lane-bully frontline whose all-in got a longer, bigger durability window (Rising
    Ram T3 +10%->+15% max HP for 16s->20s) plus a 25s Blasted cooldown, and the melee-front
    archetype is up on Torment Pulse's +4% melee resist; he still bleeds to anti-tank
    Shiv and to ranged kiting, and the new tick-soul economy trims the lane lead he
    snowballs.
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '10-30 Halloween + Gameplay Update: Rising Ram T3 +10%->+15% max HP for 16s->20s
    and Blasted 27->25s; Torment Pulse +4% melee resist plus the Radiant Regeneration/Healbane
    trims on Shiv help, but tick souls to the two poorest blunt the lane lead he converts
    and Spirit Shielding''s -3% spirit resist taxes his shred build.

    10-20 Shh...: no direct change; harder Haunt camps reward sustained frontline
    presence, but Mo & Krill still owns the front-line slot and ranged corridor clear
    beats his all-in.

    10-16 Paint the Town: no direct change; behavior-varied Haunt camps and contested
    soul sources reward sustained presence, so his lane-bully all-in fits the economy
    less.'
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
    - Venator
    - Vindicta
    - Drifter
    - Shiv
    - Grey Talon
    loses_to:
    - Kelvin
    - Seven
    - Lash
    - Paige
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    57%, Vindicta 55%, Drifter 55%, Shiv 54%, Grey Talon 54%. Worst: Kelvin 45%, Seven
    46%, Lash 46%, Paige 46%, Holliday 47%.'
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
