# Creative Cut Instagram design system

Source of truth: `templates/base.css` + `templates/post.html.j2`. Change those and every post re-renders (`run_month.py build` detects the change by hash).

## Canvas
| Format | Size | Safe area |
|---|---|---|
| Carousel slide / static post | 1080×1350 (4:5) | 72px margins; top bar + foot bar on every slide |
| Story | 1080×1920 (9:16) | keep text out of top 250px and bottom 340px; sticker zone declared per story (`sticker.zone`), checked for collisions |

## Colour (from creativecut.in / CRM `globals.css`)
| Token | Hex | Use |
|---|---|---|
| ink | #0a0a0c | default dark background |
| paper | #f4f4f2 | light slides, alternating rhythm |
| lime | #c8f53c | highlighter only: `<em>` words, key numbers, CTA; never a large background except CTA chips |
| forest | #1d4228 | secondary dark theme (proof / client slides) |

## Type
| Role | Font | Size |
|---|---|---|
| Headline h1/h2/h3 | Bebas Neue (OFL) | 196 / 150 / 112px |
| Body | Satoshi 500 | 42px (list title 44, description 34) |
| Meta (kicker, bars, sources, tables, chips) | JetBrains Mono | ≥20px |
| Code | JetBrains Mono, ligatures off | ≥30px |
QA blocks any core text <30px or meta text <20px.

## Layouts
`cover`, `point`, `list`, `stat`, `quote`, `cta`; optional `visual` per slide: `timeline`, `layers`, `flow`, `code`, `chips`, `split` (before/after), `bars`, `table`, `card`. Content is vertically centred in `.main`; QA flags slides under 50% filled.

## Rules borrowed from references (see research/summary.md)
One idea per slide · big condensed headline + short body · lime as highlighter on black · before/after split with muted "before" · numbered steps · source line in the foot · alternate dark/light slides.

## Brand assets
`assets/brand/mark.png`, `lockup-ink.png` (from the CRM repo). Fonts in `assets/fonts/` (Bebas Neue OFL licence included; Satoshi from the repo's existing web fonts). No third-party imagery is used in posts.
