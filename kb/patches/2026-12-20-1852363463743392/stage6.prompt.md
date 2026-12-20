# Task: update the knowledge base after this patch

Patch: Street Brawl Hotfix - 12-19-2026 (2026-12-20)

## Synthesis

{
 "patch_size": "hotfix",
 "size_why": "All 27 changes are Street Brawl-only; no main-game economy, objective, item or hero lever moved, so the ranked meta is untouched.",
 "headline": "No main-game decision changes: this hotfix only reshapes Street Brawl item upgrades and three hero kits.",
 "meta_thesis": {
  "previous": "Early kills and nearby objective bounties reward lane pressure; a lead can press Rift without trailing resists, and teams behind capture faster.",
  "new": "Unchanged in ranked: the 11-30 tempo thesis still holds because every 12-19 change is Street Brawl-only. In Street Brawl, enhanced item upgrades shift from cooldown spam toward duration, healing and defense, while Graves's summon cycle slows.",
  "relationship": "continuation",
  "why": "No systems, economy, objective or main-game item or hero numbers moved; the only drivers are mode-local Street Brawl item reworks and Graves, McGinnis and Bebop tweaks."
 },
 "winners": [
  {
   "hero": "Bebop",
   "why": "Street Brawl only: Sticky Bomb bonus damage rises to 1.3% on hit and 3.25% on kill, raising his burst in that mode.",
   "indirect": false
  },
  {
   "hero": "Abrams",
   "why": "Street Brawl only, indirect: Shadow Strike now applies spirit-resist shred on melee abilities and always empowers the next melee, giving heavy-melee builds a real debuff option.",
   "indirect": true
  },
  {
   "hero": "Calico",
   "why": "Street Brawl only, indirect: the melee-spirit assassin can trigger Shadow Strike's new melee-ability shred and unconditional next-melee empower.",
   "indirect": true
  },
  {
   "hero": "Apollo",
   "why": "Street Brawl only, indirect: Riposte melee procs can trigger Shadow Strike's new melee-ability shred.",
   "indirect": true
  }
 ],
 "losers": [
  {
   "hero": "Graves",
   "why": "Street Brawl only: Borrowed Decree ghoul health falls from 180 (+8 per boon) to 135 (+6 per boon) and cooldown rises 140s to 200s; enhanced Echo Shard only partly offsets it.",
   "indirect": false
  },
  {
   "hero": "McGinnis",
   "why": "Street Brawl only: Mini Turret lifetime drops 35s to 20s, cutting turret uptime by 43%.",
   "indirect": false
  },
  {
   "hero": "Vindicta",
   "why": "Street Brawl only, indirect: Seraphim Wings loses its airborne damage reduction, weakening flyer defensive builds.",
   "indirect": true
  }
 ],
 "non_obvious_calls": [
  {
   "claim": "The entire patch is mode-local; the main-game tier list and item priority do not move.",
   "why": "Every item and hero line sits under Street Brawl, and the systems sections are empty.",
   "confidence": 0.95
  },
  {
   "claim": "Shadow Strike is the biggest Street Brawl item change, not the cooldown trims.",
   "why": "Its spirit-resist shred was fixed to apply at all, now triggers on melee abilities and no longer requires invisibility for the next-melee bonus.",
   "confidence": 0.8
  },
  {
   "claim": "Cursed Relic, Rescue Beam and Disarming Hex are a coordinated shift away from enhanced cooldown spam.",
   "why": "Each trades enhanced cooldown reduction for duration, max-health healing or bullet-resist shred, changing single-use upgrade value.",
   "confidence": 0.8
  },
  {
   "claim": "Graves's Street Brawl nerf is partly offset by enhanced Echo Shard, but not reversed.",
   "why": "Echo Shard now cuts the additional imbued ability's cooldown by 50%, while Borrowed Decree loses ghoul health and gains 60s cooldown.",
   "confidence": 0.7
  }
 ],
 "uncertainties": [
  "Whether Seraphim Wings losing airborne damage reduction matters depends on how often Street Brawl flyers actually build it.",
  "Shadow Strike's new melee-ability trigger is strong on paper, but its Street Brawl purchase rate is unknown.",
  "Graves's enhanced Echo Shard offset may not compensate for the Borrowed Decree ghoul and cooldown cuts in practice.",
  "No main-game data should move, but any accidental cross-mode effect would need immediate verification."
 ],
 "what_to_watch": [
  "Street Brawl pick and win rates for Bebop, Graves and McGinnis after the mode-local changes.",
  "Shadow Strike purchase rate and whether melee-ability heroes adopt it over invisibility-only items.",
  "Enhanced upgrade choices for Cursed Relic, Rescue Beam and Disarming Hex in Street Brawl.",
  "Confirm ranked queues show no change in item priority or hero tiers from this hotfix."
 ],
 "biggest_changes": [
  {
   "kind": "hero",
   "subject": "Graves",
   "title": "Street Brawl Borrowed Decree ghouls and cooldown cut",
   "why": "Ghoul health falls from 180 (+8 per boon) to 135 (+6 per boon) and cooldown rises 140s to 200s.",
   "effect": "down"
  },
  {
   "kind": "hero",
   "subject": "McGinnis",
   "title": "Street Brawl Mini Turret lifetime cut",
   "why": "Mini Turret lifetime drops from 35s to 20s.",
   "effect": "down"
  },
  {
   "kind": "hero",
   "subject": "Bebop",
   "title": "Street Brawl Sticky Bomb damage raised",
   "why": "Bonus damage rises from 1% to 1.3% on hit and 2.5% to 3.25% on kill.",
   "effect": "up"
  },
  {
   "kind": "item",
   "subject": "Shadow Strike",
   "title": "Street Brawl spirit-resist shred now works on melee",
   "why": "The shred now applies, triggers on melee abilities and always empowers the next melee.",
   "effect": "up"
  },
  {
   "kind": "item",
   "subject": "Echo Shard",
   "title": "Street Brawl enhanced Echo Shard cooldown cut",
   "why": "Enhanced Echo Shard now cuts the additional imbued ability's cooldown by 50%.",
   "effect": "up"
  },
  {
   "kind": "item",
   "subject": "Disarming Hex",
   "title": "Street Brawl enhanced Disarming Hex anti-gun rework",
   "why": "Enhanced Disarming Hex trades -8s cooldown for -15% bullet resist and +2s duration.",
   "effect": "up"
  },
  {
   "kind": "item",
   "subject": "Seraphim Wings",
   "title": "Street Brawl Seraphim Wings loses airborne defense",
   "why": "No damage reduction while airborne.",
   "effect": "down"
  }
 ]
}

## Original systems notes (authoritative for rule changes and numbers)

{{notes}}

## Hero analysis (movers only)

[
 {
  "hero": "Infernus",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No main-game change; burn carry stays B-tier and his Dashfernus/burn-gun plan is untouched.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No main-game change; still the 56.5% jungle-farm S-tier and the safest pick in the batch.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No main-game change; the range-poke gun core is untouched, so her falling B-tier trend stands.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Lady Geist",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No main-game change; regen frontline and Soul Exchange shell untouched, still S-tier at 52.7%.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Abrams",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "No main-game change; heavy-melee crate tank stays A-tier rising with his Siphon shell intact.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Wraith",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; still a D-tier fire-rate carry at 46.6% with nothing fixed or worsened.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "McGinnis",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Mini Turret lifetime 35s to 20s cuts turret uptime in that mode; the main game is untouched."
  ],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Street Brawl-only Mini Turret lifetime cut 35s to 20s (43% less uptime); main-game turret zoning untouched, still B-tier.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Turret lifetime",
    "old": "35s",
    "new": "20s",
    "text": null,
    "effect": "bad",
    "ability": "Mini Turret"
   }
  ],
  "change_kind": "nerf",
  "change_size": "moderate"
 },
 {
  "hero": "Paradox",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; ability-burst pick initiator stays D-tier at 46.6% with the carbine line still demoted.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Dynamo",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No main-game change; Singularity initiator stays S-tier rising at 52.6% with the same Refresher plan.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No main-game change; dome healer stays B-tier at 49.2% with the held-beam peel pattern unchanged.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No main-game change; Fixation lane carry stays S-tier at 54.6% but the weak T4 pivot is still her cap.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; lasso assassin stays D-tier at 46.9% with the charge-spirit pick build untouched.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Bebop",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Sticky Bomb bonus damage on hit 1%->1.3% and on kill 2.5%->3.25% \u2014 no main-game effect."
  ],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Street Brawl-only Sticky Bomb buff; main-game Bebop unchanged \u2014 still a C-tier hook coin flip.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Bonus damage on hit",
    "old": "1%",
    "new": "1.3%",
    "text": null,
    "effect": "good",
    "ability": "Sticky Bomb"
   },
   {
    "label": "Bonus damage on kill",
    "old": "2.5%",
    "new": "3.25%",
    "text": null,
    "effect": "good",
    "ability": "Sticky Bomb"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
 },
 {
  "hero": "Calico",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No main-game change; still a rising B-tier melee-spirit assassin with the same build.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched in the main game; C-tier poke carry stays exactly where he was.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "No main-game change; C-tier sustain frontline holds its spot and its spirit bruiser build.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Shiv",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; D-tier bruiser keeps the same sustain build and the same low win rate.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "No main-game change; A-tier support keeps her gun core and best-in-class peel.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched; A-tier gun carry keeps the Last Stand T2 build and stamina core.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "No main-game change; C-tier assassin stays on the on-hit spirit proc build.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched; A-tier initiator keeps the stomp-spirit core and the highest pick rate.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; D-tier Cube enabler stays at the bottom with the same hybrid shell.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; D-tier spirit carry still waits out a tempo meta that closes before he spikes.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; D-tier split-pusher keeps his sidelane plan and spirit-amp core.",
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
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "No main-game change; still a 47.8% curve-dependent gun carry with no new tools.",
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
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "No main-game change; still D-tier at 46.1% with a shrinking late window.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Drifter",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched; still the 51.9% blind-pickable melee bruiser at 48.5% pick rate.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Venator",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; still 45.3% and still missing carry gun scaling for a third patch.",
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
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Untouched; still S-tier at 53.0% and the body shape objective fights reward.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Billy",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched; still a 48.9% lane-bully frontline, rising but below .500.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Graves",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.8,
  "direct_reasons": [
   "Street Brawl-only: Borrowed Decree ghoul health 180 (+8 per boon)->135 (+6 per boon) cuts summon durability.",
   "Street Brawl-only: Borrowed Decree cooldown 140s->200s slows her summon cycle."
  ],
  "indirect_reasons": [
   "Street Brawl-only: enhanced Echo Shard now also cuts the additional imbued ability's cooldown by 50%, partly offsetting the Borrowed Decree nerf in her summoner/cooldown build.",
   "Street Brawl-only: Bebop, her 45% loss, got Sticky Bomb bonus damage on hit and kill."
  ],
  "build_changes": [
   "In Street Brawl, lean on the enhanced Echo Shard upgrade (now -50% cooldown on the additional imbued ability) since Borrowed Decree ghouls are weaker and slower."
  ],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "Street Brawl-only Borrowed Decree ghoul and cooldown nerfs; main game still S-tier at 56.9%.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Ghoul health",
    "old": "180 (+8 per boon)",
    "new": "135 (+6 per boon)",
    "text": null,
    "effect": "bad",
    "ability": "Borrowed Decree"
   },
   {
    "label": "Cooldown",
    "old": "140s",
    "new": "200s",
    "text": null,
    "effect": "bad",
    "ability": "Borrowed Decree"
   }
  ],
  "change_kind": "nerf",
  "change_size": "major"
 },
 {
  "hero": "Apollo",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "Untouched; still a 49.7% rising lane-bully initiator with Riposte melee procs.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Rem",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.88,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Untouched; still 46.8% D-tier support, rising on the richer jungle.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Silver",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Nothing moved for her in ranked; still the C-tier gun tank the 11-30 objective meta favours.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "C",
  "tier_after": "C",
  "one_liner": "Untouched in ranked; still a C-tier late scaler waiting on a tempo meta that keeps closing early.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Baba",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "S",
  "tier_after": "S",
  "one_liner": "No ranked change; still the S-tier regen-wall bruiser at 53.6% and rising.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched in ranked; A-tier dive-pick holds at 51.2% with the 11-30 objective levers still gone.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 },
 {
  "hero": "Violet",
  "in_notes": false,
  "direction": "neutral",
  "magnitude": "none",
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "B",
  "tier_after": "B",
  "one_liner": "No ranked change; B-tier zone caster sits at 49.2% with her regen stack and Tankbuster untouched.",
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
  "confidence": 0.9,
  "direct_reasons": [],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "A",
  "tier_after": "A",
  "one_liner": "Untouched in ranked; A-tier mag-dump healer holds 51.2% with her Titanic core and anti-heal counters unchanged.",
  "verdict": "keep",
  "rows": [],
  "change_kind": "none",
  "change_size": "none"
 }
]

## Item analysis

{
 "items": [
  {
   "item": "Seraphim Wings",
   "direction": "nerf",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: Seraphim Wings loses its airborne damage reduction, so flyers and mobility builds lose a defensive rider; no main-game effect and no KB core holder.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Airborne defense",
     "old": null,
     "new": null,
     "text": "No damage reduction while airborne",
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Celestial Blessing",
   "direction": "nerf",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: base cooldown rises 30s to 40s and enhanced cooldown reduction is halved, cutting uptime and making the enhanced upgrade less attractive; no main-game change.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Cooldown",
     "old": "30s",
     "new": "40s",
     "text": null,
     "effect": "bad",
     "ability": null
    },
    {
     "label": "Enhanced cooldown reduction",
     "old": "-20s",
     "new": "-10s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Haunting Shot",
   "direction": "nerf",
   "magnitude": "minor",
   "summary": "Street Brawl-only: cooldown rises 2.5s to 3s, lowering repeat-fire uptime; no main-game effect.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Cooldown",
     "old": "2.5s",
     "new": "3s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Shadow Strike",
   "direction": "buff",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: the spirit-resist shred now actually applies, triggers on melee abilities, and no longer requires invisibility for the next-melee bonus, so melee/ability users get a real debuff option; no main-game change.",
   "affected_heroes": [],
   "build_shift": "In Street Brawl, Shadow Strike now competes as a melee-ability debuff rather than an invisibility-only pick.",
   "rows": [
    {
     "label": "Spirit resist reduction",
     "old": null,
     "new": null,
     "text": "Fixed not applying at all",
     "effect": "good",
     "ability": null
    },
    {
     "label": "Trigger",
     "old": null,
     "new": null,
     "text": "Now applies on melee abilities",
     "effect": "good",
     "ability": null
    },
    {
     "label": "Empower window",
     "old": null,
     "new": null,
     "text": "Always empowers next melee, not only invisibility",
     "effect": "good",
     "ability": null
    }
   ]
  },
  {
   "item": "Electric Slippers",
   "direction": "buff",
   "magnitude": "minor",
   "summary": "Street Brawl-only: uphill sliding removes a terrain gate for slide-based escape and chase routes; no main-game effect.",
   "affected_heroes": [],
   "build_shift": "",
   "rows": [
    {
     "label": "Slide",
     "old": null,
     "new": null,
     "text": "Can now slide uphill",
     "effect": "good",
     "ability": null
    }
   ]
  },
  {
   "item": "Cursed Relic",
   "direction": "rework",
   "magnitude": "minor",
   "summary": "Street Brawl-only: enhanced Cursed Relic trades 20s of cooldown reduction for +0.5s duration, shifting from spam to a longer single debuff; no main-game change.",
   "affected_heroes": [],
   "build_shift": "Enhanced upgrade priority shifts from cooldown spam toward duration.",
   "rows": [
    {
     "label": "Enhanced duration",
     "old": "+0.25s",
     "new": "+0.75s",
     "text": null,
     "effect": "good",
     "ability": null
    },
    {
     "label": "Enhanced cooldown",
     "old": "-40s",
     "new": "-20s",
     "text": null,
     "effect": "bad",
     "ability": null
    }
   ]
  },
  {
   "item": "Rescue Beam",
   "direction": "rework",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: enhanced Rescue Beam drops -45s cooldown and +15% healing for +30% max-health healing, better on tanky targets and worse for repeat saves; no main-game change.",
   "affected_heroes": [],
   "build_shift": "Enhanced upgrade shifts from cooldown/healing to max-health scaling.",
   "rows": [
    {
     "label": "Enhanced effect",
     "old": "-45s cooldown, +15% healing",
     "new": "+30% max health healing",
     "text": null,
     "effect": "neutral",
     "ability": null
    }
   ]
  },
  {
   "item": "Disarming Hex",
   "direction": "buff",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: enhanced Disarming Hex trades 8s cooldown reduction for double bullet-resist shred and +2s duration, better against gun carries but worse for repeat casts; no main-game change.",
   "affected_heroes": [],
   "build_shift": "Enhanced upgrade shifts from cooldown to anti-gun-carry shred and duration.",
   "rows": [
    {
     "label": "Enhanced cooldown",
     "old": "-8s",
     "new": "Removed",
     "text": null,
     "effect": "bad",
     "ability": null
    },
    {
     "label": "Enhanced bullet resist",
     "old": "-7%",
     "new": "-15%",
     "text": null,
     "effect": "good",
     "ability": null
    },
    {
     "label": "Enhanced duration",
     "old": null,
     "new": null,
     "text": "Adds +2s duration",
     "effect": "good",
     "ability": null
    }
   ]
  },
  {
   "item": "Echo Shard",
   "direction": "buff",
   "magnitude": "moderate",
   "summary": "Street Brawl-only: enhanced Echo Shard now also cuts the additional imbued ability's cooldown by 50%, strengthening cooldown-reset builds; main-game unchanged. Graves is the only KB core holder.",
   "affected_heroes": [
    {
     "hero": "Graves",
     "relationship": "core",
     "effect": "up",
     "why": "Echo Shard is core in her summoner/cooldown spirit build, and the enhanced -50% cooldown on the additional imbued ability improves summon/cooldown spam."
    }
   ],
   "build_shift": "No main-game build shift; within Street Brawl, enhanced Echo Shard competes harder for the Spirit T4 slot in cooldown builds.",
   "rows": [
    {
     "label": "Enhanced cooldown",
     "old": null,
     "new": null,
     "text": "Additional imbued ability cooldown -50%",
     "effect": "good",
     "ability": null
    }
   ]
  }
 ],
 "notable_item_stories": [
  "All nine item changes are Street Brawl-only; no main-game item priority or build path moves.",
  "Within Street Brawl, Cursed Relic, Rescue Beam and Disarming Hex all trade enhanced cooldown reduction for duration/healing/defense, a consistent shift from spam upgrades to single-use impact."
 ]
}

## Current meta.md

# Meta state
Last patch: Minor Update - 11-30-2026 (2026-11-30)

## Thesis
Early kills and nearby objective bounties reward lane pressure. A team with a lead can now press that advantage at Rift without facing bonus resists. Teams playing from behind still capture faster, so getting there before the opposition matters. At Mid-Boss, the roar gives earlier warning against a leading team even though the crystal delay is fixed.

## Economy and systems
- First kill 175 bonus souls per player. Comeback souls ~5% lower, non-hero cap 30%. At 20% above team average, 80% of comeback souls go to the two poorest teammates.
- Unstable Rift lost trailing resists. Capture speed and trooper bonuses peak at 20% deficit. Tick souls help the two poorest teammates.
- Medium Haunts 85 souls, 280s respawn, hard 320s. Bounties grow 1.5%/min. Haunted Souls secure up to 75% faster when trailing, plus November 29’s general 7% increase.
- Extra respawn time ramps from 10–25m over a 0–20% lead above enemy average net worth. Base 38s at 20m.
- Mid-Boss 12500 +250/min HP. Roar scales from 10% HP at 15% behind to 60% at 15% ahead. Crystal drops 6.5s after death regardless of lead. Guard the claim.
- Nearby players split 40% of objective bounty. Guardian bounty +10%, Walker +5%. Last-hit the Soul Bag. Rejuvenator bounty splits evenly. Trooper bonus damage against objectives except Patron ramps from 0% at 10m to 25% at 30m.
- Base HP fell 8% into boons, then rose by 25. Bullet growth +5% excludes Haze, Holliday, Venator, Vindicta, Warden and Wraith. Base gun +4% also excludes Vyper, Kelvin, Lady Geist, Abrams and Rat King.
- Amps include flat damage. Cheat Death 105s, Dispel Magic 52s, slows -20%, air drag 0.5. Troopers hit heroes 10% harder. Healing snacks restore 14% max HP, respawn 120s.

## Map
Four districts and off-lane corridors. Nine Haunt types chase (+30% ability damage, +5% bullet and +10% spirit resist). Heavy melee breaks Tough Crates (36+4/min). Crates respawn in 165s. Orb drop 42m, ground pickup range -7%. Barrel Mimics, Sinner's Sacrifice and Buff Containers grant permanent buffs. Steam Vents grant invisibility and +150% stamina regen. Arch Mother has Sunken Plaza (~5–8m, stamina strip) and the theater. Bell Tower (8m+, ~280 souls) has one rope, three vaults and a map-wide bell. Green lane has a roof/tree above the bridge.

## Archetype standing
- Lane bullies and burst casters gain from lower starting HP and shorter orb range.
- Initiators and frontlines can zone opponents off Rift and protect crystal claims.
- Split pushers gain from stronger waves. Fast clearers farm between pushes.
- Late scalers risk losing objectives before their builds come online.

## Watchlist
- Compare contested and uncontested Rift captures by net worth deficit.
- Track crystal steals by the lead at the Mid-Boss kill.
- Warden after Last Stand nerfs and Graves across comparable ranks.

## Recent history
- 11-30 removed trailing Rift resists and fixed crystal timing.
- 11-29 raised Haunt income and nearby bounty share, added trooper siege scaling and changed Mid-Boss warnings.
- 11-27 strengthened Baba’s poke and Apollo’s Riposte against melee.
- 11-26 rewarded first kills, cut comeback souls and shortened orb range.
- 11-04 trimmed Healbane stacking and adjusted hero kits.


## Current item entries (changed items only; may be empty for items not yet in the KB)

Celestial Blessing: (not in KB yet)
Cursed Relic:
  name: Cursed Relic
  role: debuff spirit item
  bought_by: []
  slot: Spirit
  tier: 3
  notes: "07-28: lost innate -14% damage output, now applies -25% for 3.25s \u2014\
    \ the CC/debuff-slop role creators call 'Curse'."

Disarming Hex: (not in KB yet)
Echo Shard:
  name: Echo Shard
  role: ability reset item
  bought_by:
  - Bebop
  - Billy
  - Calico
  - Celeste
  - Graves
  - Haze
  - Ivy
  - Mina
  - Mirage
  - Paradox
  - Pocket
  - Sinclair
  - The Doorman
  - Victor
  - Viscous
  - Yamato
  slot: Spirit
  tier: 4
  notes: '10-30: post-cast 0.5->0.2s. Only matters where the doubled ability is the
    finisher (Graves'' summon/cooldown cluster); it does not revive lines that already
    fell out of usage.'

Electric Slippers: (not in KB yet)
Haunting Shot: (not in KB yet)
Rescue Beam: (not in KB yet)
Seraphim Wings: (not in KB yet)
Shadow Strike: (not in KB yet)

## What to do

Produce the post-patch knowledge base state. This KB is read by the analyst on the *next* patch, so write it as durable state, not as a patch summary.

1. **meta.md**: rewrite the whole document in this structure (markdown, <= 550 words):
   - `# Meta state` line with `Last patch: Street Brawl Hotfix - 12-19-2026 (2026-12-20)`
   - `## Thesis` — 2-4 sentences on when and how games are won. Carry forward a strategic conclusion only while its supporting mechanics or measured results still hold. Keep tactical inferences separate from rule changes. Omit creator opinions and attributions. When a change is partially reverted, update only the affected mechanic.
   - `## Economy and systems` — bullets describing the current state of comeback, bounties, objectives, respawn, movement/slows, in present tense with current numbers where known.
   - `## Map` — current map state in present tense: lanes/districts, objectives with timings and values where known, farm sources (Haunt tiers, crates/boxes, Sinner's Sacrifice variants, Buff Containers), pickups (Healing Snacks, Steam Vents), side asymmetry, key routes. Keep it when nothing changed.
   - `## Archetype standing` — one bullet per archetype in play: up/down/stable and why.
   - `## Watchlist` — 3-6 bullets: heroes/items/systems that are uncertain and should be checked against data.
   - `## Recent history` — keep at most 5 bullets, newest first, one line per patch: "Street Brawl Hotfix - 12-19-2026: <headline>". Carry forward existing bullets from the current meta.md, drop the oldest beyond 5.
2. **item_updates**: for each changed item, the fields that changed. Allowed fields: role, bought_by, slot, tier, notes. `bought_by` must list hero names that build it as core or common situational pick, updated for this patch.
3. **change_log**: one line per KB edit you made, for the human to skim.

Tier is one of S/A/B/C/D. Trend is rising/stable/falling.

## Output schema

{
  "meta_md": "full markdown text",
  "item_updates": {"Item Name": {"role": "...", "bought_by": ["..."], "notes": "..."}},
  "change_log": ["Item Name: bought_by +Wraith (now core after rework)", "..."]
}
