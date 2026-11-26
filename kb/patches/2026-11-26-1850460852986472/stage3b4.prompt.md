# Task: per-hero analysis (hero batch)

Patch: Minor Update - 11-26-2026 (2026-11-26)

## Systems analysis

{
 "systems_changed": [
  {
   "system": "Health curve and per-boon power",
   "change_summary": "Base HP cut 8% and moved into boons, so everyone is squishier early and roughly whole at max boons; simultaneously bullet damage growth per boon rises 5% for every hero except the dedicated gun carries (Haze, Holliday, Venator, Vindicta, Warden, Wraith).",
   "driving_changes": [
    "Hero base health reduced by 8%. The health is redistributed into boons, so total health at max boons is roughly the same.",
    "Bullet damage growth per boon increased for all heroes by 5% (except for Haze, Holliday, Venator, Vindicta, Warden, Wraith)"
   ],
   "magnitude": "major",
   "effect_on_play": "Lane phase is more lethal and early all-ins pay off, while the late-game gun curve rises for everyone except the pure gun carries — narrowing the gap between dedicated shooters and hybrid/bruiser kits."
  },
  {
   "system": "Early-kill and comeback economy",
   "change_summary": "First blood is worth more, comeback souls are trimmed ~5%, and the redistribution of a leading player's comeback souls now scales from 0% at team average to 80% at 20% above it instead of a flat 70%.",
   "driving_changes": [
    "First kill bonus for each player increased from 125 to 175 souls",
    "Comeback souls from all sources reduced by ~5%",
    "Players above their own team's average net worth have a portion of their comeback souls redirected... scales from 0% at the team average up to 80% at 20% above it (previously a flat 70%...)"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Snowballing is cheaper and the trailing team's catch-up is slower; the one buff is that a fed player on a losing team keeps more of their own comeback souls, so the carry recovers rather than the two poorest."
  },
  {
   "system": "Soul orb and healing orb pickup",
   "change_summary": "Troopers drop orbs from 42m instead of 45m and all ground orbs have 7% less pickup range.",
   "driving_changes": [
    "Range for troopers to drop a soul orb reduced from 45m to 42m",
    "Soul orb and healing orbs on the ground now have a 7% reduced pickup range"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Safe max-range farming and last-hit-from-afar are worse; you must stand closer to the wave, which rewards in-wave bruisers and punishes poke/siege farmers and anyone kiting at the edge."
  },
  {
   "system": "Trooper threat",
   "change_summary": "Troopers deal 10% more damage to heroes.",
   "driving_changes": [
    "Trooper damage against heroes increased by 10%"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Diving under a wave and extended trades in lane cost more HP, so wave management and clearing before an all-in matter more; it blunts reckless early dives even as early kills got richer."
  },
  {
   "system": "Crates",
   "change_summary": "Crate souls rescaled to a lower base with a steeper per-minute growth; the crossover is around 25 minutes, so crates pay less early and more late.",
   "driving_changes": [
    "Basic crates souls value rescaled from 23 + 1.8/minute to 18 + 2.0/minute",
    "Heavy crates souls value rescaled from 46 + 3.6/minute to 36 + 4.0/minute"
   ],
   "magnitude": "minor",
   "effect_on_play": "Early crate-farming routes are worth less, so lane and Haunt income dominate the opening; late-game crate sweeps (Heavy Melee access) become a real income line."
  },
  {
   "system": "Health snacks",
   "change_summary": "Floating health snacks respawn 60s faster and have a slightly larger pickup radius.",
   "driving_changes": [
    "Floating health snacks respawn time reduced from 180s to 120s",
    "Floating health snacks pickup range increased from 3m to 3.5m"
   ],
   "magnitude": "minor",
   "effect_on_play": "Lane and jungle sustain is more forgiving, softening the new early lethality for heroes who route through snack spawns."
  },
  {
   "system": "Haunts (jungle)",
   "change_summary": "Haunts pay 5% less but hit 30% harder, gain 5% bullet and 10% spirit resist, and contested Haunt souls secure up to 75% faster when trailing; Sinner's Sacrifice adds 1% max HP damage per hit.",
   "driving_changes": [
    "Haunts bounty reduced by 5%",
    "Haunts abilities now do 30% more damage",
    "Haunts Bullet Resist increased by 5%",
    "Haunts Spirit Resist increased by 10%",
    "Haunted Souls secure rate when trailing increased from up to 50% faster to 75% faster",
    "Sinner's Sacrifice damage per hit increased from 80 to 80 + 1% Max HP"
   ],
   "magnitude": "major",
   "effect_on_play": "Jungle is more dangerous and slightly less rewarding, so squishy one-cycle clearers bleed more HP and sustain/lifesteal clearers gain relative; the trailing secure buff keeps contested camps a comeback lever."
  },
  {
   "system": "Midboss",
   "change_summary": "Midboss HP drops sharply early (15600+234/min to 12500+250/min) but it hits 30% harder, roars at 30%, and fire-rate reductions are half as effective against it.",
   "driving_changes": [
    "Midboss health reduced from 15600 + 234/minute to 12500 + 250/minute",
    "Midboss damage increased by 30%",
    "Midboss global roar threshold increased from 25% to 30%",
    "Midboss Fire Rate reductions now have 50% reduced effectiveness against midboss"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Midboss is takeable earlier by a coordinated group but is far less soloable and harder to cheese with fire-rate slows, pushing it toward a team objective that converts a lead into a Rejuv push sooner."
  },
  {
   "system": "Damage amp and penalty stacking",
   "change_summary": "Amps and penalties (Rebuttal, Inhibitor, Cheat Death, Curse, Eldritch Shot, etc.) now apply to all Weapon, Melee and Spirit damage including flat item/ability damage and weapon-scaling abilities, stack diminishingly across all damage types, and summons inherit the owner's current amps.",
   "driving_changes": [
    "Damage amps and damage penalties on the attacker... now apply to all of their Weapon, Melee and Spirit damage",
    "Multiple damage amps now stack diminishingly for all damage types",
    "Summons now use their owner's current damage amps and penalties rather than the ones active when they were spawned",
    "Outgoing Spirit Damage Reductions... now apply to all Spirit Damage, including flat damage from items"
   ],
   "magnitude": "major",
   "effect_on_play": "Damage-amp items and abilities are stronger and more universal, raising burst ceilings for casters and assassins; stacking multiple amps is less efficient, so one big amp beats two small ones."
  },
  {
   "system": "Permanent buffs (Buff Containers)",
   "change_summary": "Resist, ability range and move-speed tiers from permanent buffs all rise, and the ability-radius bug on tiers 2-3 is fixed.",
   "driving_changes": [
    "Permanent Buffs: Bullet Resist increased from 0.5/0.75/1% to 0.5/1/1.5%",
    "Permanent Buffs: Spirit Resist increased from 0.5/0.75/1% to 0.5/1/1.5%",
    "Permanent Buffs: Ability Range increased from 0.25/0.5/0.75% to 0.5/0.75/1%",
    "Permanent Buffs: Move Speed increased from 0.1/0.2/0.3m to 0.1/0.2/0.4m"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Contesting Buff Containers compounds into a bigger late-game stat edge, rewarding map control and scaling heroes who can afford to detour for them."
  },
  {
   "system": "Unstable Rift",
   "change_summary": "Trailing bonuses now max at a 20% net-worth deficit instead of 15%, so the Rift gives less help at small gaps.",
   "driving_changes": [
    "Unstable Rift: Trailing bonuses (resists, capture speed and trooper count) now reach their max at a 20% net worth deficit instead of 15%"
   ],
   "magnitude": "minor",
   "effect_on_play": "A modestly-behind team gets a weaker Rift swing, so the objective is less of a free comeback button for small deficits."
  },
  {
   "system": "Movement tech",
   "change_summary": "Failed air jumps add escalating air drag to the next ground jump, and heavy melee now resolves immediately when you are immobilized or knocked up mid-swing.",
   "driving_changes": [
    "Failed air jumps will make your next ground jump have increasing air drag for each consecutive failed jump",
    "Heavy Melee: Becoming immobilized during the attack now resolves the punch immediately",
    "Heavy Melee: Being knocked up during the attack now resolves the punch immediately"
   ],
   "magnitude": "minor",
   "effect_on_play": "Bunnyhop macro tech is taxed, and heavy melee (crate access, melee trades) is more reliable under CC."
  },
  {
   "system": "Rejuv crystal",
   "change_summary": "Claiming a rejuv crystal now dispels non-ult debuffs before the heal.",
   "driving_changes": [
    "Claiming a rejuv crystal now also dispels non-ult debuffs on your hero (before the heal)"
   ],
   "magnitude": "minor",
   "effect_on_play": "Rejuv is a stronger reset for a debuffed team, making the post-Midboss push safer."
  }
 ],
 "tempo_shift": {
  "direction": "toward_tempo",
  "confidence": 0.58,
  "why": "First-kill bonus up, comeback souls down ~5%, weaker Rift trailing bonuses and squishier early HP all reward converting an early lead; the counter-currents (per-boon bullet growth, late crate value, stronger permanent buffs) push power later but don't restore the comeback levers."
 },
 "archetype_effects": [
  {
   "archetype": "gun carry",
   "direction": "down",
   "magnitude": "moderate",
   "why": "The +5% bullet damage growth per boon explicitly excludes Haze, Holliday, Venator, Vindicta, Warden and Wraith, and the 7% orb pickup cut punishes their safe ranged farm."
  },
  {
   "archetype": "burst caster",
   "direction": "up",
   "magnitude": "moderate",
   "why": "The damage-amp rework makes amps apply to flat ability and item damage, and 8% lower base HP means burst kills earlier."
  },
  {
   "archetype": "mobile assassin",
   "direction": "up",
   "magnitude": "minor",
   "why": "Richer first blood (175) plus the amp rework raise pick-off value, though the air-jump drag nerf trims escape tech."
  },
  {
   "archetype": "poke/siege",
   "direction": "down",
   "magnitude": "moderate",
   "why": "Reduced orb drop (42m) and pickup range force closer positioning, undoing the safe max-range farm these kits rely on."
  },
  {
   "archetype": "late scaler",
   "direction": "up",
   "magnitude": "minor",
   "why": "Per-boon bullet growth, higher crate value after ~25 min and stronger permanent buffs compound, even as comeback souls were trimmed."
  },
  {
   "archetype": "tank/frontline",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "8% lower base HP hurts early, but Haunt damage +30% makes their safer jungle clear and the resist permanent-buff buffs offset it."
  },
  {
   "archetype": "lane bully",
   "direction": "up",
   "magnitude": "minor",
   "why": "First-kill bonus and squishier early HP reward early pressure, though +10% trooper damage makes dives riskier."
  },
  {
   "archetype": "support/healer",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "Faster health-snack respawns help sustain, but nothing in the systems layer moves heal throughput."
  }
 ],
 "intent_read": "Valve is tightening the early game: squishier bases, richer first blood and trimmed comeback levers push teams to convert leads before the trailing side recovers, while the per-boon bullet growth and stronger permanent buffs keep the late game from flattening. The Haunt and Midboss changes read as making jungle and the central objective riskier, team-oriented commitments rather than solo-farm or solo-cheese lines."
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

## Direct hero changes in this patch (grouped by hero; heroes not listed had no direct changes)

Venator:
  - [rework] Rejuvenator: Bounty for punching the crystal is now split evenly among the whole team instead of going to the player who punched it
  - [fix] Melee: Venator: Fixed Melee Resist not including Bullet Resist gained from boons
  - [rework] Consecrating Grenade: Venator: Consecrating Grenade - No longer bounces off small ledges like curbs, gutters and stairs
  - [buff] Gutshot: Venator: Gutshot - Cooldown reduced from 23s to 20s
  - [rework] Gutshot: Venator: Gutshot - Hitting an enemy during a ledge grab now breaks the grab before applying knockback
  - [fix] Gutshot: Venator: Gutshot - Fixed being able to wall stun enemies by looking up in certain areas
  - [fix] Gutshot: Venator: Gutshot - Fixed not hitting enemies hidden in Steam Vents
  - [rework] Hex-Lined Snap Trap: Venator: Hex-Lined Snap Trap - Can no longer be destroyed until it has armed
  - [rework] Hex-Lined Snap Trap: Venator: Hex-Lined Snap Trap - No longer bounces off small ledges like curbs, gutters and stairs
  - [fix] Hex-Lined Snap Trap: Venator: Hex-Lined Snap Trap - Fixed abilities colliding with the trap before it has armed
  - [fix] Hex-Lined Snap Trap: Venator: Hex-Lined Snap Trap - Fixed traps being destroyed by abilities that deal weapon damage
  - [rework] Hex-Lined Snap Trap: Venator: Hex-Lined Snap Trap - T3 now amplifies your pure damage
  - [fix] Ira Domini: Venator: Ira Domini - Fixed getting stuck zoomed in when activating it while zoomed
  - [fix] Ira Domini: Venator: Ira Domini - Fixed the crosshair disappearing between shots when hero themed crosshairs are disabled
Abrams:
  - [fix] Shoulder Charge: Abrams: Shoulder Charge - Fixed enemies stunned by the charge not being slowed
  - [fix] Shoulder Charge: Abrams: Shoulder Charge - Fixed targets being pulled out of the charge by Hex-Lined Snap Trap
  - [fix] Seismic Impact: Abrams: Seismic Impact - Fixed Paradox's Kinetic Carbine causing the slam to go off in mid-air
  - [fix] Seismic Impact: Abrams: Seismic Impact - Fixed Bebop's Grapple Arm causing the slam to go off in mid-air when hooked during the dive
Apollo:
  - [buff] Disengaging Sigil: Apollo: Disengaging Sigil - Cooldown reduced from 12s to 11s
  - [fix] Disengaging Sigil: Apollo: Disengaging Sigil - Fixed the cooldown not starting until the T3 recast was used or expired
  - [rework] Flawless Advance: Apollo: Riposte - Can now be cast during Flawless Advance (cancels the dash, like parrying)
  - [rework] Riposte: Apollo: Riposte - Pommel Hit on enemy will now knock them up and backwards slightly, applying a 50% slow and preventing stamina usage for 2s (no longer immobilizes, disarms or has any effect on parry state)
  - [rework] Riposte: Apollo: Riposte - Pommel Hit now does bonus spirit damage on impact (100 + 1.5 spirit scaling)
  - [rework] Riposte: Apollo: Riposte - Pommel Hit no longer reduces melee resist
  - [rework] Riposte: Apollo: Riposte - No longer triggers off of bullets (only abilities and items)
  - [rework] Riposte: Apollo: Riposte - Now reflects all bullets to the attackers during the duration (doesn't trigger riposte)
  - [rework] Riposte: Apollo: Riposte - Bullets from troopers, haunts and objective bullets now reflect again
  - [rework] Riposte: Apollo: Riposte - Now deflects all ability damage during the window and lets you target any enemy that hit you to do a Pommel Hit on them (and only them, can no longer pommel hit someone that didn't hit you)
  - [rework] Riposte: Apollo: Riposte - Enemies who triggered it are now highlighted for Apollo
  - [nerf] Riposte: Apollo: Riposte - T1 increased from -8s Cooldown to -9s
  - [buff] Riposte: Apollo: Riposte - T2 changed from "-25% Melee Resist and +0.7s Immobilize Duration" to "+100 Damage and +1s debuff duration"
  - [nerf] Flawless Advance: Apollo: Flawless Advance - Cooldown increased from 26s to 30s
  - [rework] Flawless Advance: Apollo: Flawless Advance - Cooldown now starts immediately rather than after the recasts were used or expired
  - [rework] Itani Lo Sahn: Apollo: Itani Lo Sahn - Enemies below the bonus damage health threshold now show a health bar indicator
Baba:
  - [neutral] Baba: Adjustments to the bullet spread
  - [nerf] Baba: Spirit resist scaling reduced from 0.05 to 0.02
  - [nerf] Baba: Move speed reduced from 6.5m to 6.4m
  - [nerf] Threadsap: Baba: Threadsap - Duration reduced from 16s to 10s
  - [nerf] Threadsap: Baba: Threadsap - T2 duration reduced from +8s to +6s
  - [buff] Threadsap: Baba: Threadsap - Spirit damage per bullet increased from 8 to 12
  - [rework] Baba's Brew: Baba: Baba's Brew - Can now be started while riding a zipline
  - [rework] Baba's Brew: Baba: Baba's Brew - Brew bar segments are now always colored and show an icon for each brew
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Getting parried now stuns you (like normal melees)
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Heavy Melee now takes less time to play out (0.1s difference)
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Light and Heavy melee cooldown times are now the same as normal melees (a minor nerf to light melee and a minor buff to heavy melee)
  - [rework] Granny Long Legs: Baba: Granny Long Legs - Heavy Melee no longer hits enemies through walls
  - [fix] Granny Long Legs: Baba: Granny Long Legs - Fixed being castable while Rabbit Hexed
  - [buff] Feed The Birds: Baba: Feed The Birds - Range increased from 18m to 20m
  - [buff] Feed The Birds: Baba: Feed The Birds - Max Damage increased from 450 to 650
  - [neutral] Feed The Birds: Baba: Feed The Birds - Time To Max Stacks increased from 3.5s to 4s
  - [rework] Feed The Birds: Baba: Feed The Birds - The pigeon transformation is now blocked if the target is invulnerable or unstoppable when the final pigeon lands (e.g. during Yamato's Shadow Transformation)
  - [rework] Feed The Birds: Baba: Feed The Birds - Baba now sees which individual lock-ons are losing line of sight during the channel
  - [rework] Feed The Birds: Baba: Feed The Birds - Now shows its range indicator while channeling
  - [fix] Feed The Birds: Baba: Feed The Birds - Fixed enemies killed as a pigeon sometimes respawning as a pigeon
Bebop:
  - [fix] Grapple Arm: Bebop: Grapple Arm - Fixed not counting as a Light Melee for items like Spirit Strike, Spirit Snatch, Melee Lifesteal and Lifestrike (it was getting their full Heavy Melee value)
Billy:
  - [fix] Rising Ram: Billy: Rising Ram - Fixed Paradox's Kinetic Carbine stopping the charge in place (it now resumes once the Time-Stop ends)
  - [rework] Bashdown: Billy: Bashdown - Becoming immobilized during the ability now resolves the slam faster
  - [fix] Blasted: Billy: Blasted - Fixed bullet damage amp not working against barriers
  - [fix] Blasted: Billy: Blasted - Fixed bullet damage amp only applying to every other bullet at low weapon damage
Calico:
  - [rework] Leaping Slash: Calico: Leaping Slash - Now stops and slashes as soon as it reaches an enemy hero in its path (rather than right after the target)
  - [buff] Leaping Slash: Calico: Leaping Slash - T3 increased from +90 Damage to +100
  - [neutral] Leaping Slash: Calico: Leaping Slash - T3 increased from 50% CD Reduction on Hero Hit to 60%
Celeste:
  - [fix] Light Eater: Celeste: Light Eater - Fixed not hitting enemies hidden in Steam Vents
  - [fix] Radiant Daggers: Celeste: Radiant Daggers - Fixed Spirit Damage amp not applying to flat Spirit Damage (Stalker, etc)
Deadman Danny:
  - [neutral] Deadman Danny: Momentum preservation upon using the jetpack increased slightly
  - [neutral] Deadman Danny: Somewhat decreased jetpack's ability to switch directions to reduce erratic motion in the air
  - [nerf] Strix Salvo: Deadman Danny: Strix Salvo - Cooldown increased from 25s to 26s
  - [nerf] Strix Salvo: Deadman Danny: Strix Salvo - Spirit scaling reduced from 0.681 to 0.62
  - [nerf] Chimera Mk1: Deadman Danny: Chimera Mk1 - Explosion radius reduced from 8m to 6.5m
  - [neutral] Chimera Mk1: Deadman Danny: Chimera Mk1 - Reduced distance that Danny returns to the air after impacting an enemy while overheating
  - [fix] Jettison Fuel: Deadman Danny: Jettison Fuel - Fixed it not triggering Spellslinger and Radiant Regeneration
  - [rework] Close The Deal: Deadman Danny: Close The Deal - Enemies below the bonus damage health threshold now show a health bar indicator
The Doorman:
  - [rework] Doorway: Doorman: Doorway - The second door's placement range outline is now shown to Doorman for as long as the first door is waiting for its partner, instead of only while the ability is selected
  - [fix] Luggage Cart: Doorman: Luggage Cart - Fixed the cart being removed from the world when contacting Paradox Time Wall
Graves:
  - [fix] Graves: Fixed not gaining the Split Shot weapon damage bonus when hitting multiple heroes
  - [buff] Graves: Cycle rate increased by 5% (means fire rate is 5% less)
  - [nerf] Graves: Move speed reduced from 6.7m to 6.5m
  - [rework] Graves: Ghouls now do 25% less damage to objectives
Holliday:
  - [nerf] Holliday: Ammo reduced from 10 to 8
  - [nerf] Holliday: Bullet damage per boon reduced from 1.144 to 1.05
  - [nerf] Crackshot: Holliday: Crackshot spirit scaling reduced from 1.116 to 0.9
Infernus:
  - [fix] Napalm: Infernus: Napalm - Initial radius increased from 0.5m to 0.75m to help fix some cases where it misses (radius at max range unchanged at 5.5m)
Ivy:
  - [nerf] Ivy: Health per boon reduced by 6%
  - [buff] Stone Form: Ivy: Stone Form - T2 changed from "-25s Cooldown" to "+0.75s Stun Duration"
  - [buff] Stone Form: Ivy: Stone Form - T3 changed from "+0.75s Stun Duration and increased Damage spirit scaling" to "-25s CD and increased Damage spirit scaling"
  - [nerf] Stone Form: Ivy: Stone Form - T3 spirit scaling reduced from +1.5 to +1.2
  - [nerf] Air Drop: Ivy: Air Drop - T1 changed from "300 Barrier to Ivy" to "+32% Slow for 3s on enemies hit"
  - [buff] Air Drop: Ivy: Air Drop - T2 changed from "+32% Slow for 3s on enemies hit" to "300 Barrier to Ivy"
Kelvin:
  - [rework] Ice Path: Kelvin: Ice Path - Heroes that break a path piece now also break the adjacent pieces
  - [rework] Ice Path: Kelvin: Ice Path - Knocked down heroes now break the path pieces they are on
  - [neutral] Ice Path: Kelvin: Ice Path - T3 reduced from 35% Spirit to 30%
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - Cooldown increased from 28s to 29s
  - [neutral] Arctic Beam: Kelvin: Arctic Beam - Time to max debuff increased from 2s to 2.5s
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - Spirit scaling reduced from 0.38 to 0.32
  - [nerf] Arctic Beam: Kelvin: Arctic Beam - T2 reduced from +0.6 spirit scaling to +0.5
  - [fix] Frozen Shelter: Kelvin: Frozen Shelter - Fixed Ricochet triggering when shooting the dome or sloped ground inside it
Lady Geist:
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - Spirit scaling reduced from 1.35 to 1.3
  - [neutral] Essence Bomb: Lady Geist: Essence Bomb - Arm time increased from 0.65s to 0.8s
  - [buff] Essence Bomb: Lady Geist: Essence Bomb - Self damage increased from 30% to 50%
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - Damage reduced from 90 to 85
  - [nerf] Essence Bomb: Lady Geist: Essence Bomb - T2 reduced from +50 Damage to +45
Lash:
  - [fix] Flog: Lash: Flog - Fixed not hitting enemies hidden in Steam Vents
  - [rework] Death Slam: Lash: Death Slam - Lash now sees which individual latches are losing line of sight during the channel
  - [fix] Death Slam: Lash: Death Slam - Fixed enemies standing on certain surfaces (e.g. the bridge in the Patron base) not being lifted
  - [fix] Death Slam: Lash: Death Slam - Fixed enemies near ledges, signs and cliff edges getting caught on geometry during the lift and being slammed in place
McGinnis:
  - [fix] Medicinal Specter: McGinnis: Medicinal Specter - Fixed a recent regression where it could block bullets from dealing damage
Mina:
  - [nerf] Mina: Base health regen reduced from 2 to 1.5
  - [fix] Rake: Mina: Rake - Fixed heal on kill not scaling with Heal Amp
  - [fix] Rake: Mina: Rake - Fixed not hitting enemies hidden in Steam Vents
  - [nerf] Sanguine Retreat: Mina: Sanguine Retreat - T3 reduced from +4m Range to +3m
  - [fix] Sanguine Retreat: Mina: Sanguine Retreat - Fixed being unable to reload while holding bonus bullets when the magazine wasn't full
  - [fix] Sanguine Retreat: Mina: Sanguine Retreat - Fixed the 2nd to 3rd cast with the T3 having no recast delay
  - [nerf] Love Bites: Mina: Love Bites - Bonus damage spirit scaling reduced from 1.85 to 1.5
  - [rework] Love Bites: Mina: Love Bites - T2 now also increases spirit scaling by +0.35
Mirage:
  - [fix] Dust Devil: Mirage: Dust Devil - Fixed Paradox's Kinetic Carbine stopping the tornado in place (it now resumes once the Time-Stop ends)
  - [fix] Dust Devil: Mirage: Dust Devil - Fixed the cooldown not starting until the T3 recast was used or expired
  - [rework] Traveler: Mirage: Traveler - Using Alt-Cast will now target your healing area
Mo & Krill:
  - [buff] Mo & Krill: Ammo increased from 20 to 25
  - [fix] Scorn: Mo & Krill: Scorn - Fixed healing from bonus damage triggered by Scorn not counting damage absorbed by barriers
  - [rework] Burrow: Mo & Krill: Burrow - Now passes under Doorman's Luggage Cart
  - [fix] Combo: Mo & Krill: Combo - Fixed Mo & Krill being flung away when using Combo on a tethered enemy or an enemy on a rope
Nurse Harrow:
  - [neutral] Nurse Harrow: Bullet velocity reduced by 30% and gets slower more aggressively over long distances
  - [nerf] Leech Therapy: Nurse Harrow: Leech Therapy - Projectile speed reduced by 15%
Paradox:
  - [nerf] Kinetic Carbine: Paradox: Kinetic Carbine - Max damage reduced from 125% to 110%
  - [nerf] Kinetic Carbine: Paradox: Kinetic Carbine - T3 Max damage reduced from +55% to +40%
Rat King:
  - [neutral] Royal Pestments: Rat King: Royal Pestments - T2 Bullet Return Chance increased from 15% to 20%
  - [fix] Royal Pestments: Rat King: Royal Pestments - T3 Fixed not working vs shotgun type weapons dealing over 250 damage
  - [buff] Rule, Ratannia!: Rat King: Rule, Ratannia! - Move Speed increased from 4m to 5m
  - [buff] Rule, Ratannia!: Rat King: Rule, Ratannia! - Knockup duration increased by 35%
Shiv:
  - [fix] Slice and Dice: Shiv: Slice and Dice - Fixed Paradox's Kinetic Carbine ending the dash early
  - [neutral] Slice and Dice: Shiv: Slice and Dice - T2's "-4% Spirit Resist" and T3's "+50 Impact Damage" have been swapped
  - [fix] Bloodletting: Shiv: Bloodletting - Fixed bug allowing damage blocked by both Plated Armor and Spellbreaker being added to deferred damage on block
  - [nerf] Killing Blow: Shiv: Killing Blow - T3 Enemy Health Threshold reduced from 10% to 8%
Silver:
  - [fix] Boot Kick: Silver: Boot Kick - Fixed Paradox's Kinetic Carbine stopping the leap in place (it now resumes once the Time-Stop ends)
  - [rework] Entangling Bola: Silver: Entangling Bola - The tooltip now shows which movement abilities it disables and flying abilities it interrupts for each enemy hero
  - [fix] Silver: Lycan Claws - Fixed being unable to hit invisible enemies
  - [fix] Silver: Go For The Throat - Fixed being unable to hit invisible enemies
  - [fix] Silver: Tail Whack - Fixed not hitting enemies hidden in Steam Vents
Sinclair:
  - [rework] Vexing Bolt: Sinclair: Vexing Bolt - No longer does reduced damage to objectives
Solomon:
  - [rework] Setup Bishop: Solomon: Setup Bishop - Upgrading to T2 with a bishop already deployed now opens the recast window for the second bishop instead of requiring a recall
  - [fix] Rook Battery: Solomon: Rook Battery - Fixed being removed from the world when contacting Violet Living Ink (Draw) or Paradox Time Wall
  - [fix] Rook Battery: Solomon: Rook Battery - Fixed rooks being destroyed when hitting a heavy crate instead of reflecting
Violet:
  - [fix] Living Ink: Violet: Living Ink - Fixed Draw strokes causing the Mid-Boss to spawn underground
  - [fix] Living Ink: Violet: Living Ink - Fixed it's bullet damage having falloff
  - [neutral] Living Ink: Violet: Living Ink - Melee troopers (allied and enemy) now swing at a drawing that blocks their path, takes 5 hits from a melee trooper to break it (~5.7s)
  - [rework] Living Ink: Violet: Living Ink - Drawing is now cancelled if the stroke being drawn gets broken (previously it kept drawing invisible paint)
  - [buff] Living Ink: Violet: Living Ink - T3 bullet damage increased from +30% to +45%
Viscous:
  - [rework] Viscous: Now has 10% headshot resist
  - [nerf] Viscous: Alt Fire ammo reduced from 5 to 4
  - [rework] Splatter: Viscous: Splatter - No longer bounces off small ledges like curbs, gutters and stairs
  - [fix] Puddle Punch: Viscous: Puddle Punch - Fixed punches not hitting enemies under low ceilings like bridges and doorways
  - [fix] Puddle Punch: Viscous: Puddle Punch - Fixed not hitting enemies hidden in Steam Vents
  - [fix] Goo Ball: Viscous: Goo Ball - Fixed sometimes bouncing off a curb like a wall when landing on it
Warden:
  - [buff] Warden: Health per boon increased by 8%
  - [rework] Willpower: Warden: Willpower - T1 now also increases the barrier by +50
  - [buff] Last Stand: Warden: Last Stand - Hero Lifesteal increased from 75% to 90%
  - [buff] Last Stand: Warden: Last Stand - Non-Hero Lifesteal increased from 10% to 15%
Wraith:
  - [nerf] Wraith: Health regen reduced from 2 to 1
  - [nerf] Wraith: Move speed reduced from 7.2m to 6.8m
  - [nerf] Wraith: Sprint speed reduced from 1.6m to 1.2m (still scales with spirit power)
  - [nerf] Card Trick: Wraith: Card Trick - Card generation speed reduced by 20%
  - [fix] Card Trick: Wraith: Card Trick - Fixed cards flying off into the sky when targeting a dropped Patron (and various issues targeting near a Patron)
  - [fix] Card Trick: Wraith: Card Trick - Fixed cards flying over knocked down heroes instead of hitting them (e.g. after a parry)
  - [nerf] Full Auto: Wraith: Full Auto - T3 spirit scaling reduced from +0.045 to +0.03
  - [rework] Telekinesis: Wraith: Telekinesis - The tooltip now shows which movement abilities it disables for each enemy hero
Yamato:
  - [fix] Yamato: Shadow Tranformation - Fixed issues casting your other abilities as the transformation ends
  - [fix] Shadow Transformation: Yamato: Shadow Transformation - Fixed being able to waste stamina and an air dash while transforming

## Knowledge base: the heroes in this batch plus their matchup partners (pre-patch)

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
    - Paradox
    loses_to:
    - Seven
    - Nurse Harrow
    - Lady Geist
    - Vindicta
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    63%, Mo & Krill 62%, Shiv 58%, Grey Talon 56%, Paradox 55%. Worst: Seven 43%,
    Nurse Harrow 43%, Lady Geist 44%, Vindicta 47%, Holliday 48%.'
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
Violet:
  name: Violet
  role: spirit zone-control caster
  archetypes:
  - spirit carry
  - burst caster
  - initiator
  - late scaler
  tier: D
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
  notes: "11-04 Minor: no direct change; Healbane's stacked heal-cut ceiling 82.2->72%\
    \ is the one item-side relief for her Radiant Regeneration/Mystic Regeneration/Healing\
    \ Booster stack, while Baba's resist/melee cuts soften a listed loss and Rat King's\
    \ buffs worsen another \u2014 held B, trend falling -> stable.\n\n10-30 Halloween\
    \ + Gameplay Update: B -> C. Abstract Landscape 165->180s, 0.04->0.01 duration\
    \ scaling, ends on death, 0.5->0.75s re-apply and T3 ink destructible again; Still\
    \ Life stun 1.0->0.9s, LOS required at channel end, T1 regen only while drawing\
    \ (0.25->0.15). Spirit Lifesteal 6->8 spirit / 13->15% is the replacement sustain;\
    \ anti-heal stacking taxes the rest.\n\n7-day check-in (2026-10-23): tier B ->\
    \ C, WR 50%, PR 64% over 539876 matches. Data corrects the day-0 read: B/rising\
    \ was a tooltip judgment, so C is a correction, not a decline \u2014 46.1% WR\
    \ at 70.9% PR, and she loses to frontline brawlers rather than punishing melee.\
    \ Watch whether her WR climbs with reps; the tooltip read also claimed Seven and\
    \ the gun line as wins, but Seven is 49% over 170 and Living Ink/HVR no longer\
    \ appear in her item data at all. 10-20 Shh...: no Violet changes; her position\
    \ moves on systems (Haunt grouping, Tough Crates, hub fights) and on the dive/frontline\
    \ meta around her."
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
    beats: []
    loses_to:
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    Haze 49%.'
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


## Win/pick-rate snapshot (last 14 days before this patch, ranked matches, high-rank filter)

hero | WR% | PR% | matches
Graves | 57.3 | 42.6 | 1224437
Lady Geist | 56.5 | 42.8 | 1229388
Baba | 56.3 | 13.2 | 379666
Paige | 56.2 | 29.6 | 848499
Kelvin | 56.1 | 18.6 | 533574
Seven | 55.2 | 35.2 | 1011083
Rat King | 54.2 | 37.6 | 1080826
Haze | 53.9 | 43.8 | 1258256
Deadman Danny | 53.4 | 22.4 | 643914
Victor | 53.4 | 30.9 | 887226
Ivy | 52.0 | 23.1 | 664474
Abrams | 51.7 | 34.6 | 993519
Nurse Harrow | 51.5 | 23.9 | 684984
Lash | 51.3 | 33.6 | 965447
Dynamo | 51.1 | 26.4 | 758155
Warden | 50.5 | 16.0 | 458704
McGinnis | 50.4 | 15.4 | 443139
Apollo | 50.1 | 30.5 | 875794
Wraith | 49.9 | 34.7 | 996295
Drifter | 49.8 | 42.2 | 1210885
Vindicta | 49.1 | 29.0 | 831221
Holliday | 49.0 | 24.8 | 711731
Billy | 48.9 | 39.4 | 1131215
Infernus | 48.4 | 34.8 | 998449
Bebop | 48.3 | 41.0 | 1176060
Mo & Krill | 48.1 | 15.2 | 436844
Grey Talon | 47.9 | 19.4 | 557617
Solomon | 47.8 | 12.1 | 346657
Calico | 47.7 | 15.8 | 454555
Celeste | 47.3 | 30.3 | 870477
Yamato | 47.2 | 25.5 | 732829
Paradox | 47.1 | 35.1 | 1008988
Violet | 47.1 | 18.4 | 529200
Silver | 46.3 | 30.1 | 864798
Vyper | 46.1 | 14.4 | 413792
The Doorman | 46.0 | 18.9 | 543739
Viscous | 45.6 | 14.3 | 411122
Venator | 45.5 | 40.5 | 1162397
Rem | 45.5 | 30.4 | 873286
Shiv | 45.1 | 32.1 | 920798
Sinclair | 45.0 | 11.8 | 339140
Mina | 44.8 | 37.9 | 1089152
Pocket | 44.2 | 19.8 | 569633
Mirage | 42.6 | 11.5 | 330213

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
