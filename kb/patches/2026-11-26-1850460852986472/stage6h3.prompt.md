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
 }
]

## Current hero entries (this batch only)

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
Vyper:
  name: Vyper
  role: gun carry
  archetypes:
  - gun carry
  tier: D
  trend: falling
  why: Pure-gun carry whose spirit-amp splice is already gutted; Buff Containers'
    permanent Bullet Resist rolls tax her damage type and Barrel Mimics punish crate
    chains she cannot disengage from. Mo & Krill's Scorn/Burrow buffs make the lift/combo
    dive on her cleaner.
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
  notes: '11-04: no direct change; Mo & Krill''s Scorn 1.2x->1.3x and Burrow radius
    +0.5m make the lift/combo dive on her cleaner.

    10-20 Shh...: no direct change; Bullet Resist container rolls tax her gun all
    game and Barrel Mimics punish crate chains she cannot disengage from.

    09-16: Slither T3 barrier 5->4s / Petrifying Bola cd 105->115s are cosmetic; the
    real hit is indirect (Mercurial Magnum gut + Plated Armor on-hit fix), tier A->B,
    build pivots to pure gun.'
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
    - Haze
    - Ivy
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    57%, Haze 55%, Ivy 51%. Worst: Lady Geist 43%.'
  confidence: 0.6
  released_on: null
  provisional: false
Sinclair:
  name: Sinclair
  role: burst cast/steal
  archetypes:
  - burst caster
  - mobile assassin
  tier: D
  trend: falling
  why: "Coin-flip kit-steal pick trimmed across the whole kit \u2014 lane (HP regen\
    \ 2->1, bullet 17.76->16.5, falloff 25-61->20-60), utility (Rabbit Hex radius\
    \ 6.5->6m / T3 +3->+2m) and ult (copy duration 12->9s, copied-kit CD 40%->60%)\
    \ \u2014 so his already-thin win-condition leans entirely on stealing a strong\
    \ enemy kit, with Vexing Bolt's objective damage halved."
  core_items:
  - Greater Expansion
  - Superior Duration
  - Mystic Expansion
  - Duration Extender
  - Rapid Recharge
  - Extra Charge
  - High-Velocity Rounds
  - Opening Rounds
  - Monster Rounds
  build_variants:
  - Spirit Duration
  - Lane Gun-Hybrid
  enabled_by:
  - kit stealing
  - parry/bolt utility
  - urn value
  - strong enemy S-tier kits to steal (Yamato, Lash, Apollo)
  countered_by:
  - no draft (cannot force a favourable matchup)
  - mobile divers and bruisers (Lash, Yamato, Holliday, Calico, Drifter)
  - Bebop hook
  - low base survivability
  last_changed_patch: Minor Update - 10-05-2026
  notes: "10-05: broad trim \u2014 HP regen 2->1, gun falloff 25-61->20-60 (also on\
    \ Spectral Assistant), bullet 17.76->16.5, Rabbit Hex radius 6.5->6m / T3 +3->+2m,\
    \ Audience Participation copy 12->9s and copied-kit CD 40%->60%, Vexing Bolt halved\
    \ vs objectives. Still C; the objective-damage cut removes his only structure\
    \ pressure.\n\nChangelog: 09-16 - no Sinclair line; divers that beat him gained\
    \ from the tempo push, his winning matchups (Wraith, Paradox) shrink, and no spirit/duration\
    \ item moved. Net flat.\n\nData disagrees with creators: no Echo Shard in the\
    \ top-15 buys (30d, high rank); the build is duration/cooldown spirit."
  builds:
  - name: Spirit Duration
    damage: spirit
    core_items:
    - Mystic Expansion
    - Rapid Recharge
    - Extra Charge
    - Duration Extender
    - Superior Duration
    - Greater Expansion
    popularity: primary
    notes: Stacks ability/Hex duration and cooldown (Superior Duration + Greater Expansion
      ~80% share) to keep Rabbit Hex and stolen-kit CC on target; the actual zero-variance
      path, not Echo Shard.
  - name: Lane Gun-Hybrid
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Monster Rounds
    - Opening Rounds
    popularity: secondary
    notes: Near-universal early weapon package (buy_min 1.5-4.3) for lane pressure
      and gun-cycle smoothing before pivoting to spirit; ~79% open with HVR/Opening
      Rounds.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.42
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
The Doorman:
  name: The Doorman
  role: utility initiator
  archetypes:
  - initiator
  - burst caster
  tier: D
  trend: stable
  why: Popular but not-winning setup initiator (46.5% WR) whose Call Bell damage is
    fine but whose engage still arrives late; Luggage Cart T2 wall impact 75->90 gives
    the Bell Tower rope-kidnap real damage, yet tempo dive reaches him before the
    door is placed.
  core_items:
  - Mystic Burst
  - Extra Charge
  - Mystic Expansion
  - Rapid Recharge
  - Tankbuster
  - Boundless Spirit
  - Vortex Web
  - Slowing Hex
  - Veil Walker
  build_variants:
  - Bell carry (AoE spirit)
  - Kidnap / utility (Doorway pick)
  enabled_by:
  - Doorway isolate (answers Silver by removing the carry from a fight)
  - Bell Tower single rope + ~280 souls (Doorway kidnap)
  - AoE/charge spirit items (Mystic Expansion, Greater Expansion, Extra Charge)
  - high pick rate keeps a large coordinated-player base
  countered_by:
  - dive tempo (Yamato, Lash, Apollo, Holliday)
  - Doorway range cut 70->65m (08-12)
  - 'tempo meta: early snowball beats his delayed payoff'
  - Vortex Web/Slowing Hex being low-WR bait items
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "10-30 Halloween + Gameplay Update: Luggage Cart T2 wall impact 75->90 is\
    \ a real engage buff (T3 is tagged nerf while the number moves -15s->-18s \u2014\
    \ direction unclear, treat as neutral); Shadow Weave's 6s pre-stealth wind-up\
    \ slows the invis-kidnap line and does not help his setup.\n10-20 Shh...: no direct\
    \ change; Bell Tower's single rope + ~280 souls keeps the Doorway kidnap real\
    \ \u2014 pre-place the door at the base before roping up.\nPaint the Town: no\
    \ direct change; Bell Tower's single rope and ~280-soul payout give his Doorway\
    \ a real kidnap objective play, but tempo dive still beats his setup."
  builds:
  - name: Bell carry (AoE spirit)
    damage: spirit
    core_items:
    - Mystic Burst
    - Extra Charge
    - Mystic Expansion
    - Rapid Recharge
    - Tankbuster
    - Boundless Spirit
    popularity: primary
    notes: Extra charges + AoE expansion + cooldown turn Call Bell into the 50-70k
      damage build creators call the real one; highest-WR staples (Tankbuster 51.2%,
      Boundless Spirit 57.4%).
  - name: Kidnap / utility (Doorway pick)
    damage: spirit
    core_items:
    - Vortex Web
    - Slowing Hex
    - Veil Walker
    - Improved Spirit
    - Greater Expansion
    popularity: secondary
    notes: Doorway-isolate pick build; hit by the 09-16 Veil Walker rework (lost Sprint
      Boots + movespeed-on-break, weakening the escape). Its staples were already
      his worst-WR buys (Vortex Web 45.1%, Slowing Hex 45.3%), matching the creator
      'kidnap build is the noob trap' claim; Shadow Weave is the nominal invis replacement
      but he gains far less from it than a gun carry.
  matchups:
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.55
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
Graves:
  name: Graves
  role: gun carry/summoner split pusher
  archetypes:
  - gun carry
  - split pusher
  - late scaler
  tier: S
  trend: stable
  why: "Trap-clearing gun carry whose ~25-minute window is now funded by the comeback\
    \ package (30% non-hero cap, tick souls to the two poorest, faster deficit secure)\
    \ and whose summoner core got faster with Echo Shard 0.5->0.2s \u2014 but move\
    \ speed 7->6.7, -4% bullet damage per boon and a slower, double-jumpable Grasping\
    \ Hands trim the kiting and poke she needs to reach it."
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
  - Venator in the lobby (gun deletes his traps)
  countered_by:
  - mobile assassins (Holliday, Lash, Yamato, Mina, Calico, Drifter)
  - dive
  - out-scaling gun carries (Haze, Silver, Wraith, Warden)
  - slows
  - anti-gun-carry defences (Bullet Resilience 30->35%, Return Fire's now-visible
    10% bullet resist)
  - Barrel Mimics (crate chains while low HP)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "10-30 Halloween + Gameplay Update: direct nerfs parsed \u2014 move speed\
    \ 7->6.7, bullet damage per boon -4%, Grasping Hands deploy 0.6->0.8s and easier\
    \ to double-jump, Borrowed Decree spawn-time cut moved T2->T3. Offsets: Echo Shard\
    \ post-cast 0.5->0.2s for the summoner core and the comeback package funding her\
    \ ~25-min window. Tier B held, trend rising -> stable; the 56.5%/40.9% snapshot\
    \ still conflicts with the KB's 48.5%/21% and needs a recheck.\n10-20 Shh...:\
    \ tier C->B, trend rising \u2014 trap-clearing into Venator is a real draft lever,\
    \ but Barrel Mimics punish her low-HP, two-stamina crate chains and the corridor\
    \ economy still taxes her scaling window.\n10-16 Paint the Town: her gun destroys\
    \ Venator's traps - genuine utility into an A-tier hero - but the earlier, contested\
    \ soul economy still deletes her ~25-min scaling line."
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
    - Shiv
    - Mina
    - Wraith
    - Bebop
    loses_to:
    - Lady Geist
    - Holliday
    - Haze
    - Abrams
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    58%, Shiv 55%, Mina 55%, Wraith 53%, Bebop 53%. Worst: Lady Geist 41%, Holliday
    47%, Haze 47%, Abrams 48%, Lash 48%.'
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
  why: Riposte now disarms gun carries and holds 0.1s longer, so his parry punish
    converts picks instead of just interrupting; Itani Lo Sahn T3 +60% adds burst.
    Still an immobilize, not a stun, so channeled ults do not break.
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
  - Riposte reliability + 1.5s disable (dash fixes, CC refunds)
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04: Riposte Pommel Hit adds a disarm, T2 +0.6->+0.7s; Itani Lo Sahn T3\
    \ +50->+60%; Pummel ends the target's preexisting parry (wording unclear). Still\
    \ an immobilize, not a stun.\n10-30 Halloween + Gameplay Update: Riposte Pommel\
    \ Hit is now an immobilize + parry disable, not a stun \u2014 0.8->1.5s (T2 +0.4->+0.6s)\
    \ with dash reliability fixes and CC refunds on Flawless Advance/Itani Lo Sahn.\
    \ He loses the channel interrupt (Seven/Bebop/Harrow ults) and Healing Booster's\
    \ gutting thins his sustain; S held, trend rising -> stable.\n10-20 Shh...: no\
    \ direct change; lane pressure converts into lane-adjacent crate routes and Healing\
    \ Snacks, but the objective-parry change makes the Guardian dive a one-shot decision\
    \ \u2014 S held."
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
    - Mina
    - Wraith
    loses_to:
    - Lady Geist
    - Holliday
    - Haze
    - Drifter
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 58%,
    Wraith 58%. Worst: Lady Geist 36%, Holliday 44%, Haze 46%, Drifter 46%, Lash 47%.'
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
