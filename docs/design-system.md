# Night Edition design system

PatchWhisperer reads like the late edition of a 1920s city paper printed for
Deadlock players. Every patch is a front page. The site keeps its dark ink ground,
its newsprint cream text and its brass accent. What it adds is print-shop texture:
grain, halftone dots, rubber-stamp badges, and a condensed headline face.

The Doop canvas "PatchWhisperer — Night Edition" holds the style tile and the
reference screens.

## Mood

A newsroom at night. Ink-black paper, cream newsprint, a brass desk lamp, a red
editor's stamp, verdigris on the building's copper trim. Every color comes from
one of those objects.

## Palette

| Token | Value | Object | Role |
|---|---|---|---|
| `--ground` | `#0c0b0a` | ink-soaked paper | page background |
| `--surface` | `#16140f` | the desk blotter | cards, panels |
| `--surface-2` | `#201d17` | worn leather | raised controls, hover |
| `--line` | `rgba(241,236,226,.10)` | pencil rule | hairlines |
| `--line-strong` | `rgba(241,236,226,.20)` | | stronger rules, idle rings |
| `--text` | `#f1ece2` | newsprint | body text |
| `--muted` | `#9a9486` | faded newsprint | secondary text |
| `--accent` | `#dcb878` | brass lamp | links, kickers, S tier |
| `--keep` / buff | `#3ddc97` | verdigris | buffs, "keep playing" |
| `--watch` | `#f5a524` | lamp flame | watch |
| `--bench` / nerf | `#f25c54` | editor's stamp | nerfs, "bench" |

Tier colors (solid stamp fills, ink-colored letter on top):

| Tier | Fill |
|---|---|
| S | `#e8c170` brass |
| A | `#49d6a0` verdigris |
| B | `#6fc3d8` steel |
| C | `#b9b1a1` bone |
| D | `#f06a5f` stamp red |

Each tier row also gets a faint wash of its color (about 7% alpha) fading
left to right across the row panel.

## Type

- **Display**: Big Shoulders Display, 800 and 900. Uppercase for section
  heads, kickers, tier letters, stamps, rank numerals and the wordmark. Tracking
  +0.02em at large sizes, +0.08em at 11 to 13px.
- **Headline**: Newsreader, 600 and 700 (optical size on). Sentence case.
  Used only for the long patch headline on the lede and archive cards, because
  those headlines run 20 to 30 words and need to read as a sentence.
- **Body**: the existing system stack. 15px, line-height 1.5.

Fonts are self-hosted as woff2 under `static/fonts/` with `font-display: swap`.

Scale: H1 headline `clamp(30px, 4.6vw, 52px)` / 1.08, section head
`clamp(26px, 3vw, 34px)` display uppercase, card title 17px body bold, kicker
12px display uppercase tracked.

## Texture

- **Grain**: a fixed `body::before` layer with an inline SVG `feTurbulence`
  noise at about 5% opacity, `pointer-events: none`. Never on top of text
  contrast-critical areas at more than 6%.
- **Halftone**: a `radial-gradient` dot pattern (1.2px dots on a 6px grid,
  brass at 12 to 18% alpha) masked to fade out. Used behind the lede and in the
  top-right corner of featured cards. Not on every card.
- **Glow**: one soft brass radial glow behind the lede, nothing else glows.
- **Torn rule**: section dividers are a 10px tall jagged edge (an SVG mask on
  a `--line-strong` strip) instead of a flat 1px border, for major sections only.

## Components

- **Stamp** (`.stamp`): uppercase display text in a solid or outlined box,
  rotated -2deg, with slightly uneven corners via `clip-path: polygon(...)`.
  Variants: tier (S to D), buff, nerf, rework, patch kind (major, minor, hotfix,
  ranked season, hero release).
- **Kicker**: brass display caps with a short brass rule before it.
- **Cast strip**: overlapping round portraits (36 to 44px, -10px overlap, 2px
  ground-colored ring) of the heroes a patch touched, with a +N chip at the end.
- **Card**: `--surface`, 14px radius, inset 1px `--line`, hover lifts 2px and
  brightens the inset line. Effect cards carry a 3px top edge in buff/nerf color
  instead of the old left border.
- **Rank numeral**: big outlined display number (stroke 1px `--line-strong`,
  no fill) in the card's top-right corner.

## Motion

- Cards and tier rows fade up 8px on first paint with a 40ms stagger, capped at
  10 items, 320ms `--ease-out`. Disabled under `prefers-reduced-motion`.
- Hover: 2px lift and inset line brightening, 160ms. Press: scale .98.
- Nothing loops. Nothing animates on scroll.

## Rules

- One accent. Brass carries links, kickers and S tier. Buff green and nerf red
  are semantic, never decorative.
- Texture supports, it never competes. If a screenshot reads as "grunge", turn
  the grain down.
- Keep everything usable at 375px: no horizontal page scroll, 16px gutters.
- Do not copy deadlockmeta.com's art, torn-paper images or layout. The
  reference is energy, not assets.
