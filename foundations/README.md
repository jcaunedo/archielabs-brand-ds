# Archie Labs

The brand foundations of Archie Labs, Archie's professional services arm (custom builds and consulting): its colors, type, spacing, radius, shadows and gradients as tokens, and its logo and image files. Archie Labs has its own brand, separate from Archie's.

> ⚠️ **Draft.** The tokens come from the brand being designed in Figma (`archielabs-brand.ds`) and wait for approval by both approvers. Don't use them as brand standards yet. Only the logo and image files are approved.

## Approved

- **Logo:** seven variants of the full logo and the mark. The full logo: the default (a dark gray wordmark with a red badge), white with a red badge, all white, all red, all black, and two with a gradient wordmark (with a red or a dark badge). The mark is the "A" on its own, in an angular gradient of the four main colors. SVG and PNG; the two gradient logos and the mark are PNG only, because SVG has no angular gradient.
- **Gradient images:** three mesh gradients, 1920 × 1080 PNG.

## Pending approval

- **Color:** four main colors, each with a 50–950 scale: cerulean #0F9EFE, denim #1866F7, amethyst #AD16DB and pomegranate #EE221B (working names). Gray and slate scales, white and black. The roles point to them: `brand` (denim), `accent` (amethyst), `emphasis` (cerulean), `highlight` (pomegranate), `neutral` (gray), `info` (cerulean), `destructive` (pomegranate), and `foreground` (text), `background` and `card` (surfaces). Each role has `-subtle`, `-muted`, `-defined`, `-prominent` and `-strong` steps (`info` and `destructive` have no `-defined`), and `on-<role>` for text on it.
- **Type:** Geist, and Geist Mono for code. 55 text styles: 11 sizes from 12 to 80 px (`xs` to `7xl`), each in five weights: normal 350, medium 450, semibold 550, bold 650 and black 900. Sizes `xs` to `xl` use the bodytext family and `2xl` to `7xl` the headline family; both are Geist.
- **Spacing** from 0 to 240 px, plus `space-full`. **Radius** from 0 to 32 px, plus `radius-full`.
- **Shadows:** seven, `shadow-2xs` to `shadow-2xl`. **Gradients:** 16, linear and conic.

## Contrast

- Cerulean (#0F9EFE) is about 2.9:1 on white, so `emphasis` and `info` are for fills and large shapes, not text or small icons. For text or icons in that color, use `emphasis-prominent` or `info-prominent` (cerulean-700).
- `on-emphasis` and `on-info` are white by decision, about 2.9:1 on cerulean. White on cerulean-700 is about 5.6:1.
- White on pomegranate (#EE221B) is about 4.3:1: `on-highlight` and `on-destructive` work for large or bold text, not small regular text.
- `background-strong` and `card-strong` are for fills and borders, not surfaces behind text.

## Open points

- The logo's red, #D8402F, isn't in the palettes (pomegranate is #EE221B), and three colors of the gradient wordmark aren't either: #7932E5, #E60034 and #EE4F4A.
- `highlight` and `destructive` share pomegranate, so a highlight and an error look the same. `info` shares cerulean with `emphasis`.
- There are no `success` or `warning` roles yet: they wait for green and amber palettes.
- `paragraph-gap-5xl` is 24 px, between 36 (`4xl`) and 64 (`6xl`).
- The weights 280, 350, 450, 550 and 650 need Geist loaded as a variable font.

## Where the values come from

`tokens.json` is synced from Figma's variables and styles, in the shape the Archie Labs Design System reads. The four main colors and every role are aliases (`"{denim}"`), as in Figma, so a palette change reaches every role that uses it. Figma's `danger` roles, a deprecated copy of `destructive`, are left out. A value changes in Figma first, then here, through a reviewed pull request.
