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

## Current hero entries (this batch only)

Rem:
  name: Rem
  role: support/healer
  archetypes:
  - support/healer
  tier: D
  trend: rising
  why: Coin-flip support whose percent-max-HP heal gains relative value now that stacked
    anti-heal reaches 72% at four stacks instead of 82.2%; still loses the heal-slot
    duel to Ivy and the Mo & Krill buffs sharpen a listed loss.
  core_items:
  - Extra Charge
  - Healing Booster
  - Improved Spirit
  - Extra Spirit
  - Arcane Surge
  - Grit
  - Extra Regen
  - Guardian Ward
  - Superior Duration
  - Divine Barrier
  build_variants:
  - Spirit heal support
  - Vitality frontline shell
  - Lane gun package
  enabled_by:
  - percent-max-HP heal
  - cleanse
  - harder Haunt camps reward sustain
  - spread-out vaults (Bell Tower now three)
  - Abrams
  - Billy
  - Shiv
  - Viscous
  - Dynamo
  - Divine Barrier
  countered_by:
  - anti-heal
  - trimmed healing items
  - Ivy
  - Lash
  - Drifter
  - Yamato
  - Holliday
  - tempo meta
  last_changed_patch: Minor Update - 09-16-2026
  notes: "11-04 Minor: no direct change; Healbane's stacked heal-cut ceiling 82.2->72%\
    \ protects his percent-HP heal from multi-source anti-heal, but Mo & Krill's Scorn/Burrow\
    \ buffs sharpen a listed loss \u2014 held D/rising.\n\n10-20 Shh...: no direct\
    \ change; harder corridor camps raise the value of his percent-max-HP heal on\
    \ the farm route, but Healing Snacks do part of his job for free and he still\
    \ loses the heal-slot duel to Ivy \u2014 held B/rising.\n\n09-29 City Never Sleeps:\
    \ no direct change; harder camps reward his sustain and spread-out vaults (Bell\
    \ Tower now three) strengthen his map play, while Healing Snacks slightly cheapen\
    \ dedicated healing - trend up (peercontent)."
  builds:
  - name: Spirit heal support
    damage: spirit
    core_items:
    - Extra Charge
    - Healing Booster
    - Improved Spirit
    - Extra Spirit
    - Arcane Surge
    popularity: primary
    notes: Stacks spirit power and heal amps to scale the percent-max-HP heal and
      Naptime/Pillow Toss utility; the default Rem build (Extra Charge 93% at 5.4
      min).
  - name: Vitality frontline shell
    damage: hybrid
    core_items:
    - Grit
    - Extra Regen
    - Guardian Ward
    - Superior Duration
    - Divine Barrier
    popularity: secondary
    notes: Early survival shell so Rem can hold heal range on the frontline; Divine
      Barrier (45%, 55.8% WR) is the late payoff for fights.
  - name: Lane gun package
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    popularity: niche
    notes: Very early (1.6/4.4 min) last-hit and poke tools for lane control, not
      a carry build.
  matchups:
    beats:
    - Paradox
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    53%. Worst: Lady Geist 34%.'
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
  trend: stable
  why: Front-line gun tank still carried by tempo and Weighted Bola anti-air, but
    Hunter's Aura now needs line of sight and Spirit Shielding lost 3% resist, so
    her clumped-fight shred and defensive layer are both thinner; Point Blank is now
    a real damage slot because Go For The Throat counts it.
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: '10-30 Halloween + Gameplay Update: S -> A. Hunter''s Aura now requires line
    of sight (no through-wall shred) and Spirit Shielding 18->15% trim her core slots;
    anti-heal stacking attacks her Melee Lifesteal/Restorative Shot. Offsets: Go For
    The Throat now counts Point Blank/Opening Rounds, Point Blank slow 2->2.5s, Bola
    grounding fixes, and Rat King''s nerf eases her worst matchup.

    10-16 Paint the Town: no direct change; the contested, earlier soul economy rewards
    her front-line tempo and Weighted Bola anti-air, so tier S holds.

    09-29 City Never Sleeps: no direct change; the frontline/tank archetype is up,
    but the move from lane tempo to farm-route tempo is roughly neutral for a lane-fight
    gun tank, and heavy-melee crate routes need a heavy melee she does not build toward
    (peercontent, low confidence).'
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
    - Paradox
    loses_to:
    - Lady Geist
    - Haze
    - Holliday
    - Mina
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Drifter
    54%, Wraith 52%, Paradox 51%. Worst: Lady Geist 37%, Haze 44%, Holliday 45%, Mina
    49%, Bebop 49%.'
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
  tier: D
  trend: falling
  why: "Flying spirit burster whose pick tools all shrank \u2014 silence T3 +1.25->+0.75s,\
    \ Radiant Daggers 30->25m, Shining Wonder slow/cooldown/bounce/damage down \u2014\
    \ on top of the 10-30 sustain-shell gutting, so she has neither a safe angle nor\
    \ a reliable pick window."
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: measured C -> B post-patch. Dazzling Trick T3 silence +1.25->+0.75s,\
    \ Radiant Daggers 30->25m and 7->6% spirit amp, Shining Wonder slow -32->-28%,\
    \ cooldown 160->170s, bounce 15.5->15m, T2 +90->+80 \u2014 every pick tool shrank\
    \ at once.\n\n10-30 Halloween + Gameplay Update: B -> C. Shining Wonder 140->125\
    \ is the note; the real hit is Radiant Regeneration (0.35->0.25 spirit regen scaling,\
    \ heal-on-cast 65->40, in-combat only) plus Healing Booster losing Extra Regen\
    \ and +3 flat regen, into buffed Decay/Toxic Bullets/stacking Healbane. Spirit\
    \ Shielding 18->15%, HVR 60->45% velocity and Metal Skin's +20% gravity compound\
    \ it; pivot to Spirit Lifesteal + Torment Pulse.\n\n10-20 Shh...: no direct change;\
    \ the off-lane/corridor economy gives her no camp or crate income route, and Barrel\
    \ Mimics tax a low-HP clearer, so the tempo patch keeps her B/falling."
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
    - Paradox
    - Shiv
    - Haze
    - Mina
    - Bebop
    loses_to:
    - Lady Geist
    - Lash
    - Ivy
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    56%, Shiv 52%, Haze 52%, Mina 52%, Bebop 51%. Worst: Lady Geist 40%, Lash 48%,
    Ivy 48%, Holliday 48%.'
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
  trend: rising
  why: "Still the 116-heavy-melee frontline who opens Tough Crates and forces hub\
    \ fights, and 11-04 gave back exactly what 10-30 took \u2014 ammo 24->26, bullet\
    \ damage 5.7->5.8, banner move speed +4m and a -25s ult-cooldown talent \u2014\
    \ so his camp-clear and reset are back online."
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: '11-04 Minor: measured S -> A post-patch. Bullet damage 5.7->5.8, ammo 24->26,
    Rule, Ratannia! move speed +3->+4m and T1 now -25s cooldown; Scrap Grenade fuse-extension
    0.4->0.25s makes the melee-fuse trick less reliable.


    10-30 Halloween + Gameplay Update: S -> A. Scrap Grenade 70->60 (T2 +70->+60,
    T3 300->275), fuse +0.1s; Rule, Ratannia! knockup halved, 160->180s and now goes
    on cooldown if he is stunned before placing; base bullet -5% and growth -20%.
    Haunt camps +10% HP finish the one-button clear. Offsets: Heavy-Melee Cauldrons,
    Healing Snacks 10->14%.


    10-20 Shh...: no direct change; Tough Crates, grouped chasing Haunts, forced Bell
    Tower/Sunken Plaza hubs and Barrel Mimics all point at heavy-melee camp-clear
    frontlines, so the systems patch lifts him A -> S on fit, not numbers - confirm
    against win rate before locking.'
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
      \ the work. Scrap Grenade is no longer a one-button camp clear (fuse +0.1s):\
      \ pull camps with melee first, then grenade the clump."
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
      Superior/Compress Cooldown (57.9%/57.7% WR) are now mandatory rather than optional
      to cover the banner ult's 180s cooldown.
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
  trend: falling
  why: "Grounded regen bruiser whose resist wall and melee both got cut again \u2014\
    \ Spirit Resistance scaling 0.7->0.5, melee damage -10% per boon, Granny melee/debuff\
    \ resist 30->25% \u2014 so the crate-clear and brawl durability that carried her\
    \ S tier are thinner, even at a 56.6% win rate."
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
    \ clears both with Granny Long Legs melee plus a regen stack"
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: S held (measured). Spirit Resistance scaling 0.7->0.5, melee\
    \ damage -10% per boon, Granny Long Legs melee/debuff resist 30->25%, Baba's Brew\
    \ cooldown 27->28s, cycle 1.5->1.6s and burn scaling 0.15->0.13 \u2014 the resist\
    \ wall and crate-clear both thinner.\n\n10-30 Halloween + Gameplay Update: C ->\
    \ D. Baba's Brew order is random each cast on a 1->1.5s cycle (silence 3->2.75s),\
    \ spirit-resist scaling 0.1->0.07, Threadsap 22->16s and cleanse now wipes stolen\
    \ spirit, Granny heavy-melee slow 4->2s; Radiant Regeneration (94% buy) and Healing\
    \ Booster both gutted into an anti-heal patch. Offsets: Heavy-Melee Cauldrons,\
    \ Healing Snacks 10->14%.\n\n10-20 Shh...: no direct change; the new corridors,\
    \ grouped Haunt camps and forced Bell Tower/Plaza fights suit her melee-regen\
    \ clear and arrest the post-10-14 fall, but the barrier/resist cuts still bind\
    \ - trend falling -> stable at C."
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
    - Wraith
    - Shiv
    - Paradox
    - Haze
    - Lady Geist
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    64%, Shiv 62%, Paradox 62%, Haze 57%, Lady Geist 51%. Worst: .'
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
  why: "Zone-control support whose Bishop is the damage while his gun lane stays gutted;\
    \ two of his three worst lanes (Baba, Celeste) were nerfed in 11-04, but Rat King\
    \ \u2014 the third \u2014 was buffed, so the floor rises without a tier move."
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
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-04 Minor: no direct change; Baba (spirit-resist scaling 0.7->0.5, melee\
    \ -10%) and Celeste (silence/cast range/ult) were nerfed, but Rat King \u2014\
    \ his other listed loss \u2014 was buffed, so the floor rises without a tier move\
    \ \u2014 held D/stable.\n\n10-30 Halloween + Gameplay Update: base bullet 30->25\
    \ and -20% headshot gut the HVR/Opening Rounds lane crutch, Rook Battery 1.3->0.9\
    \ scaling is a real damage cut, Develop Queen 210->240s; Setup Bishop is now the\
    \ damage (0.64->0.85 on-square, T1 slow +25%, T3 shred -5%/stack on impact) and\
    \ checkmate is base kit. Max Bishop over Rook Battery. Three losing matchups (Rat\
    \ King, Baba, Celeste) ate major nerfs. C held.\n\n7-day check-in (2026-10-16):\
    \ tier B -> C, WR 45%, PR 61% over 329000 matches. Usage overrides the day-0 'Barrier\
    \ support' and full-gun builds: Divine Barrier/Healbane/Healing Booster/Superior\
    \ Duration and Swift Striker do not appear in high-rank item data. Vindicta now\
    \ reads 48% (even), not the day-0 loss; Baba still 36% despite the 10-14 front-line\
    \ cut (her barrier 1.2->0.7, -7% bullet resist, B->C)."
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
  trend: falling
  why: "Spirit mark-burster whose dive-pick identity got taxed again \u2014 Close\
    \ The Deal execute +75->+55%, Strix Salvo spirit scaling -8%, Chimera Mk1 T2 heal\
    \ 150->125 \u2014 on a 730-HP flyer who must commit; the mark no longer finishes\
    \ targets above half HP."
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: measured B -> S post-patch. Close The Deal execute +75->+55%,\
    \ Strix Salvo spirit scaling -8%, Chimera Mk1 T2 heal 150->125 and heal scaling\
    \ 2.0->1.7 \u2014 the dive-pick pays less and the mark no longer finishes targets\
    \ above half HP.\n\n10-30 Halloween + Gameplay Update: Chimera Mk1 nerfed across\
    \ the board \u2014 jetpack unusable while cursed, slows now cut jetpack impulse\
    \ harder (worse under movement-ability silence), grounding pulls land more reliably.\
    \ HVR 60->45% velocity hits his lone weapon staple; the Close The Deal damage\
    \ fix is the only gain. C held, trend rising -> stable.\n\n7-day check-in (2026-10-20):\
    \ tier C -> C, WR 45%, PR 69% over 446352 matches. Corrected: the usage data kills\
    \ the 'shred/mark gun' identity - Bullet Resist Shredder does not appear at all,\
    \ and the real build is spirit (Extra/Improved Spirit, Mystic Burst at 79-90%)\
    \ with HV Rounds as the lone weapon staple. The old beats list was inverted -\
    \ Celeste (33%) and Graves (32%) are among his worst lanes, not wins. PR 69.1%\
    \ is a new-hero novelty spike (previously 0.2% on a two-day sample), so read WR\
    \ 38.5% and ignore pick rate. Held C/rising: the build finally consolidated and\
    \ WR gained ~3.6 points, but nothing clears 49% head-to-head and the flyer tax\
    \ is intact; upgrade only on ~45%+ WR, drop to D if the spirit capstone stays\
    \ a post-30-min luxury."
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
    notes: Spirit stacking amplifies Strix Salvo marks (1.1 spirit scaling) and the
      75% Close The Deal execute while Mystic Burst/Expansion give the overheat-dive
      AoE; Compress and Superior Cooldown are the late luxuries and Boundless Spirit
      lands ~47 min, after most games are decided.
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
      \ across both builds, not a separate archetype."
  matchups:
    beats: []
    loses_to:
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Lady Geist 41%.'
  confidence: 0.55
  released_on: '2026-10-13'
  provisional: false
Nurse Harrow:
  name: Nurse Harrow
  role: marksman-support hybrid
  archetypes:
  - gun carry
  - support/healer
  tier: A
  trend: stable
  why: Marksman-healer whose Lurking Terrors now fears faster (2->1.75s) and wider
    (vertical 50->65%) with +8% bullet damage, steadying a falling A-tier; her sustain
    is still healing-based into a weaker stacked anti-heal ceiling but single-source
    anti-heal still answers her.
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
  last_changed_patch: Minor Update - 11-04-2026
  notes: "11-04 Minor: B held. Bullet damage +8%, Lurking Terrors fear buildup 2->1.75s\
    \ and vertical angle 50->65% \u2014 faster, wider lockdown steadies a falling\
    \ A-tier; single-source anti-heal still answers her healing-based sustain.\n\n\
    10-30 Halloween + Gameplay Update: Lurking Terrors fear buildup 1.3->2s, T3 immunity\
    \ -> 50% damage reduction, no fear from >50\xB0 above/below the target's view;\
    \ base gun damage -10%, Healing Needles 25->22 (T2 +20->+16) but spirit scaling\
    \ 0.2->0.24; Leech Therapy ground leeches 180s -> 120s + 3s/min and cleared on\
    \ round reset. Anti-heal buffs land on a dedicated healer. B held, trend stable\
    \ -> falling.\n\n7-day check-in (2026-10-27): tier B -> B, WR 51%, PR 63% over\
    \ 607252 matches. Data overrides the day-0 read: Swift Striker, High-Velocity\
    \ Rounds and Active Reload show no meaningful share (Titanic Magazine is the weapon\
    \ core at 98% / 6.7m), and the 7-day spread contains none of the dash assassins\
    \ the fear-cone thesis predicted. Extra Regen is not the trap the previous note\
    \ called it \u2014 97% at 2.1m with a baseline win rate makes it a mandatory lane\
    \ tax for 0 base regen, indifferent rather than informative. Changelog: released\
    \ 2026-10-20 in Shh... This Won't Hurt a Bit., first full-week check (7.3k matches,\
    \ no creator content); nearly every item WR sits at 50.5-51%, so build-level signals\
    \ are weak and confidence is capped."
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
    notes: 'The build lands before 10 minutes and buys uptime, not damage: Titanic
      Magazine (98%) is her fire-rate package and Kinetic Dash plus Extra Stamina
      buy the dash her kit lacks. Healing Booster is out now that it lost Extra Regen
      and +3 flat regen, so Extra Regen carries the lane alone.'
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
      \ win rates \u2014 ability uptime, not raw spirit, is the payload. Lean on Healing\
      \ Needles' 0.2->0.24 spirit scaling rather than flat heal-per-shot, which was\
      \ trimmed twice."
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
      win rate is 'already winning'.
  matchups:
    beats:
    - Abrams
    - Mina
    - Bebop
    - Kelvin
    - Paradox
    loses_to:
    - Holliday
    - Lady Geist
    - Shiv
    - Wraith
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Abrams
    57%, Mina 56%, Bebop 56%, Kelvin 55%, Paradox 54%. Worst: Holliday 48%, Lady Geist
    48%, Shiv 49%, Wraith 50%.'
  confidence: 0.6
  released_on: '2026-10-20'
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
