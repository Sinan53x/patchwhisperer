# Task: update hero knowledge-base entries after this patch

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

## Hero analysis (this batch only)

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
 }
]

## Current hero entries (this batch only)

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
Seven:
  name: Seven
  role: spirit carry
  archetypes:
  - spirit carry
  - late scaler
  tier: S
  trend: rising
  why: "Jungle-payout carry: Haunt bounty and growth +10% lands squarely on the fastest\
    \ one-cycle clearer in the game, and the new comeback levers (30% non-hero cap,\
    \ tick souls to the two poorest) finally give a behind Seven a way back. The +10%\
    \ Haunt HP/damage barely costs a one-pass clear, and Static Charge T3 stun 0.9->1.1s\
    \ adds lockdown \u2014 but 11-04 makes Healbane a worse second/third slot, so\
    \ his anti-heal counter-build is less of a hard counter. He still dies to dives\
    \ and Hook CC-locks before his AoE is up."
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
  notes: "Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ and 2-stack 57.8%->54.7% make his anti-heal counter-build less of a hard counter\
    \ when a teammate already runs one; one Healbane remains core. Ivy \u2014 a listed\
    \ Seven loss \u2014 rebounds from the same cap.\nHalloween 2026 + Gameplay Update\
    \ (10-30, direct): Static Charge T3 stun 0.9->1.1s; Spirit Lifesteal +2/+2% and\
    \ Healbane's multi-source anti-heal stacking are both core, and Haunt bounty/growth\
    \ +10% is pure profit for the fastest one-cycle clearer \u2014 the new comeback\
    \ levers also drop the 'farm a lead only' cap on a behind Seven.\nShh... This\
    \ Won't Hurt a Bit. (10-20, indirect): nine behavior-varied Haunt types (grouped/chasing)\
    \ make the fastest camp clear the biggest income lever in the game; he has no\
    \ crate or Barrel Mimic route and does not need one."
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
    - Abrams
    - Drifter
    - Bebop
    loses_to:
    - Lady Geist
    - Kelvin
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    60%, Mina 59%, Abrams 57%, Drifter 55%, Bebop 54%. Worst: Lady Geist 44%, Kelvin
    46%, Holliday 47%.'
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
  why: 'Max-range poke carry whose range guarantee is gone: High-Velocity Rounds velocity
    60->45% means fewer max-range hits land, and air drag 0.35->0.5 slows every airborne
    exit, so she still wants the roofs and telegraphed hub fights but now pays the
    flyer tax twice. Her gun core is intact, so this is a weaker version of the same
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
  notes: "Halloween 2026 + Gameplay Update (10-30, indirect): High-Velocity Rounds\
    \ velocity 60->45% removes the max-range guarantee her gun core buys first and\
    \ air drag 0.35->0.5 taxes every airborne exit; the roofs and hub-fight value\
    \ are unchanged, the range is not.\nCity Never Sleeps (09-29, indirect): new roofs/high\
    \ ground and telegraphed Plaza/Bell Tower hub fights favor her max-range poke;\
    \ flyer tax unchanged.\n09-16 (indirect): global slows now bite air drag and Silver's\
    \ Weighted Bola grounds Flight \u2014 anti-flyer tax offsets her tempo gains,\
    \ so she held A."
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
    - Venator
    - Drifter
    - Shiv
    - Yamato
    - Grey Talon
    loses_to:
    - Lady Geist
    - Ivy
    - Kelvin
    - Billy
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    58%, Drifter 56%, Shiv 55%, Yamato 55%, Grey Talon 54%. Worst: Lady Geist 41%,
    Ivy 43%, Kelvin 43%, Billy 45%, Haze 47%.'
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
  why: Regen frontline whose engine lost its out-of-combat half (Radiant Regeneration
    in-combat-only at 65->40, boon 1.7->1.4, spirit 0.35->0.25, bought in 98% of games),
    but 11-04's weaker stacked anti-heal makes Mystic/Radiant Regeneration harder
    to fully suppress and hits Drifter's anti-heal bruiser variant. Essence Bomb 1.22->1.35
    still only pays the Soul-Exchange line.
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%
    with 20% faster decay makes her Extra Regen/Mystic Regeneration/Radiant Regeneration
    core harder to fully suppress; she buys no Healbane, so the trim is pure upside,
    and Drifter''s anti-heal bruiser variant is hit.

    Halloween 2026 + Gameplay Update (10-30, direct): Essence Bomb 1.22->1.35 spirit
    scaling only pays the Soul-Exchange line; Radiant Regeneration becomes in-combat-only
    at 65->40/1.7->1.4/0.35->0.25 on a 98%-buy slot, and Decay''s incoming-heal penalty
    deepens -50->-55% on a core slot she fights out of.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): harder camps plus Barrel Mimic
    fights make farm a sustain check her regen stack passes, and container Bullet/Spirit
    Resist rolls add free frontline stats; the same dive heroes still eat her.'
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
    - Apollo
    - Calico
    - Silver
    - Pocket
    loses_to:
    - Baba
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Rem 66%,
    Apollo 64%, Calico 64%, Silver 63%, Pocket 63%. Worst: Baba 49%.'
  confidence: 0.55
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
McGinnis:
  name: McGinnis
  role: poke/siege controller
  archetypes:
  - poke/siege
  - tank/frontline
  tier: B
  trend: rising
  why: 'Turret zone controller whose farm got cheaper and better paid: Mini Turret
    50->65% vs troopers plus 9->10 HP per boon speeds lane and camp clearing on a
    jungle that pays 10% more bounty and growth, and turrets clear grouped Haunts
    from cover without ever taking the +10% Haunt damage. Her hub-fight zoning is
    unchanged, so the gain is income and uptime, not fight impact.'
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): Mini Turret damage vs
    troopers 50->65% and health per boon 9->10 speed her lane farm and turret uptime,
    and Haunt bounty/growth +10% rewards a kit that clears grouped camps from cover
    without eating the +10% Haunt damage.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): the map''s four off-lane corridors
    spread fights away from her turret/wall setup, flattening the hub-fight gain;
    turrets still clear grouped Haunt camps and Barrel Mimics from cover.

    Paint the Town (10-16, indirect): turrets clear the new grouped Haunt camps and
    zone the telegraphed Plaza/Bell Tower hubs, while the objective-parry change punishes
    dives into her wall.'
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
    - Haze
    - Wraith
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Haze 52%,
    Wraith 51%. Worst: Lady Geist 43%.'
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
Kelvin:
  name: Kelvin
  role: support/healer
  archetypes:
  - support/healer
  - late scaler
  tier: S
  trend: rising
  why: Support/healer whose dome is an objective-fight tool at Bell Tower/Sunken Plaza
    and whose Extra Regen/Healing Booster core the Radiant Regeneration trims never
    touched. 11-04 caps stacked anti-heal (4-stack 82.2%->72%), so a team's second
    and third Healbane can't fully blank Frozen Shelter; mobile dive and silence still
    end him.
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
  last_changed_patch: Minor Update - 09-16-2026
  notes: 'Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%
    with 20% faster decay means multi-source anti-heal can''t fully shut off Frozen
    Shelter/Healing Booster; Drifter''s anti-heal bruiser variant is also hit.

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
    - Drifter
    - Paradox
    - Vindicta
    - Grey Talon
    loses_to:
    - Nurse Harrow
    - Holliday
    - Lady Geist
    - Paige
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    67%, Drifter 61%, Paradox 61%, Vindicta 57%, Grey Talon 56%. Worst: Nurse Harrow
    45%, Holliday 48%, Lady Geist 49%, Paige 49%.'
  confidence: 0.55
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


## What to do

Produce the post-patch knowledge base state for the heroes in this batch. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **hero_updates**: for each mover, the fields that changed. Allowed fields: role, archetypes, trend, why, core_items, builds (full replacement list of {name, damage, core_items, popularity, notes}), enabled_by, countered_by, notes. When an item change kills or creates a build, update `builds`, not just `notes`. Set `last_changed_patch` to "Minor Update - 11-26-2026" for heroes that had direct changes. `why` is 1-2 sentences of present-tense state ("strong because X; weak to Y"), not a changelog. `notes` may hold a short changelog line (keep the last 3 lines, newest first). Do not write `tier`, `matchups` or `matchup_notes`: they come from measured match data. Do not touch heroes not in this batch.

   For each hero, output only the fields whose value actually changes. Omit any field that stays the same — omitted fields are kept as-is in the KB. Include `builds` only if at least one build is created, killed, or its core items change; when you include it, it is a full replacement list. Include `matchups` only if a matchup changes.
2. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "hero_updates": {"Hero Name": {"trend": "falling", "why": "...", "core_items": ["..."], "last_changed_patch": "...", "notes": "..."}},
  "change_log": ["Hero Name: trend stable -> falling (Card Trick heal nerfs + Veil Walker loss)", "..."]
}
