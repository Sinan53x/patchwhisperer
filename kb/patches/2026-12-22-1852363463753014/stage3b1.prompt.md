# Task: per-hero analysis (hero batch)

Patch: The Broker Arrives for the Holidays... (2026-12-22)

## Systems analysis

{
 "systems_changed": [
  {
   "system": "Item acquisition and loadout slots",
   "change_summary": "The Broker opens at 7/14/21/28 minutes in Standard/Ranked, offering one of three free items per tier into four Broker-only slots; players also get one extra active slot. Every gift carries a random single-stat penalty, so the power is real but not a clean core build.",
   "driving_changes": [
    "During Standard and Ranked games, The Broker's booth will open at 7 minutes, offering players a selection of one of three Tier 1 items. As the game progresses he will refresh his stock again, offering Tier 2 items at 14 minutes, Tier 3 at 21 minutes, and finally Tier 4 at 28 minutes.",
    "These gifts from The Broker will slot into four separate Broker-specific item slots. During this period players will temporarily have one more active item slot available.",
    "Every item also comes with one random penalty to a single stat, and higher tiers cost more."
   ],
   "magnitude": "major",
   "effect_on_play": "Build planning shifts toward timed power spikes and active-item density; players cannot rely on a specific gift, so the event raises variance more than it creates stable builds."
  },
  {
   "system": "Soul economy and redistribution",
   "change_summary": "Event items add new soul-transfer and comeback channels: Charity Kettle doubles a share of trooper/Haunt souls and pays a poorer teammate, Six Geese A-Laying banks 100 souls/min per teammate, Scrooge's Ledger taxes enemy souls, Secret Santa forces the richest enemy to buy a T3 item, and Naughty List pays 600 souls on a listed kill. These are item-gated and random, not a global income change.",
   "driving_changes": [
    "Charity Kettle (vitality, passive): 15% of your trooper and Haunt souls go into a kettle that doubles them. At 500 souls it pays a poorer teammate and you gain 50 permanent max health. [Not in Street Brawl]",
    "Six Geese A-Laying (spirit, active): Carry an egg per teammate that fills with 100 souls a minute. Hatch them to pay everyone, plus a permanent buff per 80 souls. Until then you deal 12% less damage and honk loudly. [Not in Street Brawl]",
    "Scrooge's Ledger (weapon, passive): Bullets slowly build debt. When full, the enemy loses 10% bullet resist and you take 15% of the souls they earn for 240s. [Not in Street Brawl]",
    "Secret Santa (weapon, passive): The richest enemy must buy a Tier 3 item you choose before anything else, and you get it. Until then you deal +30% weapon damage to them. They get a random Tier 3 item back. [Not in Street Brawl. Losing team only]"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Soul leads can be taxed or redistributed, and losing teams get a targeted catch-up lever; because these are random offers with penalties, they add comeback volatility rather than a reliable economy strategy."
  },
  {
   "system": "Objectives and structures",
   "change_summary": "Snow Day freezes every structure except Patrons for 7s (one per team), and Home for Christmas adds a base teleport channel; structure timing and base access gain new event-only levers. The freeze changes resistances as well as disabling structures, so it can swing objective races.",
   "driving_changes": [
    "Snow Day (spirit, active): Freezes every structure on the map except Patrons for 7s. They can't act, but their resistances change too. [One per team]",
    "Home for Christmas (vitality, active): Stand still to teleport to base. Damage from enemy heroes restarts the channel. Also +30% zipline speed. [Not in Street Brawl]"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Teams can time a structure freeze to force or deny an objective push, and base teleports shorten defense rotations; one-per-team caps the abuse."
  },
  {
   "system": "Movement, slows and crowd control",
   "change_summary": "Event items add broad anti-CC and repositioning tools: Snow Boots gives 60% slow resist and 70% resistance to knockbacks/knock-ups/pulls, Dash Away All removes stamina cost for jumps/dashes, Gift Exchange swaps allies, and Christmas Snare/North Wind/Rolling Snowball add new control. Slows and forced movement become less deterministic.",
   "driving_changes": [
    "Snow Boots (vitality, passive): 60% slow resist, 15% status resist and 70% resistance to knockbacks, knock-ups and pulls.",
    "Dash Away All (vitality, active): For 5s you and allies within 15m dash 25% faster, and jumps and dashes cost no stamina.",
    "Christmas Snare (spirit, active): Tangles the first enemy hero hit, and a second one nearby, for 3.5s: 150 spirit damage, a 7m leash and no movement abilities.",
    "North Wind (spirit, active): Blow a 30m wind cone for 12s. Moving against it is 60% slower, moving with it 40% faster, for both teams. 50% of enemy bullets in it are blown away. [One per team]"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Fights gain more repositioning and CC counterplay; heroes that rely on slows or knockups face more resistance, while mobile and initiator kits get new engage/disengage tools."
  },
  {
   "system": "Melee and parry",
   "change_summary": "Return To Sender reflects bullets while heavy melee/parry and extends parry hold to 1.75s; Boxing Day and Snow Shovel add heavy-melee rewards; Warm Mittens turns ally melee into a barrier/fire-rate buff. Parry and heavy melee gain new reward and reflection lines.",
   "driving_changes": [
    "Return To Sender (vitality, passive): Bullets are reflected for 80% damage while you heavy melee or parry. You can hold your parry for up to 1.75s.",
    "Boxing Day (weapon, passive): Heavy melee knocks a present out of an enemy hero worth 100 of their souls and +5% permanent melee damage. If they parry, you drop it instead.",
    "Snow Shovel (weapon, passive): Heavy melee also throws snow up to 14m for 70% of its damage and a 30% slow. A parried snow hit doesn't stun you.",
    "Warm Mittens (vitality, passive): Melee an ally to give them a 400 barrier and +20% fire rate for 12s and to free them from slows. Heavy melee gives 50% more."
   ],
   "magnitude": "moderate",
   "effect_on_play": "Parry and heavy melee become more valuable as both defensive and utility tools; players must re-check melee timings and parry windows when these offers appear."
  },
  {
   "system": "Reload and alt-fire",
   "change_summary": "Stocking Stuffer banks bonus rounds on kills for the next reload, and Two Turtle Doves replaces zoom/alt-fire with slower seeking shots. Gun users gain event-only ways to alter reload and alt-fire patterns.",
   "driving_changes": [
    "Stocking Stuffer (weapon, passive): Kills add bonus rounds to your next reload, and they deal +50% weapon damage. Reloading early loses them.",
    "Two Turtle Doves (weapon, passive): Replaces your zoom and alt-fire with slower, stronger shots that release two seeking doves. Each deals 40% weapon damage and slows by 25%."
   ],
   "magnitude": "minor",
   "effect_on_play": "Kill streaks can bank bonus rounds and alt-fire/zoom can be replaced; gun users must adapt reload and aim patterns when offered."
  },
  {
   "system": "Map, jungle and breakables",
   "change_summary": "Christmas Morning raises crate/statue drop likelihood and rewards drops with healing/move speed; No Peeking hides a present for permanent buffs; Ghost of Christmas Yet To Come marks map quarters for a delayed kill. Breakable farming and map-area control gain event-only value.",
   "driving_changes": [
    "Christmas Morning (vitality, passive): Crates and statues are more likely to drop something. Each drop heals you for 40 and gives +3 m/s move speed. Also +4 m/s sprint. [Not in Street Brawl]",
    "No Peeking (vitality, passive): Hide a present at a marked spot. If no enemy breaks it within 120s, you get 2 of every permanent buff. [Not in Street Brawl]",
    "Ghost of Christmas Yet To Come (weapon, active): Marks 3 of the map's 4 quarters for one enemy hero. If they stand in a marked quarter after 120s, they die. In marked quarters they can't heal and have -20% bullet resist. [Not in Street Brawl]"
   ],
   "magnitude": "moderate",
   "effect_on_play": "Crate/statue routes and hidden-objective spots become worth contesting, and quarter-marking creates area denial; the value is tied to random offers, not a permanent map change."
  },
  {
   "system": "Vision and information",
   "change_summary": "Sleigh Bell reveals a marked hero through walls, Naughty List gives through-wall vision on listed killers, and Jack-in-the-Box reveals its target. Ambush and stealth become less safe when these offers are present.",
   "driving_changes": [
    "Sleigh Bell (weapon, passive): 3 headshots within 8s mark an enemy hero: revealed through walls for 8s and taking 5 spirit damage per meter moved.",
    "Naughty List (weapon, passive): Enemies who kill you or a nearby ally are listed for 180s. You deal +80% weapon damage to them, see them through walls nearby, and get 600 souls when they die. [Not in Street Brawl]",
    "Jack-in-the-Box (spirit, active): Throw a trap that lasts 80s. It deals 120 spirit damage, knocks up for 1s, then reveals the target with -15% spirit resist for 10s."
   ],
   "magnitude": "minor",
   "effect_on_play": "Tracking and reveal tools make flanking and stealth less reliable; the effect is conditional on drawing the item and landing its trigger."
  },
  {
   "system": "Death and respawn",
   "change_summary": "Snow Angel speeds respawn by 15% and heals nearby allies on death; Christmas Miracle delays death for 2s and resets an ability; Mistletoe can save both linked heroes at 20% health. Death timers and death value become event-modifiable.",
   "driving_changes": [
    "Snow Angel (vitality, passive): When you die, allies within 30m of the spot get 100 health regen for 16s. You also respawn 15% faster.",
    "Christmas Miracle (vitality, passive): When you would die, you can't die for 2s, heal 15% of max health and reset one random ability. 90s cooldown.",
    "Mistletoe (vitality, active): Link with an ally for 13s: each of you heals when the other does. If one would die while close, you both survive at 20% health instead."
   ],
   "magnitude": "minor",
   "effect_on_play": "Death can be delayed or made less costly, so all-in dives and trades carry more variance; cooldowns and random offers keep it from being a stable respawn strategy."
  }
 ],
 "tempo_shift": {
  "direction": "neutral",
  "confidence": 0.55,
  "why": "No base soul income, objective bounty, respawn timer or map layout changed; the Broker adds fixed-clock free items and an extra active slot, plus item-gated soul transfers and structure freezes. Those add volatility and some comeback/anti-snowball tools, but not a durable tempo or scaling lever."
 },
 "archetype_effects": [
  {
   "archetype": "gun carry",
   "direction": "up",
   "magnitude": "minor",
   "why": "Free weapon items at 7/14/21/28 and the extra active slot add power, but random single-stat penalties prevent a guaranteed core slot."
  },
  {
   "archetype": "spirit carry",
   "direction": "up",
   "magnitude": "minor",
   "why": "Spirit gifts and active-slot expansion (Advent Calendar, Santa's Workshop, Ghost of Christmas Present) add scaling options, but offers are random and penalized."
  },
  {
   "archetype": "burst caster",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Extra active slot plus Jack-in-the-Box, Icicle Drop, Christmas Snare and Krampusnacht add burst/CC tools from 7-21 minutes."
  },
  {
   "archetype": "tank/frontline",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Vitality gifts (Snow Boots, Spiked Eggnog, Christmas Miracle, Ugly Sweater, Santa's Suit) add survivability and anti-CC in the mid/late game."
  },
  {
   "archetype": "lane bully",
   "direction": "up",
   "magnitude": "minor",
   "why": "Tier 1 gifts open at 7 minutes (Christmas Cracker, Lump of Coal, Icicle Rounds) can extend lane pressure, but only one random offer is available."
  },
  {
   "archetype": "late scaler",
   "direction": "neutral",
   "magnitude": "minor",
   "why": "Tier 4 gifts at 28 minutes and Letter to Santa/Stroke of Midnight help, but random offers and penalties make them unreliable and many games end before 28."
  },
  {
   "archetype": "mobile assassin",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Gingerbread Man, Dash Away All, Gift Exchange, Candy Cane Hook and Ghost of Christmas Past add chase/escape tools; the extra active slot supports them."
  },
  {
   "archetype": "support/healer",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Charity Kettle, Jolly Old Elf, Warm Mittens, Mistletoe, Gift of the Magi and Yule Log add healing/ally buffs and soul redistribution."
  },
  {
   "archetype": "split pusher",
   "direction": "up",
   "magnitude": "minor",
   "why": "Snow Day can freeze structures for a push window and Home for Christmas/Santa's Sleigh improve rotations, but both are random offers."
  },
  {
   "archetype": "initiator",
   "direction": "up",
   "magnitude": "moderate",
   "why": "Christmas Snare, Krampusnacht, Rolling Snowball, Ugly Sweater and Shake The Globe add engage/CC tools; the extra active slot raises access."
  },
  {
   "archetype": "poke/siege",
   "direction": "up",
   "magnitude": "minor",
   "why": "Wish You Were Here rewards >18m spirit damage and Sleigh Bell/Icicle Drop/Star of Wonder add ranged pressure, but only when offered."
  }
 ],
 "intent_read": "Valve is using a temporary holiday event to inject free, random, penalized items and an extra active slot, creating short-term build variety and active-item experimentation without touching base economy or hero numbers. The catch (random stat penalties, one-of-three offers, one-per-team caps) is the balancing valve."
}

## Item analysis

{"items": [], "notable_item_stories": []}

## Direct hero changes in this patch (grouped by hero; heroes not listed had no direct changes)



## Knowledge base: the heroes in this batch plus their matchup partners (pre-patch)

Infernus:
  name: Infernus
  role: gun/spirit carry
  archetypes:
  - gun carry
  - spirit carry
  - mobile assassin
  - late scaler
  tier: C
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
    - Bebop
    - Pocket
    - Venator
    - Warden
    - Mina
    loses_to:
    - Ivy
    - Dynamo
    - Drifter
    - Lash
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Bebop
    56%, Pocket 56%, Venator 54%, Warden 52%, Mina 52%. Worst: Ivy 40%, Dynamo 41%,
    Drifter 45%, Lash 45%, Haze 45%.'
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
  why: 'Jungle-payout carry whose farm engine is the best income plan on the map again:
    Medium Haunt 71->85 with a 10s faster respawn and 1.5%/min growth reward the fastest
    one-cycle clearer. The broadened 0-20% respawn tax makes his deaths as the richest
    player costlier, and objective nearby bounty 25->40% devalues the farm-while-the-team-takes-the-Walker
    split.'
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
  notes: 'Minor Update - 11-29-2026 (indirect): Medium Haunt 71->85, respawns 290->280s
    and 1.5%/min growth refund the 11-26 Haunt clear tax; objective nearby bounty
    25->40% slightly devalues his farm-while-team-pushes pattern and the 0-20% respawn
    ramp taxes his deaths.

    Minor Update - 11-26-2026 (indirect): Haunt abilities +30% damage with +5% bullet/+10%
    spirit resist and -5% bounty tax his one-cycle clear; Spirit Lifesteal becomes
    load-bearing earlier and Monster Rounds/Cultist Sacrifice pay less per camp.

    Halloween 2026 + Gameplay Update (10-30, direct): Static Charge T3 stun 0.9->1.1s;
    Spirit Lifesteal +2/+2% and Healbane multi-source anti-heal stacking are core,
    and Haunt bounty/growth +10% is pure profit for the fastest clearer.'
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
    - Wraith
    - Pocket
    - Grey Talon
    - Holliday
    - Nurse Harrow
    loses_to:
    - Dynamo
    - Lady Geist
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    65%, Pocket 59%, Grey Talon 58%, Holliday 57%, Nurse Harrow 57%. Worst: Dynamo
    47%, Lady Geist 49%, Warden 49%.'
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
  why: "Max-range poke carry squeezed twice by carry-scaling exclusions \u2014 no\
    \ share of this patch's +4% base gun on top of the 11-26 per-boon bullet trim\
    \ \u2014 while Sharpshooter falloff +18% and the 42m orb keep her edge damage\
    \ and safe farm short. Trooper siege damage after 10m also pressures structures\
    \ she used to chip from range; the gun core is intact, so she is a weaker version\
    \ of the same hero."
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
  notes: 'Minor Update - 11-29-2026 (indirect): excluded from the +4% base gun damage
    a second patch running while lane opponents gained it and +25 HP; troopers now
    deal up to +25% to objectives after 10m, eroding her ranged structure chip.

    Minor Update - 11-26-2026 (indirect): Sharpshooter falloff +20->+18%, orb drop
    45->42m with 7% less pickup range, exclusion from the +5% per-boon bullet growth,
    and a cheaper Cheat Death for everyone else.

    Halloween 2026 + Gameplay Update (10-30, indirect): High-Velocity Rounds velocity
    60->45% removes the max-range guarantee her gun core buys first and air drag 0.35->0.5
    taxes every airborne exit.'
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
    - Billy
    - Paige
    - Grey Talon
    - Mina
    - Ivy
    loses_to:
    - Violet
    - Rem
    - Celeste
    - Drifter
    - Dynamo
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Billy
    58%, Paige 54%, Grey Talon 54%, Mina 54%, Ivy 53%. Worst: Violet 40%, Rem 43%,
    Celeste 44%, Drifter 45%, Dynamo 46%.'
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
  tier: A
  trend: stable
  why: "Regen frontline whose Essence Bomb is a follow-up rather than an opener after\
    \ the 11-26 cuts, so the Extra Regen/Mystic Regeneration shell and Soul Exchange\
    \ carry the kit. The richer, faster Haunt cycle suits a sustain shell that clears\
    \ camps without backing off, but she is now on the +4% base-gun exclusion list\
    \ \u2014 a relative loss on the gun-bruiser line, not the Soul Exchange one."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-29-2026 (indirect): richer, faster Haunt cycle feeds her\
    \ sustain clear, but she joins the +4% base-gun exclusion list while her lane\
    \ opponents gain it.\nMinor Update - 11-27-2026 (indirect): Baba (near-even 50%\
    \ lane) got Threadsap 12->18 and Granny Long Legs 0.6->0.9 spirit scaling; Apollo,\
    \ whom she beats 63%, took small Riposte buffs.\nMinor Update - 11-26-2026 (direct):\
    \ Essence Bomb 90->85 damage, 1.35->1.3 scaling, arm time 0.65->0.8s, self damage\
    \ 30->50% and T2 +50->+45 \u2014 the bomb is a follow-up, not an opener; Mystic\
    \ Reverb no longer launders Spellbreaker, so Tankbuster is the post-20m slot."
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
    - Mina
    - Venator
    - Vindicta
    - Paradox
    - Warden
    loses_to:
    - Silver
    - Lash
    - Paige
    - Dynamo
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 55%,
    Venator 54%, Vindicta 54%, Paradox 53%, Warden 52%. Worst: Silver 44%, Lash 44%,
    Paige 45%, Dynamo 45%, Haze 47%.'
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
  trend: rising
  why: Melee tank who owns the heavy-melee crate routes and Siphon sustain; the flat
    6.5s Mid-Boss crystal pays the side that starts the pit before a late rotation,
    and contested Rifts now resolve toward the stronger frontline. Still on the +4%
    base-gun exclusion and Hunter's Aura's LOS gate costs him an engage window.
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
  notes: 'Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and
    removed trailing-team Rift resists reward the committed frontline that starts
    the pit; Siphon sustain holds that fight. No direct or item change.

    Minor Update - 11-29-2026 (indirect): crates 180->165s densify the heavy-melee
    crate route only melee tanks can sweep, and the richer Haunt cycle feeds his Siphon
    clear; he is excluded from the +4% base gun.

    Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee hits
    (20s cd, longer T2 debuff), so his brawl into a lane Apollo already wins 51% costs
    more.'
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
    - Pocket
    - Grey Talon
    - Yamato
    - Venator
    - Nurse Harrow
    loses_to:
    - Vyper
    - Apollo
    - Lash
    - Dynamo
    - Mo & Krill
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    57%, Grey Talon 56%, Yamato 55%, Venator 55%, Nurse Harrow 54%. Worst: Vyper 43%,
    Apollo 45%, Lash 46%, Dynamo 47%, Mo & Krill 47%.'
  confidence: 0.7
  released_on: null
  provisional: false
Wraith:
  name: Wraith
  role: gun carry
  archetypes:
  - gun carry
  - late scaler
  tier: C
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
    - Drifter
    loses_to:
    - Seven
    - Venator
    - Silver
    - Bebop
    - Shiv
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Mina 55%,
    Drifter 50%. Worst: Seven 35%, Venator 40%, Silver 43%, Bebop 46%, Shiv 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
McGinnis:
  name: McGinnis
  role: poke/siege controller
  archetypes:
  - poke/siege
  - tank/frontline
  tier: A
  trend: rising
  why: Turret zone controller who clears camps from cover and pays little of the Haunt
    damage; the flat 6.5s Mid-Boss crystal and removed trailing Rift resists now make
    objective fights resolve on bodies already set up, so her turret/wall stack gains.
    Mobile burst divers that jump the wall still delete her turrets.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and\
    \ no trailing-team Rift resists reward pre-positioned turret/wall zoning at objectives;\
    \ no direct or item change.\nMinor Update - 11-29-2026 (indirect): not on the\
    \ gun exclusion list, so the gun-turret line takes the +4% base gun and +25 HP;\
    \ richer Haunts suit cover-clear, and trooper siege damage plus the 40% nearby\
    \ objective share reward her presence at structure kills.\nMinor Update - 11-26-2026\
    \ (direct): Medicinal Specter's bullet-blocking regression is fixed \u2014 a pure\
    \ fix, no power change. Indirectly the +5% per-boon bullet growth lifts the gun-turret\
    \ line and the amp rework makes Escalating Exposure a better mid-game buy; turrets\
    \ clear grouped Haunts from cover without eating the +30% Haunt damage."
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
    - Silver
    - Venator
    - Bebop
    - Shiv
    - Paradox
    loses_to:
    - Paige
    - Drifter
    - Lash
    - Seven
    - Abrams
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Silver
    57%, Venator 56%, Bebop 54%, Shiv 54%, Paradox 53%. Worst: Paige 47%, Drifter
    48%, Lash 48%, Seven 48%, Abrams 49%.'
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
  tier: C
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
    - Yamato
    - Calico
    - Holliday
    - Infernus
    loses_to:
    - Seven
    - Warden
    - Apollo
    - Vyper
    - Dynamo
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    56%, Yamato 53%, Calico 53%, Holliday 53%, Infernus 52%. Worst: Seven 43%, Warden
    44%, Apollo 44%, Vyper 44%, Dynamo 45%.'
  confidence: 0.72
  released_on: null
  provisional: false
Dynamo:
  name: Dynamo
  role: initiator/support
  archetypes:
  - initiator
  - support/healer
  tier: A
  trend: rising
  why: Tempo initiator whose Singularity sets the Mid-Boss pit and converts on a flat
    6.5s crystal; removing the trailing team's Rift resists means a behind team can
    no longer brawl even at the objective. Durable frontline and channel interrupts
    still check him.
  core_items:
  - Extra Charge
  - Arcane Surge
  - Mystic Expansion
  - Compress Cooldown
  - Duration Extender
  - Warp Stone
  - Refresher
  - Superior Cooldown
  - Unstoppable
  - Debuff Reducer
  build_variants:
  - Spirit AoE initiator
  - Refresher double-ult
  enabled_by:
  - tempo conversion
  - telegraphed Plaza/Bell Tower hub fights (Singularity setup)
  - AoE dispel (Quantum Entanglement)
  - Refresher
  - Singularity pickoff
  - Diviner's Kevlar +10% ultimate CDR (09-16)
  - core tank items untouched
  countered_by:
  - durable frontline (Billy, Mo & Krill, Abrams)
  - Unstoppable buyers
  - long-range CC/silence on the channel
  - anti-heal vs Rejuvenating Aurora
  - Paige lane pressure
  last_changed_patch: Minor Update - 07-28-2026
  notes: "Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and\
    \ no trailing-team Rift resists make a clean Singularity on the pit the whole\
    \ play; Unstoppable/Debuff Reducer/Refresher on the channel tick up. No direct\
    \ or item change.\nMinor Update - 11-29-2026 (indirect): objective nearby bounty\
    \ 25->40% pays the initiator who is actually at the structure kill, he takes the\
    \ +4% base gun and +25 HP, and the 0-20% respawn ramp barely touches a support\
    \ sitting below average net worth.\nMinor Update - 11-04-2026 (indirect): Mo &\
    \ Krill \u2014 his worst listed loss \u2014 got Scorn heal 1.2x->1.3x, Burrow\
    \ radius +0.5m and Combo HP per kill 40->50, so the durable frontline that eats\
    \ Singularity is better at exactly that."
  builds:
  - name: Spirit AoE initiator
    damage: spirit
    core_items:
    - Extra Charge
    - Arcane Surge
    - Mystic Expansion
    - Compress Cooldown
    - Duration Extender
    - Warp Stone
    popularity: primary
    notes: "Every-game spine: cheaper, larger and more frequent Singularity/Rejuvenating\
      \ Aurora, with Warp Stone to reposition into the ult or escape after it \u2014\
      \ all high-share (74-78%) and early buys."
  - name: Refresher double-ult
    damage: spirit
    core_items:
    - Refresher
    - Superior Cooldown
    - Unstoppable
    - Debuff Reducer
    popularity: secondary
    notes: "Late spike for a second Black Hole; self-Unstoppable/Debuff Reducer make\
      \ the channel uninterruptible \u2014 these are his highest-WR items (Refresher\
      \ 57.2%, Superior Cooldown 56.6%)."
  matchups:
    beats:
    - Yamato
    - Venator
    - Infernus
    - Shiv
    - Billy
    loses_to: []
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Yamato
    63%, Venator 61%, Infernus 59%, Shiv 58%, Billy 57%. Worst: .'
  confidence: 0.72
  released_on: null
  provisional: false
Kelvin:
  name: Kelvin
  role: support/healer
  archetypes:
  - support/healer
  - late scaler
  tier: C
  trend: stable
  why: Support/healer whose dome is still the best objective-fight tool at Bell Tower
    and Sunken Plaza and whose Healing Nova spirit scaling 1.1->1.25 carries his throughput.
    Arctic Beam is now a held 2.5s ramp rather than first-contact peel and he is 0.2m
    slower, so both his engage and his disengage are worse; he is on the +4% base-gun
    exclusion list, a negligible loss on a heal shell.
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
  last_changed_patch: Minor Update - 11-29-2026
  notes: "Minor Update - 11-29-2026 (direct): move speed 6.7->6.5m, and Arctic Beam's\
    \ DPS and slow now start at 25% and ramp over 2.5s of contact (bug fix) \u2014\
    \ hold the beam to peel, don't open with it. He is excluded from the +4% base\
    \ gun; the 40% nearby objective share rewards his presence at structure fights.\n\
    Minor Update - 11-26-2026 (direct): Arctic Beam spirit 0.38->0.32, T2 +0.6->+0.5,\
    \ cooldown 28->29s and max debuff 2->2.5s plus Ice Path T3 35->30% spirit trim\
    \ his damage/slow tool; Healing Nova spirit scaling 1.1->1.25 is the offset.\n\
    Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72% with 20%\
    \ faster decay means multi-source anti-heal can't fully shut off Frozen Shelter/Healing\
    \ Booster."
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
    beats: []
    loses_to: []
  matchup_notes: Too few high-rank games to measure matchups right now.
  confidence: 0.55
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
    - Yamato
    - Shiv
    - Grey Talon
    - Mina
    loses_to:
    - Vyper
    - Dynamo
    - Victor
    - Seven
    - Silver
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    63%, Yamato 58%, Shiv 57%, Grey Talon 56%, Mina 55%. Worst: Vyper 42%, Dynamo
    46%, Victor 47%, Seven 47%, Silver 48%.'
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
    - Billy
    - Pocket
    - Calico
    - Grey Talon
    - Venator
    loses_to:
    - Lash
    - Seven
    - Shiv
    - Apollo
    - Paradox
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Billy
    57%, Pocket 57%, Calico 56%, Grey Talon 55%, Venator 54%. Worst: Lash 41%, Seven
    43%, Shiv 44%, Apollo 45%, Paradox 47%.'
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
  trend: stable
  why: Hook initiator whose pick converts into a numbers advantage at a now-deterministic
    6.5s Mid-Boss pit; the hook's Light Melee-value combo and spread-corridor farm
    still cap him. A C-tier coin flip.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal gives
    a hook-first engage less collapse time to beat, and removed trailing Rift resists
    make Rift contests resolve on bodies; no direct or item change.

    Minor Update - 11-29-2026 (indirect): not on the 11-hero exclusion list, so the
    +4% base gun is a free lane-trade and gun-build gain, and Kelvin (47%, one of
    his worst lanes) lost 0.2m move speed plus Arctic Beam''s slow starting at 25%
    and ramping over 2.5s; the hook''s spirit procs still pay Light Melee value and
    spread-corridor farm is untouched.

    Minor Update - 11-26-2026 (direct): Grapple Arm counts as Light Melee for Spirit
    Strike/Spirit Snatch/Melee Lifesteal/Lifestrike instead of full Heavy Melee value,
    thinning the hook combo''s item damage; orb drop 45m->42m and 7% smaller pickup
    range push laners into hook range, a partial offset.'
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
    - Grey Talon
    - Venator
    - Billy
    - Celeste
    - Wraith
    loses_to:
    - Apollo
    - Infernus
    - Silver
    - McGinnis
    - Yamato
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    56%, Venator 56%, Billy 55%, Celeste 55%, Wraith 54%. Worst: Apollo 43%, Infernus
    44%, Silver 46%, McGinnis 46%, Yamato 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Calico:
  name: Calico
  role: mobile assassin
  archetypes:
  - mobile assassin
  tier: B
  trend: rising
  why: "Melee-spirit assassin whose burst window keeps growing \u2014 Leaping Slash\
    \ hits on contact and T3 is +100 damage / 60% CDR \u2014 and three of her worst\
    \ lanes were directly nerfed in the same patch. Stacked-HP frontlines still cap\
    \ her, and Apollo's Riposte now procs on melee hits to punish her dive."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-27-2026 (indirect): Apollo''s Riposte now procs on melee
    hits (20s cd, longer T2 debuff), giving that lane a counter-tool against her melee-spirit
    dive.

    Minor Update - 11-26-2026 (direct): Leaping Slash hits on contact with the first
    hero instead of after passing them, T3 +90->+100 damage and 50->60% CDR; Witchmail''s
    CDR is no longer wasted while Ava damage-locks her, turning a dead slot into a
    real buy. Lady Geist, Wraith and Paradox all took direct nerfs.

    Halloween 2026 + Gameplay Update (10-30, direct): Leaping Slash T3 +60->+90 damage
    and Ava T3 6->8s sharpen her melee-spirit burst and second pick; the raised non-hero
    comeback gold + tick souls punish a snowball that stalls.'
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
    - Venator
    - Bebop
    - Mina
    - Grey Talon
    - Silver
    loses_to:
    - Apollo
    - Lash
    - Seven
    - Holliday
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    58%, Bebop 54%, Mina 53%, Grey Talon 53%, Silver 52%. Worst: Apollo 42%, Lash
    43%, Seven 44%, Holliday 44%, Warden 46%.'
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
  trend: stable
  why: Poke carry who takes the +4% base gun he isn't excluded from and gets free
    structure pressure from trooper siege, so his max-range lane game now converts
    into map damage without standing in range. The Abrams (37%) and Yamato (38%) lanes
    remain unwinnable and Steam Vents still hand divers a free approach on an immobile
    flyer.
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
  notes: 'Minor Update - 11-29-2026 (indirect): takes the +4% base gun (not on the
    exclusion list) and troopers ramping to +25% structure damage off crashing waves
    give his poke/siege free pressure; Abrams (37%) is excluded from the gun buff
    and Kelvin (43%) lost 0.2m move speed with Arctic Beam''s slow front-loaded to
    25%.

    Minor Update - 11-26-2026 (indirect): Sharpshooter falloff 20->18% trims his gun-poke
    capstone in the same patch orb drop fell 45m->42m with 7% less pickup range; he
    is not on the excluded list, so he still gets the +5% per-boon bullet growth.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): Steam Vents give roamers a free
    approach on an immobile flyer, and Healing Snacks blunt the poke he turns into
    lane leads; no camp or crate route suits him.'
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
    - Pocket
    loses_to:
    - Warden
    - Mina
    - Seven
    - Abrams
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Pocket
    51%. Worst: Warden 41%, Mina 42%, Seven 42%, Abrams 44%, Bebop 44%.'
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
  why: "Sustained front line \u2014 Scorn/Burrow, Torment Pulse melee resist and Combo\
    \ lockdown \u2014 and the flat 6.5s Mid-Boss crystal plus removed trailing Rift\
    \ resists reward bodies already committed to the pit; his 0.6 spirit per boon\
    \ still means he holds targets without threatening them."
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-30-2026 (indirect): flat 6.5s Rejuvenator crystal and
    no trailing-team Rift resists reward committed frontline bodies at objectives;
    no direct or item change.

    Minor Update - 11-26-2026 (direct): Ammo 20->25, Scorn counts barrier-absorbed
    damage toward its heal, Combo no longer flings him off tethered/roped targets,
    Burrow passes under the Luggage Cart; two listed losses (Holliday ammo 10->8,
    Lady Geist Essence Bomb 90->85) took direct hits.

    Minor Update - 11-04-2026 (direct): Scorn heal from heroes 1.2x->1.3x, Burrow
    damage radius +0.5m, Combo HP per kill 40->50; Sand Blast T2 slow/dash retuned
    to -28% (from -24%/-26%), a small buff on both axes. Healbane stack ceiling 82.2%->72%
    indirectly helps Scorn sustain.'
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
    - Abrams
    loses_to:
    - Lash
    - Bebop
    - Paradox
    - Shiv
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Abrams
    53%. Worst: Lash 46%, Bebop 48%, Paradox 49%, Shiv 49%.'
  confidence: 0.7
  released_on: null
  provisional: false
Shiv:
  name: Shiv
  role: anti-tank spirit bruiser
  archetypes:
  - tank/frontline
  - mobile assassin
  tier: C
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
    - Holliday
    - Mina
    - Apollo
    - Grey Talon
    - Wraith
    loses_to:
    - Dynamo
    - Haze
    - Graves
    - McGinnis
    - Vyper
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Holliday
    56%, Mina 55%, Apollo 54%, Grey Talon 54%, Wraith 54%. Worst: Dynamo 42%, Haze
    43%, Graves 45%, McGinnis 46%, Vyper 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Ivy:
  name: Ivy
  role: support/healer
  archetypes:
  - support/healer
  tier: B
  trend: stable
  why: 'Best peel in the game plus a 53.7% support win rate, and the +4% base gun
    lands squarely on her Monster Rounds/Titanic/Tesla core while +25 base HP partly
    refunds the health-per-boon cut. The Seven lane (46%) got worse, not better: the
    Haunt payout 71->85 funds his one-cycle clear.'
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "Minor Update - 11-29-2026 (indirect): +4% base gun (she is not excluded)\
    \ lands on her primary Gun Ivy core and +25 base HP partly refunds the 11-26 health-per-boon\
    \ cut; the counterweight is Seven \u2014 her 46% lane and the patch's biggest\
    \ jungle winner \u2014 taking the same gun buff.\nMinor Update - 11-26-2026 (direct):\
    \ Health per boon -6% on top of the global base-HP shift; Stone Form's -25s cooldown\
    \ moves T2->T3 while the +0.75s stun moves to T2 and T3 spirit scaling drops 1.5->1.2;\
    \ Air Drop's 300 barrier moves T1->T2. Witchmail's CDR no longer wasted while\
    \ Air Drop damage-locks her; Capacitor shock 43->37 hits her late gun slot.\n\
    Minor Update - 11-04-2026 (indirect): Healbane stack ceiling 82.2%->72% and 2-stack\
    \ 57.8%->54.7% partially reverse the 10-30 tether-heal crush; one Healbane on\
    \ the team is now the right amount. Mo & Krill's Scorn/Burrow buffs make his displacement\
    \ harder to heal through."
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
    - Infernus
    - Warden
    - Paradox
    - Shiv
    - Pocket
    loses_to:
    - Silver
    - Vindicta
    - Lash
    - Dynamo
    - Seven
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Infernus
    60%, Warden 54%, Paradox 54%, Shiv 53%, Pocket 53%. Worst: Silver 45%, Vindicta
    47%, Lash 48%, Dynamo 48%, Seven 49%.'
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
    - Paradox
    - Yamato
    - Calico
    - Pocket
    loses_to:
    - Violet
    - Apollo
    - Ivy
    - Dynamo
    - Lady Geist
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    59%, Paradox 56%, Yamato 55%, Calico 54%, Pocket 53%. Worst: Violet 43%, Apollo
    44%, Ivy 46%, Dynamo 47%, Lady Geist 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
Yamato:
  name: Yamato
  role: mobile burst assassin
  archetypes:
  - mobile assassin
  - burst caster
  tier: B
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
    - Venator
    - Silver
    - Pocket
    - Bebop
    - Vindicta
    loses_to:
    - Dynamo
    - Haze
    - Apollo
    - Abrams
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    56%, Silver 55%, Pocket 55%, Bebop 54%, Vindicta 54%. Worst: Dynamo 37%, Haze
    42%, Apollo 42%, Abrams 45%, Warden 45%.'
  confidence: 0.62
  released_on: null
  provisional: false
Lash:
  name: Lash
  role: mobile initiator
  archetypes:
  - mobile assassin
  - initiator
  tier: S
  trend: rising
  why: Highest-pick S-tier initiator whose spirit stomp core is untouched and whose
    Death Slam now lifts enemies cleanly off bridges and ledges instead of snagging;
    Flog also hits Steam Vent campers. Silver and air-drag slows remain the counter.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: 'Minor Update - 11-26-2026 (direct): Death Slam lifts enemies on surfaces
    like the Patron-base bridge and no longer snags on ledges/signs/cliff edges, Flog
    hits enemies hidden in Steam Vents, and he sees which latches lose line of sight;
    Sharpshooter falloff 20->18% trims the Gun Lash variant and Dispel Magic 45->52s
    hits his flex defensive slot.

    Halloween 2026: Grapple T3 adds +4m jump velocity; Steam Vents now add +150% stamina
    regen, which feeds his dash-and-re-enter pattern. Spirit stomp core untouched.

    Shh... This Won''t Hurt a Bit. (10-20, indirect): districts and Steam Vents extend
    his dive routes beyond three lanes, and hub fights at Bell Tower/Sunken Plaza
    concentrate teams into Ground Strike; objective parries no longer reset.'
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
    - Sinclair
    - Holliday
    - Pocket
    - Mina
    - Venator
    loses_to:
    - Seven
    - Vyper
    - Dynamo
    - Violet
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Sinclair
    59%, Holliday 59%, Pocket 59%, Mina 58%, Venator 57%. Worst: Seven 48%, Vyper
    49%, Dynamo 49%, Violet 50%, Haze 50%.'
  confidence: 0.6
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
  trend: falling
  why: "Spirit carry with a slow Affliction ramp in a patch that made objectives convert\
    \ faster \u2014 the lead-scaled crystal delay and the trailing team's Rift resists\
    \ are both gone, so tempo comps close before he spikes. He still folds to anything\
    \ that out-ranges or sticks to a low-HP caster, and his splash clear captures\
    \ only a fraction of Haunt income."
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
  notes: '11-30: no direct change; both objective stalling levers are deleted (crystal
    drops in a flat 6.5s regardless of net-worth lead, no trailing-team Rift resists),
    so the tempo comps that already beat his Affliction ramp get a faster clock and
    he has no defensive stat grant to flip a losing objective fight.


    Minor Update - 11-29-2026 (indirect): Kelvin (his 38% lane) lost 0.2m move speed
    and had Arctic Beam''s slow/DPS reworked to start at 25% and ramp over 2.5s, and
    +4% base gun plus +25 HP are worth more on a low-HP caster; his clear is Monster
    Rounds/Cultist Sacrifice splash, not a one-cycle camp engine, so the richer Haunt
    cycle pays him a fraction of Seven''s gain.


    Minor Update - 11-26-2026 (indirect): Dispel Magic 45->52s removes the second
    cleanse from the cloak-skirmish shell, Majestic Leap can no longer be reactivated
    while Cursed, Spirit Burn 8->7s trims the Affliction late slot, and comeback souls
    -5% with a richer first kill erodes the slow-economy ramp.'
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
    beats:
    - Venator
    - Shiv
    - Vindicta
    - Calico
    loses_to:
    - Haze
    - Seven
    - Lash
    - Abrams
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    56%, Shiv 54%, Vindicta 52%, Calico 52%. Worst: Haze 37%, Seven 41%, Lash 41%,
    Abrams 43%, Holliday 43%.'
  confidence: 0.58
  released_on: null
  provisional: false
Vyper:
  name: Vyper
  role: gun carry
  archetypes:
  - gun carry
  tier: A
  trend: stable
  why: Pure-gun carry who kept the 11-26 per-boon bullet growth but was added to the
    11-29 base-gun exclusion list, so the +4% now goes to the lane opponents she trades
    with and her early game is purely curve-dependent; the spirit-amp splice stays
    gutted and Buff Container Bullet Resist taxes her damage type.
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
  notes: "11-29: no direct change; added to the base gun exclusion list, so the +4%\
    \ goes to her lane opponents \u2014 the level-1 trade now loses on paper, play\
    \ for the Close Quarters/Rapid Rounds spike instead. Medium Haunt 71->85 and 165s\
    \ crates are worth little to a gun build without heavy-melee crate access, and\
    \ the respawn tax now starting at 0% net worth lead taxes her early dive gold.\n\
    \n11-26: no direct change; +5% bullet damage growth per boon (she is not on the\
    \ exclusion list) plus Apollo's Riposte bullet-trigger loss help her, while 8%\
    \ less base HP and 10% harder troopers raise the cost of her early dives.\n\n\
    11-04: no direct change; Mo & Krill's Scorn 1.2x->1.3x and Burrow radius +0.5m\
    \ make the lift/combo dive on her cleaner."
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
    - Haze
    - Abrams
    - Drifter
    - Paige
    - Paradox
    loses_to:
    - Dynamo
    - Warden
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Haze 58%,
    Abrams 57%, Drifter 57%, Paige 56%, Paradox 56%. Worst: Dynamo 45%, Warden 48%.'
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
    - Grey Talon
    - Pocket
    - Venator
    - Warden
    loses_to:
    - Lash
    - Apollo
    - Violet
    - Vyper
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Grey Talon
    58%, Pocket 55%, Venator 52%, Warden 50%. Worst: Lash 42%, Apollo 43%, Violet
    43%, Vyper 44%, Haze 45%.'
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
    - Graves
    - Pocket
    - Vindicta
    - Infernus
    - Paradox
    loses_to:
    - Vyper
    - Dynamo
    - Seven
    - Viscous
    - Holliday
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Graves
    59%, Pocket 56%, Vindicta 55%, Infernus 55%, Paradox 54%. Worst: Vyper 43%, Dynamo
    45%, Seven 45%, Viscous 45%, Holliday 46%.'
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
    - Grey Talon
    - Paradox
    loses_to:
    - Violet
    - Dynamo
    - Graves
    - Calico
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    60%, Grey Talon 51%, Paradox 51%. Worst: Violet 38%, Dynamo 39%, Graves 39%, Calico
    42%, Lash 43%.'
  confidence: 0.6
  released_on: null
  provisional: false
Victor:
  name: Victor
  role: tank/frontline
  archetypes:
  - tank/frontline
  tier: A
  trend: rising
  why: 'Sustain frontline that now converts its own pit: with the Rejuvenator dropping
    in a flat 6.5s regardless of lead and no trailing-team Rift resists, the grind-down
    leads his Torment Pulse/Escalating Exposure shell builds turn into objectives.
    Weak to burst on a low HP-per-boon frame, anti-heal, and ranged poke.'
  core_items:
  - High-Velocity Rounds
  - Extra Regen
  - Extra Spirit
  - Opening Rounds
  - Torment Pulse
  - Healing Booster
  - Enduring Speed
  - Spirit Lifesteal
  - Mystic Vulnerability
  - Infuser
  - Escalating Exposure
  build_variants:
  - Spirit sustain bruiser
  - Weapon-tempo start
  enabled_by:
  - harder Haunt camps reward regen/sustain
  - Spirit Lifesteal + Healing Booster sustain stack
  - melee-diver meta he outlasts (Mina, Calico, Lash)
  - flat 6.5s Rejuvenator drop (no lead scaling) converts a held pit before the trailing
    team rotates
  countered_by:
  - burst vs low HP-per-boon (Yamato, Holliday)
  - anti-heal and trimmed healing items
  - ranged poke / flyers (Vindicta)
  - tank stat-checks (Abrams, Mo & Krill)
  - CC
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-30: no direct change; the Mid-Boss brake on his leads is deleted \u2014\
    \ the lead-scaled 7.5-9s crystal is a flat 6.5s and the trailing team loses its\
    \ Rift resists, so a pit his frontline already holds pays out faster and contested\
    \ Rifts go to the beefier front.\n\n11-29: no direct change; Medium Haunt 71->85\
    \ with 1.5%/min growth and 10-15s faster respawns pay a frontline that clears\
    \ camps without backing, and he takes the +4% base gun on his HVR/Opening Rounds\
    \ start. (The 60%-HP Mid-Boss roar and 9s crystal timer noted here are superseded\
    \ by 11-30.)\n\n11-04: no direct change; Healbane's 4-stack ceiling 82.2->72%\
    \ weakens the stacked anti-heal that counters his sustain shell."
  builds:
  - name: Spirit sustain bruiser
    damage: spirit
    core_items:
    - Extra Regen
    - Extra Spirit
    - Torment Pulse
    - Healing Booster
    - Enduring Speed
    - Spirit Lifesteal
    - Mystic Vulnerability
    - Infuser
    - Escalating Exposure
    popularity: primary
    notes: 'Default build: stack regen through lane, then spirit DoT (Torment Pulse,
      Mystic Vulnerability, Escalating Exposure) to grind fights down while outlasting
      them.'
  - name: Weapon-tempo start
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    popularity: secondary
    notes: Very early weapon items (~2.4 and 5.1 min) to win the lane last-hit/deny
      war before pivoting into the spirit build; 40% share and the best WR of any
      cluster item.
  matchups:
    beats:
    - Haze
    - Drifter
    - Shiv
    loses_to:
    - Lash
    - Seven
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Haze 53%,
    Drifter 50%, Shiv 50%. Worst: Lash 45%, Seven 48%, Bebop 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
Paige:
  name: Paige
  role: lane-winning support
  archetypes:
  - support/healer
  - lane bully
  tier: S
  trend: stable
  why: 'Still the best lane-winning support: the 11-29 +4% base gun (she is not excluded)
    repays most of her base bullet 35->32 lane cut, post-10m trooper siege converts
    the lanes she wins into structure damage without her standing there, and the 165s
    crate timer densifies her ~2:30 route.'
  core_items:
  - High-Velocity Rounds
  - Opening Rounds
  - Extra Charge
  - Slowing Hex
  - Mystic Expansion
  - Knockdown
  - Superior Cooldown
  - Greater Expansion
  build_variants:
  - Tempo support
  - CC lockdown
  enabled_by:
  - 09-16 buffs (heavy melee spirit scaling; Captivating Read talents)
  - tempo / lane-wins meta
  - anti-flyer shifts (air-drag slows, Silver's Weighted Bola)
  - Billy/Abrams frontline partners
  - guaranteed crate routes from ~2:30 + Healing Snacks
  countered_by:
  - burst assassins (Yamato, Lash, Holliday)
  - Rem
  - Ivy
  - anti-heal (single-source Healbane, Toxic Bullets 40%, Crippling Headshot 40%)
  last_changed_patch: Halloween 2026 + Gameplay Update
  notes: "11-29: no direct change; not on the base gun exclusion list, so +4% base\
    \ gun partly repays the 10-30 bullet 35->32 cut. Troopers ramp to +25% vs objectives\
    \ after 10m, so her lane pressure now converts on its own; crate respawn 180->165s\
    \ densifies the 36+4.0/min route; the 0%-start respawn tax barely touches a support's\
    \ net worth.\n\n11-04: no direct change; multi-source Healbane cut (2-stack 57.8->54.7%,\
    \ 4-stack 82.2->72%) weakens the anti-heal answer to her heal shell.\n\n10-30\
    \ Halloween + Gameplay Update: base bullet 35->32 (~9% lane cut; growth 0.52->0.61\
    \ pays back later); HVR velocity 60->45 weakens her 1.2-min buy \u2014 Opening\
    \ Rounds before HVR is now the safer opener, and comeback gold blunts the lead\
    \ she converts."
  builds:
  - name: Tempo support
    damage: hybrid
    core_items:
    - High-Velocity Rounds
    - Opening Rounds
    - Extra Charge
    - Slowing Hex
    - Mystic Expansion
    - Superior Cooldown
    - Greater Expansion
    popularity: primary
    notes: Cheap weapon T1/T2 win the lane (HVR 1.2m, Opening Rounds 4.6m), then spirit
      charges/cooldown/range spam Captivating Read and Plot Armor to snowball a carry.
  - name: CC lockdown
    damage: spirit
    core_items:
    - Slowing Hex
    - Knockdown
    popularity: secondary
    notes: Adds anti-mobility lockdown for pick comps; creator-flagged 'CC-slop,'
      and Knockdown's 50.8% WR (below her 52.7%) marks it as the weaker path.
  matchups:
    beats:
    - Lady Geist
    - Mina
    - Celeste
    - Bebop
    - Silver
    loses_to:
    - Apollo
    - Vyper
    - Dynamo
    - Vindicta
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Lady Geist
    55%, Mina 55%, Celeste 54%, Bebop 53%, Silver 53%. Worst: Apollo 43%, Vyper 44%,
    Dynamo 44%, Vindicta 46%, Lash 46%.'
  confidence: 0.6
  released_on: null
  provisional: false
Billy:
  name: Billy
  role: tank/frontline
  archetypes:
  - tank/frontline
  - lane bully
  tier: B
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
    - Venator
    - Silver
    - Paige
    - Shiv
    - Drifter
    loses_to:
    - Vindicta
    - Holliday
    - Dynamo
    - Seven
    - Bebop
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    52%, Silver 51%, Paige 51%, Shiv 51%, Drifter 50%. Worst: Vindicta 42%, Holliday
    43%, Dynamo 43%, Seven 44%, Bebop 45%.'
  confidence: 0.58
  released_on: null
  provisional: false
Apollo:
  name: Apollo
  role: lane bully initiator
  archetypes:
  - lane bully
  - initiator
  - tank/frontline
  tier: A
  trend: rising
  why: Lane-bully initiator whose Riposte procs on melee hits on a 20s cooldown with
    a longer T2 debuff, so bruisers cannot brawl him for free while bullets still
    bypass it. The deterministic 6.5s Mid-Boss rewards starting the pit first, which
    is exactly his engage pattern.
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
  - Riposte procs on melee hits (20s cd, T2 debuff +1.25s) and still deflects ability
    damage; Pommel Hit 100 + 1.5 spirit flat damage scales with the new amp rules
  - spirit item pool untouched
  - tower-dive still open with T3 bullet resist vs the parry-cooldown change
  countered_by:
  - Lash
  - Abrams
  - Mo & Krill
  - Warden
  - gun carries that can now shoot into Riposte freely (no bullet trigger, no disarm)
  - anti-heal vs his Locket/heal sustain
  last_changed_patch: Minor Update - 11-27-2026
  notes: "11-30: no direct change; starting the Mid-Boss pit now converts on a flat\
    \ 6.5s with no lead penalty and the trailing team gets no Rift resists, so his\
    \ engage-then-stand fights at objectives gain a hair \u2014 still a spirit-leaning\
    \ lane bully with no structural change.\n\nMinor Update - 11-27-2026 (direct):\
    \ Riposte now procs on melee hits, cooldown 22->20s and T2 debuff +1->+1.25s \u2014\
    \ the parry is a lane tool against bruisers again; the bullet trigger stays removed.\n\
    \nMinor Update - 11-26-2026 (direct): Riposte no longer triggers off bullets but\
    \ deflects ability damage; Pommel Hit is knockup + 50% slow + 2s stamina lock\
    \ with 100+1.5 spirit damage, losing disarm and melee-resist shred; Flawless Advance\
    \ 26->30s, Riposte T1 -9s, Disengaging Sigil 11s."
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
    - Yamato
    - Calico
    - Bebop
    - Mina
    - Paige
    loses_to:
    - Silver
    - Shiv
    - Seven
    - Haze
    - Lash
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Yamato
    58%, Calico 58%, Bebop 57%, Mina 57%, Paige 57%. Worst: Silver 46%, Shiv 46%,
    Seven 47%, Haze 47%, Lash 48%.'
  confidence: 0.6
  released_on: null
  provisional: false
Rem:
  name: Rem
  role: support/healer
  archetypes:
  - support/healer
  tier: C
  trend: rising
  why: Coin-flip support whose percent-max-HP heal is exactly the stat the richer
    11-29 jungle rewards on a faster Haunt cycle, on a frame that also collected the
    +4% base gun and +25 HP; he still loses the heal-slot duel to Ivy and the tempo
    clock ends fights before his sustain pays.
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
  notes: "11-29: no direct change; Medium Haunt 71->85 with faster respawns make his\
    \ percent-max-HP heal a jungler-enabler rather than only a lane tool, and he is\
    \ not on the base gun exclusion list (+4%, +25 HP on a low-HP frame). Nothing\
    \ addresses his only measured loss (Haze 46%).\n\n11-26 Minor: no direct change;\
    \ Healing Nova spirit scaling 1.1->1.25 is throughput on his spirit-heal shell\
    \ and 30%-harder Haunts raise the value of his percent-max-HP heal, though health\
    \ snacks 180->120s cheapen part of the job \u2014 held D/rising.\n\n11-04 Minor:\
    \ no direct change; Healbane's stacked heal-cut ceiling 82.2->72% protects his\
    \ percent-HP heal from multi-source anti-heal, but Mo & Krill's Scorn/Burrow buffs\
    \ sharpen a listed loss \u2014 held D/rising."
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
    - Vindicta
    - Venator
    - Mina
    - Bebop
    - Paradox
    loses_to:
    - Lash
    - Seven
    - Silver
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Vindicta
    57%, Venator 54%, Mina 54%, Bebop 53%, Paradox 52%. Worst: Lash 43%, Seven 47%,
    Silver 50%.'
  confidence: 0.6
  released_on: null
  provisional: false
Silver:
  name: Silver
  role: gun tank carry
  archetypes:
  - gun carry
  - tank/frontline
  tier: B
  trend: rising
  why: "Front-line gun tank who wins the level-1 trade with the full +4% base gun\
    \ while four of her five listed losing lanes sit on the exclusion list, and whose\
    \ objective fights now resolve on bodies \u2014 flat 6.5s Rejuvenator, no trailing-team\
    \ Rift resists. She still loses the attrition lane to Lady Geist and folds to\
    \ anti-heal stacking."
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
  - base gun +4% applies to her while four listed losing lanes (Lady Geist, Holliday,
    Haze, Abrams) are excluded
  - Tough Crate respawn 180->165s on her Melee Lifesteal route
  countered_by:
  - CC/debuff spam (Mo & Krill, Bebop, Paradox, The Doorman)
  - kiting and slows
  - anti-heal stacking (Decay -55%, Toxic Bullets 40%, Healbane) vs her Melee Lifesteal/Restorative
    Shot sustain
  - anti-tank bruisers (Shiv) and enemy Tankbuster buyers
  - Hunter's Aura no longer shreds through walls; Spirit Shielding 18->15%
  - matches up badly vs Lash and Drifter
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-30: no direct change; the mid-game objective fights her gun-tank body\
    \ wants now resolve on stats \u2014 flat 6.5s crystal drop and no trailing-team\
    \ Rift resists \u2014 and she carries no late-scaler tag, so the deleted stalling\
    \ tools cost her nothing while they cost farm-then-scale comps time.\n\n11-29\
    \ Minor: no direct change; not on the base gun exclusion list so she takes the\
    \ full +4% while Lady Geist, Holliday, Haze and Abrams gain nothing, crate respawn\
    \ 180->165s raises Tough Crate uptime on her heavy-melee route, and nearby objective\
    \ share 25->40% pays the body on the structure. D -> C, trend held rising.\n\n\
    Minor Update - 11-27-2026 (indirect): Apollo's Riposte now procs on melee hits\
    \ (20s cd, longer T2 debuff), making Silver's heavy-melee trades into him riskier."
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
    - Wraith
    - Lady Geist
    - Ivy
    - Venator
    - Apollo
    loses_to:
    - Violet
    - Seven
    - McGinnis
    - Yamato
    - Vyper
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Wraith
    57%, Lady Geist 56%, Ivy 55%, Venator 55%, Apollo 54%. Worst: Violet 41%, Seven
    43%, McGinnis 43%, Yamato 45%, Vyper 45%.'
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
  tier: C
  trend: falling
  why: Flying spirit burster whose refunded Haunt income and Radiant Daggers flat-damage
    amp still buy a real one-rotation kill, but she is a late scaler in a patch that
    deleted both stalling levers, so an ahead team's Mid-Boss converts into a push
    window before her ramp arrives. Silver's grounding anti-air tax and the anti-heal
    stack on her sustain shell are still her ceilings.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-30 Minor: no direct change; the flat 6.5s Rejuvenator (lead-scaled delay\
    \ deleted) and the removed trailing-team Unstable Rift resists are exactly the\
    \ two comeback lenses her late-scaler ramp wanted \u2014 C held, trend stable\
    \ -> falling.\n11-29 Minor: no direct change; richer, faster Haunt cycle refunds\
    \ the AoE camp clear the 11-26 Haunt buff taxed, and she is not on the exclusion\
    \ list so she takes +4% base gun (small on a spirit build). Silver \u2014 her\
    \ grounding counter \u2014 gained both, so the anti-air tax is unchanged. Held\
    \ C/stable.\n11-26 Minor: Radiant Daggers' spirit amp now applies to flat spirit\
    \ damage (Stalker etc.) and Light Eater hits enemies inside Steam Vents \u2014\
    \ two fixes, no numbers moved. The amp rework plus 8% base HP off raises her burst\
    \ ceiling while Cheat Death/Dispel Magic cooldowns lengthen; harder Haunts keep\
    \ the jungle closed to her \u2014 held D, trend falling -> stable."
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
    - Vindicta
    - Pocket
    - Venator
    - Mina
    - Shiv
    loses_to:
    - Bebop
    - Seven
    - Paige
    - Lash
    - Drifter
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Vindicta
    56%, Pocket 55%, Venator 54%, Mina 53%, Shiv 52%. Worst: Bebop 45%, Seven 45%,
    Paige 46%, Lash 47%, Drifter 47%.'
  confidence: 0.6
  released_on: null
  provisional: false
Violet:
  name: Violet
  role: spirit zone-control caster
  archetypes:
  - spirit carry
  - burst caster
  - initiator
  - late scaler
  tier: B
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
  notes: "11-29 Minor: no direct change; Medium Haunt 71->85 with 1.5%/min growth\
    \ and faster respawns raise her AoE spirit clear income, crate respawn 180->165s\
    \ supports the heavy-melee crate route she opens without a gun build, and nearby\
    \ objective share 25->40% pays the Bell Tower/Sunken Plaza zone fights she wants.\
    \ Baba's new light-melee spirit damage strengthens a listed frontline loss (41%).\
    \ Held C/stable.\n11-27 Minor: no direct change; Baba's Threadsap 12->18 and Granny\
    \ Long Legs 0.6->0.9 scaling strengthen a listed frontline loss (41% vs Baba),\
    \ the only cross-hero pressure on her \u2014 held D, trend stable.\n11-04 Minor:\
    \ no direct change; Healbane's stacked heal-cut ceiling 82.2->72% is the one item-side\
    \ relief for her Radiant Regeneration/Mystic Regeneration/Healing Booster stack,\
    \ while Baba's resist/melee cuts soften a listed loss and Rat King's buffs worsen\
    \ another \u2014 held B, trend falling -> stable."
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
    beats:
    - Venator
    - Vindicta
    - Silver
    - Warden
    - Mina
    loses_to:
    - Paradox
    - Seven
    - Bebop
    - Drifter
    - Haze
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Venator
    62%, Vindicta 60%, Silver 59%, Warden 57%, Mina 57%. Worst: Paradox 48%, Seven
    49%, Bebop 49%, Drifter 49%, Haze 50%.'
  confidence: 0.6
  released_on: '2026-10-16'
  provisional: false
Nurse Harrow:
  name: Nurse Harrow
  role: marksman-support hybrid
  archetypes:
  - gun carry
  - support/healer
  tier: B
  trend: stable
  why: Marksman-healer pinned to the Titanic Magazine mag-dump by -30% bullet velocity,
    and that close-range build is exactly where the +4% base gun and +25 HP land;
    Vindicta and Holliday, two of her four listed losses, sit on the exclusion list.
    Still 0 base regen on a 730-HP frame with no dash.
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
  last_changed_patch: Minor Update - 11-26-2026
  notes: "11-29 Minor: no direct change; not on the exclusion list so she takes the\
    \ full +4% base gun on her mag-dump primary while Vindicta and Holliday gain nothing,\
    \ and +25 base HP is a real buffer on a 0-regen 730-HP frame. The -30% bullet\
    \ velocity from 11-26 is unchanged. A held, trend falling -> stable.\n11-26 Minor:\
    \ bullet velocity -30% with steeper long-range falloff and Leech Therapy projectile\
    \ speed -15%; Healing Needles no longer grants a Spellslinger/Radiant Regeneration\
    \ charge. She is not on the excluded list, so she keeps the +5% bullet damage\
    \ growth per boon, and health snacks 180->120s blunt the lane tax \u2014 A ->\
    \ B, trend stable -> falling.\n11-04 Minor: B held. Bullet damage +8%, Lurking\
    \ Terrors fear buildup 2->1.75s and vertical angle 50->65% \u2014 faster, wider\
    \ lockdown steadies a falling A-tier; single-source anti-heal still answers her\
    \ healing-based sustain."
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
    notes: "The build lands before 10 minutes and buys uptime, not damage: Titanic\
      \ Magazine (98%) is her fire-rate package and Kinetic Dash plus Extra Stamina\
      \ buy the dash her kit lacks. The -30% bullet velocity makes this the default\
      \ over any long-range poke \u2014 play closer to land shots. Healing Booster\
      \ is out now that it lost Extra Regen and +3 flat regen, so Extra Regen carries\
      \ the lane alone."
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
      \ win rates \u2014 ability uptime, not raw spirit, is the payload. Healing Needles\
      \ no longer grants a charge, so the charge-item cycle is gone; lean on uptime\
      \ and its 0.2->0.24 spirit scaling instead."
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
      win rate is 'already winning'. With -30% bullet velocity, buy it as a stacked-fight
      multiplier, not for reach.
  matchups:
    beats:
    - Paradox
    - Vindicta
    - Venator
    - Drifter
    - Shiv
    loses_to:
    - Seven
    - Abrams
    - Lash
    - Silver
    - Paige
  matchup_notes: 'Measured win rate over 14 days at Ascendant and up. Best: Paradox
    54%, Vindicta 54%, Venator 52%, Drifter 52%, Shiv 52%. Worst: Seven 43%, Abrams
    46%, Lash 47%, Silver 47%, Paige 49%.'
  confidence: 0.6
  released_on: '2026-10-20'
  provisional: false


## Win/pick-rate snapshot (last 14 days before this patch, ranked matches, all ranks; tier and 80% CI are measured)

hero | WR% | PR% | matches | tier | 80% CI | presence%
Baba | 56.0 | 5.9 | 33875 | S | 55.6-56.3 | 13.1
Seven | 55.6 | 45.8 | 262230 | S | 55.4-55.7 | 51.4
Paige | 54.8 | 40.6 | 232605 | S | 54.6-54.9 | 44.4
Graves | 54.7 | 38.6 | 221176 | S | 54.6-54.9 | 61.1
Rat King | 54.6 | 26.0 | 148607 | S | 54.4-54.8 | 27.9
Haze | 53.6 | 53.6 | 307006 | S | 53.5-53.7 | 85.5
Lash | 53.2 | 47.9 | 274019 | S | 53.1-53.3 | 63.3
Victor | 53.1 | 25.4 | 145305 | A | 52.9-53.2 | 37.8
Dynamo | 52.7 | 31.8 | 182013 | A | 52.6-52.9 | 41.8
Lady Geist | 52.0 | 29.9 | 170997 | A | 51.8-52.1 | 41.3
Abrams | 51.9 | 36.1 | 206950 | A | 51.8-52.0 | 39.9
Apollo | 51.8 | 22.2 | 127154 | A | 51.6-51.9 | 40.1
McGinnis | 51.6 | 15.9 | 90943 | A | 51.4-51.9 | 28.6
Drifter | 51.5 | 49.6 | 284120 | A | 51.4-51.6 | 62.2
Vyper | 51.3 | 15.1 | 86235 | A | 51.0-51.5 | 20.8
Ivy | 50.8 | 20.9 | 119424 | B | 50.6-51.0 | 22.6
Warden | 50.8 | 24.8 | 141929 | B | 50.6-51.0 | 32.0
Nurse Harrow | 50.7 | 18.4 | 105462 | B | 50.5-50.9 | 32.9
Calico | 50.7 | 22.3 | 127596 | B | 50.5-50.9 | 28.1
Solomon | 50.6 | 8.9 | 51152 | B | 50.3-50.9 | 22.2
Deadman Danny | 50.3 | 12.6 | 71934 | B | 50.1-50.6 | 38.5
Violet | 49.7 | 15.8 | 90311 | B | 49.5-49.9 | 22.5
Vindicta | 49.6 | 32.6 | 186599 | B | 49.4-49.7 | 47.3
Billy | 49.5 | 33.9 | 194108 | B | 49.4-49.6 | 37.1
Silver | 48.9 | 27.6 | 158115 | B | 48.7-49.1 | 32.8
Yamato | 48.8 | 23.9 | 136942 | B | 48.6-49.0 | 28.7
Mo & Krill | 48.2 | 16.5 | 94551 | C | 48.0-48.4 | 20.9
Infernus | 48.1 | 44.4 | 254441 | C | 48.0-48.2 | 52.0
Shiv | 48.0 | 49.2 | 281607 | C | 47.9-48.1 | 58.3
Celeste | 47.9 | 25.5 | 146046 | C | 47.8-48.1 | 31.1
Kelvin | 47.9 | 9.9 | 56681 | C | 47.7-48.2 | 18.7
Holliday | 47.8 | 24.5 | 140188 | C | 47.6-47.9 | 31.2
Sinclair | 47.2 | 11.7 | 66861 | C | 47.0-47.5 | 14.8
Bebop | 47.2 | 48.0 | 275077 | C | 47.0-47.3 | 70.9
Viscous | 47.1 | 14.1 | 80692 | C | 46.9-47.3 | 16.3
Paradox | 46.7 | 30.5 | 174619 | C | 46.5-46.9 | 35.6
Wraith | 46.7 | 25.2 | 144136 | C | 46.5-46.8 | 41.4
Rem | 46.4 | 30.3 | 173487 | C | 46.3-46.6 | 33.9
Grey Talon | 46.3 | 19.5 | 111480 | C | 46.1-46.5 | 21.5
The Doorman | 45.4 | 18.3 | 104547 | C | 45.2-45.6 | 33.0
Venator | 45.1 | 39.5 | 226125 | D | 45.0-45.3 | 41.6
Pocket | 44.8 | 22.6 | 129171 | D | 44.7-45.0 | 25.1
Mina | 44.4 | 34.4 | 196933 | D | 44.2-44.5 | 38.5
Mirage | 43.9 | 10.0 | 57350 | D | 43.7-44.2 | 11.2
(tier? = the measured tier is more likely wrong than right)

## Time-limited event in this patch

The Broker's holiday gifts. Live since December 22. Valve says it ends around Christmas, with a possible weekend encore.
- In Standard and Ranked, the Broker offers one of three items at 7, 14, 21 and 28 minutes, one tier higher each time. In Brawl you get an extra pick each round.
- The items cost no souls and go into four separate Broker slots. You also get one extra active item slot during the event.
- Every item also comes with one random penalty to a single stat, and higher tiers cost more. For example, about 60 health or 6% weapon damage at Tier 1, and 150 health or 18% weapon damage at Tier 4.
Tier 1 (from 7 min):
  - Christmas Cracker (weapon, passive): When you and an ally shoot the same enemy hero within 2s, they take 125 spirit damage and you both get +25% fire rate and infinite ammo for 4s. 12s cooldown.
  - Hand Warmers (weapon, passive): Your fire rate can't be slowed, and it ramps up to +25% after 2s of continuous fire.
  - Icicle Rounds (weapon, passive): Every 5s your next bullet pierces enemies for 75 extra spirit damage and a 25% slow. Also +12% weapon damage.
  - Lump of Coal (weapon, active): Throw coal at an enemy hero: weapon damage, -10% bullet resist for 10s, and one random ability and one item get extra cooldown.
  - Stocking Stuffer (weapon, passive): Kills add bonus rounds to your next reload, and they deal +50% weapon damage. Reloading early loses them.
  - Charity Kettle (vitality, passive): 15% of your trooper and Haunt souls go into a kettle that doubles them. At 500 souls it pays a poorer teammate and you gain 50 permanent max health. [Not in Street Brawl]
  - Gingerbread Man (vitality, passive): Taking damage from an enemy hero gives you +3 m/s move speed and faster stamina recovery for 3s.
  - No Peeking (vitality, passive): Hide a present at a marked spot. If no enemy breaks it within 120s, you get 2 of every permanent buff. [Not in Street Brawl]
  - Snow Boots (vitality, passive): 60% slow resist, 15% status resist and 70% resistance to knockbacks, knock-ups and pulls.
  - Jack-in-the-Box (spirit, active): Throw a trap that lasts 80s. It deals 120 spirit damage, knocks up for 1s, then reveals the target with -15% spirit resist for 10s.
  - Peppermint (spirit, passive): Ability damage steals 1 stamina from an enemy hero and gives it to you, every 8s.
  - Snow Day (spirit, active): Freezes every structure on the map except Patrons for 7s. They can't act, but their resistances change too. [One per team]
  - Sugar Cookie (spirit, active): 8s of +30 spirit, +30 health regen and fast stamina recovery, then -30 spirit for 7s.
  - Wind-Up Toy (spirit, passive): After 10s without casting, your next ability gets +20 spirit, +25% range and +10% duration.
Tier 2 (from 14 min):
  - Boxing Day (weapon, passive): Heavy melee knocks a present out of an enemy hero worth 100 of their souls and +5% permanent melee damage. If they parry, you drop it instead.
  - Gift of the Magi (weapon, passive): Light melee an ally to lend them 40% of your fire rate, weapon damage and ammo for 120s. Each kill they get gives you a permanent +4% of each.
  - Sleigh Bell (weapon, passive): 3 headshots within 8s mark an enemy hero: revealed through walls for 8s and taking 5 spirit damage per meter moved.
  - Snow Shovel (weapon, passive): Heavy melee also throws snow up to 14m for 70% of its damage and a 30% slow. A parried snow hit doesn't stun you.
  - Snowblind (weapon, passive): Headshots deal 100 extra spirit damage, white out the enemy's screen for 2s and slow them by 30%. Same target only every 14s. [One per team]
  - Yule Log (weapon, active): Drop a log for 18s. Allies within 20m get +25% fire rate, 40% bullet lifesteal and 40% slow resist.
  - Christmas Morning (vitality, passive): Crates and statues are more likely to drop something. Each drop heals you for 40 and gives +3 m/s move speed. Also +4 m/s sprint. [Not in Street Brawl]
  - Dash Away All (vitality, active): For 5s you and allies within 15m dash 25% faster, and jumps and dashes cost no stamina.
  - Gift Exchange (vitality, active): Swap places with an ally up to 25m away. You both get a 400 barrier and +3 m/s move speed.
  - Return To Sender (vitality, passive): Bullets are reflected for 80% damage while you heavy melee or parry. You can hold your parry for up to 1.75s.
  - Spiked Eggnog (vitality, active): 10s of +35% bullet and spirit resist, +35 health regen and +2 m/s move speed. Your aim gets much worse and you stumble once.
  - Advent Calendar (spirit, passive): Pick an ability. Hitting heroes with it adds 3 permanent spirit to it, up to 24 times, then it gets 35% cooldown reduction.
  - Icicle Drop (spirit, active): Drop an icicle up to 40m away: 175 spirit damage, a 40% slow and a 1.5s immobilize in the center. Leaves slippery ice.
  - Santa's Workshop (spirit, passive): Using an active item gives you 20 to 50 spirit for 10s, more for higher tiers. Active items also cool down 25% faster.
  - Six Geese A-Laying (spirit, active): Carry an egg per teammate that fills with 100 souls a minute. Hatch them to pay everyone, plus a permanent buff per 80 souls. Until then you deal 12% less damage and honk loudly. [Not in Street Brawl]
  - Wish You Were Here (spirit, passive): Spirit damage from beyond 18m deals 15% more and slows movement and fire rate by 35% for 3s.
Tier 3 (from 21 min):
  - Naughty List (weapon, passive): Enemies who kill you or a nearby ally are listed for 180s. You deal +80% weapon damage to them, see them through walls nearby, and get 600 souls when they die. [Not in Street Brawl]
  - New Year's Countdown (weapon, passive): A headshot starts a countdown from 10. Each hit from your team deals 2% max health. At zero it stuns for 1.5s and deals 10% max health in an area.
  - Nutcracker (weapon, passive): Pick an ability. It scales with weapon damage instead of spirit, and each enemy it hits also takes a shot from your gun.
  - Scrooge's Ledger (weapon, passive): Bullets slowly build debt. When full, the enemy loses 10% bullet resist and you take 15% of the souls they earn for 240s. [Not in Street Brawl]
  - Secret Santa (weapon, passive): The richest enemy must buy a Tier 3 item you choose before anything else, and you get it. Until then you deal +30% weapon damage to them. They get a random Tier 3 item back. [Not in Street Brawl. Losing team only]
  - Two Turtle Doves (weapon, passive): Replaces your zoom and alt-fire with slower, stronger shots that release two seeking doves. Each deals 40% weapon damage and slows by 25%.
  - Christmas Miracle (vitality, passive): When you would die, you can't die for 2s, heal 15% of max health and reset one random ability. 90s cooldown.
  - Home for Christmas (vitality, active): Stand still to teleport to base. Damage from enemy heroes restarts the channel. Also +30% zipline speed. [Not in Street Brawl]
  - Jolly Old Elf (vitality, passive): Every 6s the most injured ally within 25m heals for 6% of your max health. Also +300 health.
  - Santa's Sleigh (vitality, active): A sleigh runs 140m forward, picking up you and any allies it touches and giving each a 500 barrier. Dash to jump off.
  - Snow Angel (vitality, passive): When you die, allies within 30m of the spot get 100 health regen for 16s. You also respawn 15% faster.
  - Static Sweater (vitality, passive): An enemy hero who deals 350 bullet damage to you within 2.5s takes 200 spirit damage and is disarmed for 2.5s.
  - Warm Mittens (vitality, passive): Melee an ally to give them a 400 barrier and +20% fire rate for 12s and to free them from slows. Heavy melee gives 50% more.
  - Christmas Snare (spirit, active): Tangles the first enemy hero hit, and a second one nearby, for 3.5s: 150 spirit damage, a 7m leash and no movement abilities.
  - North Wind (spirit, active): Blow a 30m wind cone for 12s. Moving against it is 60% slower, moving with it 40% faster, for both teams. 50% of enemy bullets in it are blown away. [One per team]
  - Not A Snowman (spirit, active): Hide in one of three snowmen for up to 15s, gaining 8 spirit and 3% spirit resist per second. You keep them for 10s after you come out.
  - Rolling Snowball (spirit, active): Roll a growing snowball up to 100m: 100 to 300 spirit damage, a knock-up and a 40% slow.
  - Stroke of Midnight (spirit, passive): Every 5 minutes on the match clock, all your ability and item cooldowns reset and you heal 25% of max health.
  - White Elephant (spirit, active): Take an enemy hero's most expensive active item, ready to use, for 35s. Both items go back afterwards or when you die. [Not in Street Brawl. One per team]
Tier 4 (from 28 min):
  - Candy Cane Hook (weapon, active): Grapple to terrain or an enemy hero up to 45m away, dealing heavy melee damage on the way. A hooked hero can't move until you arrive.
  - Deep Freeze Rounds (weapon, passive): Bullets build frost that freezes an enemy hero for 1s, then slows by 30%. Also +25% weapon damage and +15% fire rate.
  - Ghost of Christmas Yet To Come (weapon, active): Marks 3 of the map's 4 quarters for one enemy hero. If they stand in a marked quarter after 120s, they die. In marked quarters they can't heal and have -20% bullet resist. [Not in Street Brawl]
  - Popgun (weapon, active): A close-range blast for 250% weapon damage that knocks enemies back. Fire at your feet or in the air to launch yourself. 4s cooldown.
  - To All A Good Night (weapon, active): Every hero within 30m, friend or foe, gets +60% fire rate and +5 m/s move speed for 7s. Then all of them sleep for 3s.
  - Christmas Truce (vitality, active): For 5s nobody on the map can deal or take damage, and every hero is Unstoppable.
  - Eight Maids a-Milking (vitality, passive): Healing past full health becomes a barrier of up to 60% of your max health. Also 30% bullet and spirit lifesteal.
  - Ghost of Christmas Past (vitality, active): Go back to where you were 4s ago, with the health and stamina you had then. Removes debuffs gained since.
  - Long Winter's Nap (vitality, active): Sleep for 3s taking 65% less damage, then wake up healed for 40% of max health with full stamina. Also +450 health.
  - Mistletoe (vitality, active): Link with an ally for 13s: each of you heals when the other does. If one would die while close, you both survive at 20% health instead.
  - Santa's Suit (vitality, active): 4s of immunity to spirit damage and 80% resistance to knockbacks and pulls, but much heavier gravity. Also +375 health.
  - Ugly Sweater (vitality, active): For 2.4s enemy heroes within 15m are forced to look at you and shoot. You get +65% bullet and spirit resist but can only walk slowly. Also +500 health.
  - Ghost of Christmas Present (spirit, passive): Pick a non-ultimate ability. When you cast it, a ghost casts it again 1.5s later with 40% more range. 22s cooldown.
  - Krampusnacht (spirit, active): Enemies within 11m flee for 1.4s and lose 20% bullet and spirit resist for 7s. You steal half the healing they receive meanwhile.
  - Letter to Santa (spirit, passive): Choose any Legendary (Tier 4) item. It replaces the letter 6 minutes later. [Not in Street Brawl]
  - Second Helpings (spirit, passive): Get two takedowns within 20s to shorten your ultimate's cooldown, heal 40% of max health and gain 15 permanent spirit.
  - Shake The Globe (spirit, active): Tosses every hero on the map into the air. Enemies land for 200 spirit damage and a 40% slow. Allies heal 30% of max health and speed up. [One per team]
  - Star of Wonder (spirit, active): A pillar of light follows an enemy hero for 10s, dealing 100 spirit damage per second. If they die, it moves to the next one nearby.

If there is an event:

- Judge what players face while it is live, in the modes it names. Being temporary does not make it small.
- Say once that it is temporary. Its items are random offers, so never call them permanent or part of a core build.
- Name an item only for what its text says, and only from the time its tier opens. A penalty number applies only to the stat it names.

## Heroes to analyze in this call

Infernus, Seven, Vindicta, Lady Geist, Abrams, Wraith, McGinnis, Paradox, Dynamo, Kelvin, Haze, Holliday

## What to do

Produce an entry for **each hero listed above, and only those heroes**. For each hero combine:

- direct changes (kit, stats, talents) and their magnitude relative to how the hero is actually played (a nerf to an ability nobody maxes is minor);
- indirect effects from the item analysis (core items buffed/nerfed, build paths changed) and from the systems analysis (archetype up/down, tempo shift);
- the prior state: tier, trend, win rate. Read win rate against the rest of the snapshot, not a fixed bar: a hero near the top of the measured spread absorbing a moderate nerf is likely still strong; one near the bottom taking the same nerf drops out. A tier marked `?` or a wide interval is a weak prior, so lean on the kit and build reasoning instead.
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

- The first Broker, a limited-time feature of City Never Sleeps, is gone. Never mention its
  30-minute spawn or its shop as a current mechanic. Corrupted items came from it and no
  longer exist, so never suggest them. See 2026-12-23 for the Broker's holiday return.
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

## 2026-12-23

- The Broker came back on 2026-12-22 for a holiday event, in Standard, Ranked and Brawl. He
  offers free holiday items at 7, 14, 21 and 28 minutes. Valve expects it to end around
  Christmas, with a possible weekend encore. While the event runs, treat it as live. Once a
  patch or the knowledge base says it ended, treat the Broker as gone again.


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
