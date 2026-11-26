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
 }
]

## Current hero entries (this batch only)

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
    \ the roamer slot. His Veil Walker is still stripped and the farm economy gives\
    \ a hook nothing to punish."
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
  last_changed_patch: null
  notes: 'Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give every
    hooked target a free disengage he cannot chase, and a spread corridor farm offers
    a single-target hook nothing to punish.

    Paint the Town (10-16, indirect): a single-target hook cannot punish Haunt/crate
    routing, contested Soul Bags only partly extend his fights, and the roamer slot
    has tilted to Paradox.

    City Never Sleeps: no direct line; the farm/sustain economy plus Paradox''s rise
    down-rank him in the roamer slot.'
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
    - Mo & Krill
    - Pocket
    - Venator
    - Mina
    - Apollo
    loses_to:
    - Lady Geist
    - Nurse Harrow
    - Paige
    - Kelvin
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mo & Krill
    58%, Pocket 55%, Venator 53%, Mina 53%, Apollo 52%. Worst: Lady Geist 39%, Nurse
    Harrow 44%, Paige 45%, Kelvin 46%, Seven 46%.'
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
  why: "Melee-spirit assassin whose burst window grew \u2014 Leaping Slash T3 +60->+90\
    \ and Ava T3 6->8s \u2014 on a jungle that pays 10% more per camp she takes by\
    \ kill rather than clear. The comeback levers punish a snowball that stalls, so\
    \ she is a sharper diver with less margin; stacked-HP frontlines still cap her."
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: 'Halloween 2026 + Gameplay Update (10-30, direct): Leaping Slash T3 +60->+90
    damage and Ava T3 6->8s sharpen her melee-spirit burst and second pick; the raised
    non-hero comeback gold + tick souls punish a snowball that stalls.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): districts and vent invisibility
    extend her roam; cat form still can''t heavy-melee Tough Crates, and the frontline
    meta gives her more unburstable bodies.

    Paint the Town (10-16, indirect): tempo snowball plus new district/Steam-Vent
    routes suit her roam; cat form still cannot heavy-melee Tough Crates, so lean
    kills/off-map souls.'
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
    - Shiv
    - Mina
    loses_to:
    - Lady Geist
    - Haze
    - Wraith
    - Drifter
    - Paradox
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    54%, Shiv 52%, Mina 51%. Worst: Lady Geist 36%, Haze 44%, Wraith 44%, Drifter
    46%, Paradox 49%.'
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
  why: 'Sub-50% poke carry with no camp or crate route: Steam Vents give divers free
    invisibility onto an immobile flyer, and Healing Snacks blunt the chip he converts
    into lane leads. Air-drag and Silver''s bola are unchanged, so C holds.'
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
  notes: "Shh... This Won't Hurt a Bit. (10-20, indirect): Steam Vents give roamers\
    \ a free approach on an immobile flyer, and Healing Snacks blunt the poke he turns\
    \ into lane leads; no camp or crate route suits him.\nPaint the Town (10-16, indirect):\
    \ flyer tax unchanged (air-drag slows, Silver's Weighted Bola) and rising Lash\
    \ (36% for Grey Talon) is his worst lane \u2014 stays C.\nFlyer penalty applied\
    \ per reader correction \u2014 09-16 air-drag slow and Silver's Weighted Bola\
    \ both count against him."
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
    - Shiv
    loses_to:
    - Lady Geist
    - Ivy
    - Abrams
    - Holliday
    - Kelvin
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    53%, Shiv 51%. Worst: Lady Geist 40%, Ivy 41%, Abrams 44%, Holliday 44%, Kelvin
    44%.'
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
  why: "Still the default sustained front line \u2014 Scorn/Burrow, Torment Pulse's\
    \ +4% melee resist and Combo keep him a lockdown tank \u2014 and 11-04 gives back\
    \ some of what 10-30 took: Scorn heal 1.2x->1.3x, Burrow radius +0.5m and Combo\
    \ HP per kill 40->50, plus weaker stacked anti-heal. Spirit per boon 0.6 still\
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: "Minor Update - 11-04-2026 (direct): Scorn heal from heroes 1.2x->1.3x, Burrow\
    \ damage radius +0.5m, Combo HP per kill 40->50; Sand Blast T2 slow/dash retuned\
    \ to -28% (from -24%/-26%), a small buff on both axes. Healbane stack ceiling\
    \ 82.2%->72% indirectly helps Scorn sustain.\nHalloween 2026: spirit per boon\
    \ 1.1->0.6 and -10% spirit damage on every ability; Combo untouched, bullet per\
    \ boon +4% \u2014 move one slot to gun (Bullet Lifesteal/Battle Vest). Torment\
    \ Pulse +4% melee resist up; Decay's deeper self-heal penalty and Healbane heal-on-kill\
    \ 275->170 down.\nShh... This Won't Hurt a Bit. (10-20, indirect): harder Haunt\
    \ camps and contested Buff Containers reward his sustained frontline; objective\
    \ parries no longer reset, trimming the free Guardian-dive chain."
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
    beats:
    - Paradox
    - Wraith
    loses_to:
    - Abrams
    - Bebop
    - Lady Geist
    - Holliday
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    52%, Wraith 52%. Worst: Abrams 38%, Bebop 42%, Lady Geist 46%, Holliday 46%, Lash
    47%.'
  confidence: 0.7
  released_on: null
  provisional: false
Ivy:
  name: Ivy
  role: support/healer
  archetypes:
  - support/healer
  tier: A
  trend: stable
  why: "Still the best peel in the game (Stone Form i-frame/stun) and a 53.7% WR support;\
    \ the 10-30 anti-heal stack that crushed tethers is capped (4-stack 82.2%->72%),\
    \ so her heal path isn't dead \u2014 but Healing Booster/Healing Nova nerfs remain\
    \ and Mo & Krill's buffs make displacement harder to heal through, so the gun\
    \ core is still the build to fund."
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
  last_changed_patch: Minor Update - 09-16-2026
  notes: "Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ and 2-stack 57.8%->54.7% partially reverse the 10-30 tether-heal crush; one\
    \ Healbane on the team is now the right amount. Mo & Krill's Scorn/Burrow buffs\
    \ make his displacement harder to heal through.\nHalloween 2026 (indirect, item-driven):\
    \ Healbane now stacks across sources \u2014 the worst system change for tether\
    \ healing \u2014 Healing Booster lost its Extra Regen upgrade and +3 flat regen,\
    \ and Healing Nova moved to spirit scaling off her gun-first build. Skip the heal\
    \ package.\nShh... This Won't Hurt a Bit. (10-20, indirect): Healing Snacks plus\
    \ spread corridors cut the value of a grouped healer; districts pull her team\
    \ apart, so tether a frontline bruiser sweeping corridors instead of a lane partner."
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
    - Grey Talon
    - Drifter
    - Vindicta
    - Paige
    - Paradox
    loses_to:
    - Seven
    - Kelvin
    - Holliday
    - Nurse Harrow
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    59%, Drifter 58%, Vindicta 57%, Paige 57%, Paradox 57%. Worst: Seven 47%, Kelvin
    48%, Holliday 48%, Nurse Harrow 48%, Abrams 48%.'
  confidence: 0.62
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
Lash:
  name: Lash
  role: mobile initiator
  archetypes:
  - mobile assassin
  - initiator
  tier: A
  trend: rising
  why: "Highest-pick S-tier initiator: his spirit stomp core is untouched, Grapple\
    \ T3 now adds +4m jump velocity, and Steam Vents now add +150% stamina regen \u2014\
    \ the dive-and-re-enter loop he wins on got more fuel. Silver and air-drag slows\
    \ remain the counter."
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "Halloween 2026: Grapple T3 adds +4m jump velocity; Steam Vents now add +150%\
    \ stamina regen, which feeds his dash-and-re-enter pattern. Spirit stomp core\
    \ untouched.\nShh... This Won't Hurt a Bit. (10-20, indirect): districts and Steam\
    \ Vents extend his dive routes beyond three lanes, and hub fights at Bell Tower/Sunken\
    \ Plaza concentrate teams into Ground Strike; objective parries no longer reset.\n\
    Paint the Town: no direct change; new districts/Steam Vents extend his dive routes\
    \ and the green-lane roof/tree keeps permanent lane high ground \u2014 still S."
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
    - Mina
    - Venator
    - Drifter
    - Grey Talon
    - Paige
    loses_to:
    - Lady Geist
    - Kelvin
    - Ivy
    - Bebop
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 58%,
    Venator 56%, Drifter 56%, Grey Talon 55%, Paige 55%. Worst: Lady Geist 40%, Kelvin
    48%, Ivy 48%, Bebop 49%, Seven 50%.'
  confidence: 0.6
  released_on: null
  provisional: false
Viscous:
  name: Viscous
  role: tank/enabler
  archetypes:
  - tank/frontline
  - support/healer
  tier: D
  trend: falling
  why: Splatter T1 and alt-fire growth give his lane poke real numbers, and Cube rescue
    gains from scheduled hub fights, but Mo & Krill's Scorn/Burrow/Combo buffs harden
    the frontline he already loses to and no post-patch win rate proves the 09-16
    cooldown/Cube trims are absorbed.
  core_items:
  - High-Velocity Rounds
  - Mystic Burst
  - Mystic Shot
  - Express Shot
  - Spirit Strike
  - Mystic Expansion
  - Spirit Snatch
  - Tankbuster
  - Superior Cooldown
  build_variants:
  - Spirit-hybrid Splatter/Punch
  - Cooldown Cube support
  enabled_by:
  - Cube rescue
  - Goo Ball T3 spirit scaling
  - Rem
  - Paige
  - tank-frontline comps (Billy, Apollo)
  countered_by:
  - Lash
  - Mo & Krill
  - Drifter
  - Silver (Weighted Bola)
  - tempo snowball meta
  - global slows (slow-as-CC)
  last_changed_patch: Minor Update - 09-16-2026
  notes: '11-04: no direct change; Mo & Krill''s Scorn 1.2x->1.3x, Burrow radius +0.5m
    and Combo HP 40->50 harden the frontline he already loses to.

    Halloween 2026: Splatter T1 +36->+45 damage and +5% alt-fire damage growth per
    boon, Goo Ball melee/Ethereal Shift exploit during cast delay fixed; Express Shot
    secondary-fire -5% sits in his core. Tier holds B.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Bell Tower''s spread vaults
    and four corridors suit Goo Ball traversal, and harder camps plus forced hub fights
    raise Cube rescue value.'
  builds:
  - name: Spirit-hybrid Splatter/Punch
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Mystic Burst
    - Mystic Shot
    - Express Shot
    - Spirit Strike
    - Mystic Expansion
    - Spirit Snatch
    - Tankbuster
    popularity: primary
    notes: Spirit-scaling Splatter and Puddle Punch poke carried by spirit-hybrid
      weapon items; his default lane-and-skirmish shell.
  - name: Cooldown Cube support
    damage: spirit
    core_items:
    - Sprint Boots
    - Veil Walker
    - Improved Spirit
    - Compress Cooldown
    - Superior Cooldown
    - Greater Expansion
    popularity: secondary
    notes: Cooldown-stacking enabler shell that maximizes Cube uptime and Goo Ball
      resets for coordinated rescue plays.
  matchups:
    beats: []
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 49%.'
  confidence: 0.55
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
  trend: rising
  why: 'The economy flipped in his favour: comeback gold and deficit-scaled secure
    fund the slow Affliction ramp. Celeste''s silence/range/ult nerfs soften his worst
    lane, but he still folds to anything that out-ranges or sticks to a low-HP caster.'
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
  notes: "11-04: no direct change; Celeste's silence T3 +1.25->+0.75s, Radiant Daggers\
    \ 30->25m and Shining Wonder 160->170s soften his worst lane.\nHalloween 2026\
    \ (indirect): the comeback levers (non-hero comeback cap 26->30%, tick souls to\
    \ the two poorest, deficit-scaled secure speed) reverse the premise of his B-falling\
    \ read \u2014 the farm bail-out now arrives before his Affliction spike. No core\
    \ item moved.\nChangelog: 09-16 - no direct line; 30-day usage shows no gun build\
    \ (Monster Rounds 92%, Cultist Sacrifice 93%), so the spirit stack stands."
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
    beats: []
    loses_to:
    - Kelvin
    - Lady Geist
    - Venator
    - Shiv
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Kelvin 33%, Lady Geist 37%, Venator 43%, Shiv 43%, Haze 45%.'
  confidence: 0.58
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
