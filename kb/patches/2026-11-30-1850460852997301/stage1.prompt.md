# Task: systems analysis

Patch: Minor Update - 11-29-2026 (2026-11-30)

## Reader corrections (authoritative, overrides the knowledge base)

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


## Current meta thesis (knowledge base, written before this patch)

# Meta state
Last patch: Minor Update - 11-27-2026 (2026-11-28)

## Thesis
Games are won by whoever opens the fight: damage amps feed every damage type, base HP is 8% lower, and the anti-burst/anti-CC items sit on longer cooldowns. The jungle is a sustain grind, comeback gold is thin, and the six dedicated gun carries lost per-boon growth, so hybrid bruisers and burst casters convert leads. Two hero-only patches in a row leave that structure untouched; the only movement is that the S-tier resist-wall frontline (Baba) now also deals damage, and melee brawlers pay a new parry tax into Apollo.

## Economy and systems
- Comeback: non-hero comeback gold capped at 30%, tick souls to the two lowest-econ players, deficit-scaled secure up to 50% faster; comeback souls ~5% lower, first kill 125->175. Unstable Rift trailing max sits at a 20% deficit.
- Kill income: Soul Bag must be last-hit; Guardian +10%, Walker +5%, objective share 25%; Rejuvenator bounty splits evenly.
- Objective parries no longer reset parry cooldown — Guardian/Shrine dives are one-shot. Respawn 38s at 20m.
- Damage amps/penalties apply to weapon, melee and spirit damage including flat item and ability damage, stacking diminishingly.
- Health: base HP -8% into boons; per-boon bullet damage +5% except Haze, Holliday, Venator, Vindicta, Warden, Wraith.
- Anti-burst/anti-CC: Cheat Death 105s, Dispel Magic 52s.
- Movement: global slows -20%, air drag 0.5 — airborne exits slower, ground kiting stronger.
- Anti-heal: Healbane stacking trimmed (2 sources 54.7%, 4 sources 72%, decay 20% faster).
- Midboss 12500 +250/min HP, +30% damage, fire-rate reductions half as effective. Troopers hit heroes 10% harder; Healing Snacks 120s.

## Map
Lanes renamed; four districts plus off-lane corridors. All neutrals are one of nine Haunt types that group and chase — +30% ability damage, +5% bullet and +10% spirit resist, -5% bounty, so one-cycle clears cost real HP. Tough Crates (Heavy Melee only) drop 36+4.0/min, ~12% below the old rate until ~25 min. Orb drop 42m with 7% smaller ground pickup range. Barrel Mimics, Sinner's Sacrifice variants, Buff Containers rolling permanent Move Speed, Bullet/Spirit Resist (tiers 0.5/1/1.5%) and ability range. Steam Vents keep invisibility and +150% stamina regen. Hubs: Sunken Plaza (~5-8 min, stamina strip) and Bell Tower (8+, ~280 souls, one rope, three vaults, map-wide bell). Green lane holds a roof/tree above the bridge; Arch Mother's side owns Sunken Plaza plus the theater.

## Archetype standing
- Burst casters/assassins: up — amps hit flat ability and item damage while base HP fell and Cheat Death/Dispel Magic got worse (Celeste, Sinclair, Mina, Lady Geist).
- In-fight lifesteal bruisers: up — sustain shells pass the harder Haunt check (Warden, Drifter, Infernus).
- Heavy-melee frontline/tanks: up but taxed — Melee Resist counts boon bullet resist and heavy melee resolves while immobilized, yet Apollo's Riposte now procs on melee hits, so brawling into him costs. Baba is the outlier: Threadsap 12+0.26->18+0.3 on a 26s cooldown and Granny Long Legs spirit scaling 0.6->0.9 make her a damage source, not just a wall (Abrams, Mo & Krill, Billy, Baba).
- AoE one-cycle camp clearers: down — Haunts hit 30% harder with +10% spirit resist (Seven, McGinnis, Infernus).
- Dedicated healers: stable — Healing Nova 1.25 scaling and faster snacks offset the HP cut (Kelvin, Rem, Ivy).
- Max-range poke/gun carries: down — Sharpshooter falloff, Express Shot growth, orb range and the per-boon exclusion bite (Vindicta, Grey Talon, Paradox, Haze).
- Roamers/pick assassins: up — richer first blood, worse anti-burst on their targets (Holliday, Lash, Calico, Venator).
- Late scalers: down — comeback souls -5% and a faster tempo (Pocket, Mirage, Warden).
- Flyers: down — 8% base HP hurts low-HP flyers most (Deadman Danny, Vindicta, Grey Talon).

## Watchlist
- Apollo's win rate into Drifter, Abrams and Billy in week one — the clean test of whether the Riposte melee proc actually fires.
- Baba's win rate and pick rate off an already-top number: if she climbs, Threadsap 12->18 was too much.
- Whether melee bruisers start baiting Riposte before committing, or simply stop picking into Apollo.
- Whether Baba builders shift to cooldown/spirit (Compress Cooldown, Superior Cooldown, Rapid Recharge) now both abilities cycle faster.
- Dispel Magic purchase rate and win delta — if it holds ~85% on Wraith and Mina, the cooldown hit is cosmetic.
- Graves snapshot 57.5% WR still conflicts with the KB's 48.5% / 21% — recheck.

## Recent history
- Minor Update - 11-27-2026: hero-only — Baba's Threadsap ~50% stronger and Granny Long Legs scaling 0.6->0.9, Apollo's Riposte procs on melee hits on a 20s cooldown.
- Minor Update - 11-26-2026: damage amps apply to all damage types, base HP -8% into boons with six gun carries excluded from per-boon growth, Haunts 30% harder, Cheat Death and Dispel Magic cooldowns up.
- Minor Update - 11-04-2026: hero-kit cleanup only — Baba, Celeste and Deadman Danny trimmed, Rat King, Apollo and Mo & Krill fed, Healbane's stacking curve cut.
- Halloween 2026 + Gameplay Update (2026-10-30): comeback levers, Haunt bounty/growth and HP/damage +10%, Steam Vents add +150% stamina regen, ~30 item moves.
- Shh... This Won't Hurt a Bit (2026-10-20): off-lane corridors and hub fights priced in; Haunt behaviors, Barrel Mimics, Steam Vents, Healing Snacks, instant casts; Graves gun destroys Venator traps.

## Changes in the General / systems sections of this patch

General:
  - [neutral] Points required to unlock a hero for Ranked reduced from 35 to 30
  - [buff] Base gun damage increased by 4% (except for Haze, Holliday, Venator, Vindicta, Warden, Wraith, Vyper, Kelvin, Lady Geist, Abrams and Rat King)
  - [buff] Base health increased by 25
  - [nerf] Extra respawn time for players richer than the enemy team's average net worth now ramps from 0% to 20% richer (instead of 15% to 30%, reminder that this doesn't kick in until 10m and ramps up fully by 25m)
  - [buff] Objectives nearby bounty split share increased from 25% to 40% (for example a solo player killing a walker gets a bigger share of the bounty now)
  - [buff] Troopers now deal increased damage to objectives after 10m, ramping from +0% at 10m to +25% at 30m (does not apply to the Patron)
  - [buff] Haunts bounty growth per minute increased from 1.08% to 1.5% (~9.5% more souls per haunt when killed at 30 min)
  - [buff] Medium Haunts bounty increased from 71 to 85
  - [buff] Medium Haunts bounty respawn time reduced from 290s to 280s
  - [buff] Hard Haunts bounty respawn time reduced from 335s to 320s
  - [buff] Haunted Souls secure rate increased by 7%
Crates:
  - [buff] Crates: Respawn time reduced from 180s to 165s
Mid-Boss:
  - [neutral] Mid-Boss: Roar HP threshold and rejuv crystal drop timer now depend on the net worth lead of the team, ranging from -15% to +15% NW. When behind 15% the roar is at 10% and timer at 6s. When ahead 15% the roar is at 60% and timer at 9s. Still at 30% and 7.5s when teams are even.
  - [rework] Mid-Boss: The HUD health bar now has a marker showing the health at which your team will trigger the roar.
-- Note:
  - [neutral] -- Note: The different audio tracks authored are 6s, 6.5s, 7s, 8s and 9s. The timer and audio used is based on the closest value to one of those. The timer will always round to one of these values to suit the audio, keeping audio and the time it hits the ground in sync.

## Item and hero sections (for context only; do not analyze them here)

Items changed: (none)
Heroes changed: Apollo, Baba, Kelvin, Warden, Wraith

## Update summary

(n/a)

## Creator sources published after this patch (optional corroboration; the notes, KB and snapshot remain primary — if a source contradicts them, say so and keep your own read)

(none)

## What to do

Analyze only the systems-level changes. For each distinct system that moved (economy, comeback, objectives, respawn, movement, slows, parry/melee, reload, map/jungle/objectives, matchmaking), explain what changed and what it does to how the game is played. Then read the patch's tempo direction: does it reward early aggression and snowballing (toward tempo) or late scaling and comebacks (toward scaling)? Finally, map the effect onto hero archetypes.

For a major content update the input is prose, not number tweaks; still produce one `systems_changed` entry per system that moved and read tempo from how soul income and fight locations changed.

Archetype vocabulary (use these labels): gun carry, spirit carry, burst caster, tank/frontline, lane bully, late scaler, mobile assassin, support/healer, split pusher, initiator, poke/siege.

If there are no systems changes, return empty lists and a neutral tempo shift with why = "no systems changes".

## Output schema

{
  "systems_changed": [
    {"system": "string", "change_summary": "1-2 sentences", "driving_changes": ["raw change text", "..."], "magnitude": "minor|moderate|major", "effect_on_play": "1-2 sentences"}
  ],
  "tempo_shift": {"direction": "toward_tempo|toward_scaling|neutral", "confidence": 0.0, "why": "1-2 sentences"},
  "archetype_effects": [
    {"archetype": "string from vocabulary", "direction": "up|down|neutral", "magnitude": "minor|moderate|major", "why": "1 sentence naming the driver"}
  ],
  "intent_read": "1-3 sentences on what problem Valve appears to be solving"
}
