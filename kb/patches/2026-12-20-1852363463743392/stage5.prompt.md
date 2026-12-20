# Task: verdicts for the reader's hero pool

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

## Hero analysis entries for the pool heroes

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
  "hero": "Mina",
  "in_notes": true,
  "direction": "neutral",
  "magnitude": "minor",
  "confidence": 0.85,
  "direct_reasons": [
   "Street Brawl-only: Rake heal per kill 25->50 doubles her skirmish sustain in that mode.",
   "Street Brawl-only: Nox Nostra starting bat count 75->100 gives more opening resource."
  ],
  "indirect_reasons": [],
  "build_changes": [],
  "tier_before": "D",
  "tier_after": "D",
  "one_liner": "Street Brawl-only Rake heal and bat-count buffs; main game still 44.6% D-tier.",
  "verdict": "keep",
  "rows": [
   {
    "label": "Heal per kill",
    "old": "25",
    "new": "50",
    "text": null,
    "effect": "good",
    "ability": "Rake"
   },
   {
    "label": "Starting bats",
    "old": "75",
    "new": "100",
    "text": null,
    "effect": "good",
    "ability": "Nox Nostra"
   }
  ],
  "change_kind": "buff",
  "change_size": "minor"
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
  tier: B
  trend: stable
  why: Burn carry whose DoT still pays his one-cycle clear, but the flat 6.5s Mid-Boss
    crystal and removed trailing-team Rift resists delete two buy-time levers his
    slow burn plan used; displacement-plus-burst still negates his low-HP kiting.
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
  notes: 'Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and
    no trailing-team Unstable Rift resists remove the stalling his burn build bought
    time with; no direct or item change.

    Minor Update - 11-29-2026 (indirect): Medium Haunt bounty 71->85 with 10-15s faster
    respawns and 1.5%/min growth refunds the 11-26 camp-clear tax; he is off the +4%
    base-gun exclusion list (+4% gun, +25 HP).

    Minor Update - 11-26-2026 (direct): Napalm initial radius 0.5->0.75m; the amp
    rework raises his flat burn/item damage ceiling and he is not on the excluded
    gun list (+5% bullet growth per boon), while Haunt spirit resist +10% and 8% lower
    base HP trim his one-cycle clear.'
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
    - Paige
    - Venator
    - Bebop
    - Warden
    - Silver
    loses_to:
    - Lash
    - Dynamo
    - Ivy
    - Shiv
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paige
    54%, Venator 54%, Bebop 54%, Warden 53%, Silver 52%. Worst: Lash 43%, Dynamo 43%,
    Ivy 45%, Shiv 45%, Seven 45%.'
  confidence: 0.6
  released_on: null
  provisional: false
Wraith:
  name: Wraith
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: D
  trend: falling
  why: Fire-rate gun carry still living with the 11-26 kiting gut and excluded from
    the +4% base gun; the flat 6.5s Mid-Boss crystal and removed trailing Rift resists
    shrink the buy-time her late curve needs, and Card Trick T3 only partially refunds
    generation.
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
  last_changed_patch: Minor Update - 11-29-2026
  notes: "Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and\
    \ no trailing-team Rift resists trim the stalling a fire-rate carry has least\
    \ slack to lose; no direct or item change.\nMinor Update - 11-29-2026 (direct):\
    \ Card Trick T3 now also adds +8% card generation rate \u2014 a partial refund\
    \ of the 11-26 -20% generation cut that costs T3. Indirectly she is excluded from\
    \ the +4% base gun while lane opponents gain it plus +25 HP.\nMinor Update - 11-27-2026\
    \ (indirect): Apollo, who beats her 58%, got Riposte cooldown 22->20s and a longer\
    \ T2 debuff."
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
    - Mina
    - Paradox
    - Drifter
    loses_to:
    - Seven
    - Shiv
    - Silver
    - Venator
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 56%,
    Paradox 51%, Drifter 50%. Worst: Seven 37%, Shiv 42%, Silver 44%, Venator 44%,
    Warden 44%.'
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
  why: "Pick/sniper initiator whose carbine burst was trimmed on top of item nerfs,\
    \ leaving the ability-burst line as the only path worth committing to. Baba \u2014\
    \ her worst lane at 38% \u2014 got a real poke and heavy-melee buff, so the D-tier\
    \ hole gets deeper."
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
  notes: "Minor Update - 11-29-2026 (indirect): off the +4% base-gun exclusion list\
    \ \u2014 a marginal gain for the carbine line she no longer builds \u2014 while\
    \ the 0-20% respawn ramp makes her pick-gold deaths costlier and +25 HP is a token\
    \ buffer.\nMinor Update - 11-27-2026 (indirect): Baba \u2014 Paradox's worst lane\
    \ at 38% \u2014 got Threadsap 12->18 damage, cooldown 28->26s and Granny Long\
    \ Legs spirit scaling 0.6->0.9.\nMinor Update - 11-26-2026 (direct): Kinetic Carbine\
    \ max damage 125->110% and T3 +55->+40% cut the burst her picks convert, on top\
    \ of Express Shot growth and Sharpshooter falloff +20->+18%; the amp rework raises\
    \ the ability-burst line's flat damage."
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
    - Grey Talon
    - Vindicta
    - Violet
    - Calico
    - Pocket
    loses_to:
    - Seven
    - Dynamo
    - Nurse Harrow
    - Warden
    - Rem
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    56%, Vindicta 55%, Violet 54%, Calico 53%, Pocket 53%. Worst: Seven 44%, Dynamo
    44%, Nurse Harrow 45%, Warden 46%, Rem 46%.'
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
  why: Tempo gun carry whose Fixation burst still wins lane, and the flat 6.5s Mid-Boss
    crystal makes an early lead convert faster; but she is two patches outside carry
    gun scaling, so her baseline lags and the late Ricochet/Capacitor pivot remains
    weak.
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
  notes: "Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal rewards\
    \ the ahead team's objective conversion, a small tempo tailwind for a lane-lead\
    \ carry; her two-patch gun-scaling exclusion and weak T4 pivot still cap her.\n\
    Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun damage a\
    \ second patch running, so lane opponents gained 4% base damage and she did not;\
    \ +25 base HP is a small buffer on a low-HP carry and the 40% nearby objective\
    \ share devalues the farm-while-the-team-pushes pattern.\nMinor Update - 11-26-2026\
    \ (indirect): excluded from the +5% per-boon bullet growth, orb drop 45->42m with\
    \ 7% less pickup range, Capacitor shock 43->37 and Cheat Death 90->105s \u2014\
    \ stay on the Fixation single-target core longer instead of pivoting to Ricochet/Capacitor."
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
    - Pocket
    - The Doorman
    - Yamato
    - Grey Talon
    - Shiv
    loses_to:
    - Vyper
    - Dynamo
    - Nurse Harrow
    - Silver
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    66%, The Doorman 57%, Yamato 57%, Grey Talon 56%, Shiv 56%. Worst: Vyper 43%,
    Dynamo 45%, Nurse Harrow 45%, Silver 46%, Seven 46%.'
  confidence: 0.68
  released_on: null
  provisional: false
Holliday:
  name: Holliday
  role: mobile assassin
  archetypes:
  - mobile assassin
  - initiator
  tier: D
  trend: stable
  why: "Mobile lasso assassin with a thin magazine (8 rounds) and no carry-scaling\
    \ pass \u2014 excluded from the +4% base gun while the heroes she lanes against\
    \ took it. Her picks still pay, but with the respawn ramp starting at 0% net worth\
    \ her early kill gold now buys her a longer death timer."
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
  notes: "Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun while\
    \ lane opponents gained it; the respawn ramp moving from 15-30% to 0-20% richer\
    \ makes a pick-while-ahead playstyle costlier on death, and +25 base HP is only\
    \ a small buffer.\nMinor Update - 11-26-2026 (direct): ammo 10->8, bullet damage\
    \ per boon 1.144->1.05 and Crackshot spirit scaling 1.116->0.9 thin her pick burst;\
    \ she is also excluded from the +5% per-boon bullet growth, so Extra Charge/Rapid\
    \ Recharge reload uptime outranks raw damage. Richer first blood (125->175) still\
    \ rewards her pick playstyle.\nMinor Update - 11-04-2026 (indirect): Mo & Krill\
    \ \u2014 a matchup she currently wins (~52%) \u2014 got Sand Blast T2 to -28%\
    \ slow/-28% dash distance (from -24%/-26%), Burrow radius +0.5m and Combo HP per\
    \ kill 40->50, so the point-blank lockdown she plays into often got stronger.\
    \ She buys no Healbane, so the item change does nothing for her."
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
    - Pocket
    - Grey Talon
    - Calico
    - Warden
    - Drifter
    loses_to:
    - Lash
    - Apollo
    - Seven
    - Bebop
    - Shiv
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    54%, Grey Talon 54%, Calico 54%, Warden 54%, Drifter 53%. Worst: Lash 43%, Apollo
    43%, Seven 46%, Bebop 46%, Shiv 47%.'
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
  why: The knife exchange still wins (Serrated Knives rage 3.5%->4% current HP, +T3
    spirit scaling) and weaker stacked anti-heal buys back some buffer, but Radiant
    Regeneration is still in-combat-only and Healbane's kill-heal was cut. Apollo's
    Riposte now procs on melee hits, a new anti-melee tax in a lane he wins 52%.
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
  notes: "Minor Update - 11-27-2026 (indirect): Apollo's Riposte now procs on melee\
    \ hits (20s cd, longer T2 debuff), a direct anti-melee tool in a lane Shiv currently\
    \ wins 52%.\nMinor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72%\
    \ with 20% faster decay means the Radiant Regeneration + Spirit Lifesteal shell\
    \ is less punishable by a team's second/third anti-heal source; his own single\
    \ Healbane is unchanged.\nHalloween 2026: Serrated Knives rage 3.5%->4% + T3 spirit\
    \ scaling up, Killing Blow recast 16->12s, alt-fire per boon -5%; Radiant Regeneration\
    \ went in-combat-only at 65->40 and Healbane kill-heal 275->170, so his pre-fight\
    \ buffer is gone \u2014 Torment Pulse +4% melee resist is the offset."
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
    - Wraith
    - Viscous
    - Infernus
    - Mina
    - Mo & Krill
    loses_to:
    - Dynamo
    - Victor
    - McGinnis
    - Haze
    - Vyper
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    58%, Viscous 57%, Infernus 55%, Mina 54%, Mo & Krill 54%. Worst: Dynamo 43%, Victor
    44%, McGinnis 44%, Haze 44%, Vyper 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Warden:
  name: Warden
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: A
  trend: falling
  why: Gun carry whose Last Stand still needs T2 lifesteal to frontline and who pays
    a 5.25s stamina cooldown; the flat 6.5s Mid-Boss crystal and removed trailing
    Rift resists delete the stalling his late curve played around, compounding two
    patches of nerfs.
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extended Magazine
  - Swift Striker
  - Extra Stamina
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
  last_changed_patch: Minor Update - 11-29-2026
  notes: "Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and\
    \ no trailing-team Rift resists remove the stalling his late curve lived on, compounding\
    \ 11-29 Last Stand and stamina nerfs; value repositioning (Fleetfoot/Warp Stone)\
    \ over stalling.\nMinor Update - 11-29-2026 (direct): Last Stand hero lifesteal\
    \ 90->70% with T2 adding +20% back, range 12->11m, DPS 70->65 and T2 DPS +50->+40;\
    \ stamina cooldown 4.5->5.25s. Excluded from the +4% base gun a second straight\
    \ patch. Take Last Stand T2 before any other talent, and treat the ult as an 11m\
    \ threat radius \u2014 he must commit further in before popping it, so Warp Stone/Fleetfoot\
    \ repositioning carries the engage.\nMinor Update - 11-26-2026 (direct): Health\
    \ per boon +8% offsets the global base-HP shift, Willpower T1 adds +50 barrier,\
    \ Last Stand hero lifesteal 75%->90% and non-hero 10%->15%; excluded from the\
    \ +5% per-boon bullet growth, a relative loss on a gun carry."
  builds:
  - name: Gun carry
    damage: gun
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Extended Magazine
    - Swift Striker
    - Extra Stamina
    - Titanic Magazine
    - Quicksilver Reload
    - Fleetfoot
    popularity: primary
    notes: Stack weapon tiers to farm fast and stat-check into the mid-game spike.
      Extra Stamina moves into the core because base stamina cooldown went 4.5->5.25s
      and his kiting window is one dash shorter; HVR stays a cheap stat-stick at 45%
      velocity, not poke.
  - name: Cage bruiser
    damage: hybrid
    core_items:
    - Shadow Weave
    - Spirit Lifesteal
    - Enduring Speed
    - Sprint Boots
    popularity: secondary
    notes: "Shadow Weave is a setup item: +50% ambush weapon damage only reaches full\
      \ power after 6s of stealth and the fire rate is gone, so pre-commit the stealth\
      \ before walking to the cage. Take Last Stand T2 first in this shell \u2014\
      \ the +20% hero lifesteal is the 90% he no longer has by default \u2014 and\
      \ pair with Battle Vest/Bullet Lifesteal, which never turn off."
  matchups:
    beats:
    - Grey Talon
    - Yamato
    - Wraith
    - Paradox
    - Calico
    loses_to:
    - Apollo
    - Victor
    - Ivy
    - Dynamo
    - Violet
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    64%, Yamato 57%, Wraith 56%, Paradox 54%, Calico 54%. Worst: Apollo 44%, Victor
    45%, Ivy 46%, Dynamo 46%, Violet 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Yamato:
  name: Yamato
  role: mobile burst assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: C
  trend: falling
  why: Camp-clear on-hit assassin paid by the richer Haunt cycle, but the flat 6.5s
    Mid-Boss crystal and removed trailing Rift resists shrink the objective steal-and-pick
    window her dive route used; Flying Slash 23m still caps engage reach.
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
  notes: 'Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and
    no trailing-team Rift resists shrink the objective steal-and-pick window; the
    11-29 Haunt income is unchanged.

    Minor Update - 11-29-2026 (indirect): Medium Haunt bounty 71->85 with 1.5%/min
    growth and 10-15s faster respawns pay her camp-clear identity and +4% base gun
    (not excluded) feeds her on-hit weave; the respawn ramp now starting at 0% net
    worth taxes the early kill gold she banks, and Flying Slash is still 23m.

    Minor Update - 11-26-2026 (direct): Shadow Transformation no longer wastes stamina
    or an air dash and no longer breaks her other abilities as it ends; Mystic Reverb
    now counts Spellbreaker''s reduction, cutting the post-20m Tankbuster/Reverb capstone
    against Spellbreaker buyers.'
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
    - Pocket
    - Silver
    - Infernus
    - Paige
    - Holliday
    loses_to:
    - Dynamo
    - Warden
    - Haze
    - Seven
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    58%, Silver 56%, Infernus 54%, Paige 53%, Holliday 52%. Worst: Dynamo 37%, Warden
    43%, Haze 43%, Seven 45%, Abrams 45%.'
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
  trend: stable
  why: "Split-push hybrid whose sidelane pressure converts through post-10m trooper\
    \ siege and the 40% nearby objective share, but shorter games hurt him \u2014\
    \ deleting the lead-scaled crystal delay and the trailing team's Rift resists\
    \ gives farm-then-scale comps less time to mature. He still folds to silence-lock\
    \ tanks and mobile assassins, and Dispel Magic at 52s leaves one cleanse per fight."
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
  notes: "11-30: no direct change; the flat 6.5s Rejuvenator and the lost trailing-team\
    \ Rift resists shorten the games his sidelane plan matures in, and nothing in\
    \ the patch feeds his spirit-amp core \u2014 the split-push income structure from\
    \ 11-29 is intact but the clock is against him.\n\nMinor Update - 11-29-2026 (indirect):\
    \ the split-push identity finally converts \u2014 troopers ramp from +0% at 10m\
    \ to +25% objective damage at 30m, and the nearby objective share rose 25->40%,\
    \ so the solo finisher keeps far more of a Guardian or Walker kill. Push waves\
    \ one crash earlier and rotate instead of holding the lane; +4% base gun (not\
    \ excluded) helps the attack-speed variant.\n\nMinor Update - 11-26-2026: Dust\
    \ Devil cooldown now starts immediately and resumes after Kinetic Carbine, Traveler\
    \ alt-cast targets his healing area (uptime QoL); Dispel Magic 45->52s costs his\
    \ near-universal core a cleanse, and base HP -8% hurts a thin body."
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
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: . Worst:
    .'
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
  why: "Mobile burst assassin whose Love Bites nuke is still smaller than 11-26 (1.85->1.5\
    \ scaling, base regen 2->1.5) and who runs a single dispel per fight at 52s; 11-29\
    \ repays her only at the margins \u2014 she collects the +4% base gun and +25\
    \ HP while Warden and Lady Geist, two of her five worst lanes, do not."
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
  notes: '11-29: no direct change; she collects the +4% base gun and +25 HP while
    Warden (43%, a listed loss) lost Last Stand lifesteal 90->70%, 1m range, 5 DPS
    and stamina cooldown 4.5->5.25s, and Lady Geist (42%) is on the exclusion list.
    Richer Haunts pay her grouped-camp AoE clear; the respawn tax starting at 0% net
    worth lead lightly taxes her early pick gold.


    11-26: Love Bites scaling 1.85->1.5 with T2 now +0.35, base regen 2->1.5, Sanguine
    Retreat T3 4m->3m plus a new 2nd->3rd cast delay; Dispel Magic 45->52s cuts her
    dispel backbone to one per fight. Sanguine Retreat recast now grants charges on
    Spellslinger/Radiant Regeneration.


    11-04: no direct change; Mo & Krill''s Scorn/Burrow buffs and Ivy''s rebound from
    the anti-heal stack cut harden her two worst matchups.'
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
    - Holliday
    - Warden
    loses_to:
    - Vyper
    - Lash
    - Celeste
    - Lady Geist
    - Apollo
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    60%, Grey Talon 58%, Venator 57%, Holliday 53%, Warden 51%. Worst: Vyper 39%,
    Lash 41%, Celeste 42%, Lady Geist 43%, Apollo 44%.'
  confidence: 0.7
  released_on: null
  provisional: false
Drifter:
  name: Drifter
  role: melee bruiser
  archetypes:
  - mobile assassin
  - tank/frontline
  tier: A
  trend: rising
  why: Blind-pickable spirit-melee bruiser whose sustain and heavy-melee crate access
    just got richer (Medium Haunt 71->85, crates 180->165s) and whose two worst lanes,
    Warden and Kelvin, were both nerfed 11-29; Apollo's Riposte still procs on melee
    hits and he has no hard CC or closing mobility.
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
  notes: "11-29: no direct change; the richer Haunt cycle plus 165s crates make Tough\
    \ Crate sweeping a scheduled income line off his Melee Lifesteal route, and Warden\
    \ (41%) and Kelvin (43%) were both nerfed in lanes he loses. Apollo's Riposte\
    \ knockback covers less horizontal ground for the same airtime.\n\nMinor Update\
    \ - 11-27-2026 (indirect): Apollo's Riposte now procs on melee hits (20s cd, longer\
    \ T2 debuff), so melee trades into Apollo \u2014 a lane he wins 59% \u2014 are\
    \ riskier; bait the parry before committing Spirit Strike.\n\n11-26: no direct\
    \ change; Kelvin (Arctic Beam 0.38->0.32, T2 0.6->0.5, +1s cd) and Ivy (-6% HP\
    \ per boon) both trimmed, harder Haunts favour his lifesteal sustain, and heavy\
    \ melee now resolves when immobilised (crate access protected)."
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
    - Pocket
    - Paige
    - Graves
    - Vindicta
    - Violet
    loses_to:
    - Viscous
    - Victor
    - Nurse Harrow
    - Lash
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    56%, Paige 55%, Graves 54%, Vindicta 54%, Violet 53%. Worst: Viscous 44%, Victor
    44%, Nurse Harrow 45%, Lash 45%, Seven 46%.'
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
  trend: stable
  why: Gun-bruiser whose undestroyable Snap Trap and boon-Bullet-Resist shell hold
    their 11-26 gains, and whose stat-check body is the shape the new objective fights
    reward. He has still missed carry gun scaling two patches running, so his lane
    damage falls behind the carries he trades with and long-range poke still out-ranges
    him.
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
  notes: "11-30: no direct change; objective fights now resolve on bodies (flat 6.5s\
    \ Rejuvenator with no lead delay, no trailing-team Rift resists), a small lift\
    \ for his frontline stat-check, but this is a third patch with no carry gun scaling\
    \ and an empty item list, so the lane deficit is unchanged.\n\n11-29: no direct\
    \ change; second straight patch excluded from carry gun scaling with no item compensation\
    \ \u2014 lean the lane on Weakening Headshot and Battle Vest rather than bullet\
    \ baseline. Nearby objective bounty 25->40% slightly helps his grenade/zone push;\
    \ the respawn tax now starting at 0% net worth lead taxes a well-farming front-liner.\n\
    \n11-26: Snap Trap not destructible before arming and immune to weapon-damage\
    \ abilities (the Graves counter is gone), T3 amplifies pure damage, Melee Resist\
    \ now includes boon Bullet Resist, Gutshot 23->20s, grenade/trap no longer snag\
    \ on curbs; Rejuv bounty now splits team-wide (personal income cut)."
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
    - Wraith
    - Drifter
    - Yamato
    - Ivy
    - Grey Talon
    loses_to:
    - Graves
    - Dynamo
    - Lash
    - Mina
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    56%, Drifter 52%, Yamato 51%, Ivy 51%, Grey Talon 51%. Worst: Graves 39%, Dynamo
    41%, Lash 43%, Mina 43%, Abrams 43%.'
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
  why: "Lane-bully frontline whose Blasted amp lands on every bullet and against barriers,\
    \ and whose early lead converts without the old leader brake \u2014 the Rejuvenator\
    \ drops in a flat 6.5s and the trailing team gets no Rift resists to brawl back\
    \ with. The 11-29 base gun exclusion still narrows his point-blank trade, but\
    \ Warden and Kelvin, his two worst lanes, have both been nerfed."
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
  notes: "11-30: no direct change; the flat 6.5s Rejuvenator drop (no net-worth-lead\
    \ delay) converts the early lead his lane-bully brawl builds, and with no trailing-team\
    \ Rift resists the behind side cannot brawl back at the objective \u2014 his snowball\
    \ is harder to flip.\n\n11-29: no direct change; on the base gun exclusion list,\
    \ so the +4% goes to his lane opponents (Paige 47%, Lady Geist 47%) and the free\
    \ right-click trade narrows. Warden (41%) and Kelvin (40%), his two worst lanes,\
    \ both lost range/slow/DPS, and 165s crates feed his heavy-melee route; the respawn\
    \ tax now starts at 0% net worth lead.\n\nMinor Update - 11-27-2026 (indirect):\
    \ Apollo's Riposte now procs on melee hits (20s cd, longer T2 debuff), a small\
    \ tax on Billy's Spirit Snatch/Close Quarters brawl into that lane."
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
    - Mina
    - Venator
    - Drifter
    - Paradox
    - Shiv
    loses_to:
    - Seven
    - Vyper
    - Bebop
    - Vindicta
    - Silver
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 54%,
    Venator 53%, Drifter 53%, Paradox 52%, Shiv 51%. Worst: Seven 42%, Vyper 44%,
    Bebop 44%, Vindicta 45%, Silver 47%.'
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
