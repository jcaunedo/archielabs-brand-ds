# Icons

The brand's icons are Lucide's (lucide.dev/icons). This design system carries 60 of them, for what Archie Labs decks talk about: people and organizations, data and AI, security, money and results, time and process. The preview shows them by group; below is each one's markup, to copy into a slide.

## Putting an icon on a slide

1. **Pick it by meaning** from the list below, by its Lucide name. One icon per idea, and the same icon for the same idea across the deck.
2. **Copy its `<svg>` exactly** into the slide, where the reference slide has its icon slot (`.icon-slot`). Never redraw an icon or change its paths, and never use Claude Slides' own `<x-icon>`: its set isn't Lucide.
3. **Size it:** set `width` and `height` to the slot's size (36, 48, 72 or 96 px, as the reference has it). Keep `stroke-width="2"`: it's on Lucide's 24 px grid and grows with the icon, as Figma draws it (4 px at 48, 6 px at 72).
4. **Color it:** replace `currentColor` with the color token's hex value from `tokens.json` (`denim` is `#1866F7`). Claude Slides draws an inline `<svg>` as an image, so a CSS `color` or `var()` never reaches it, and `currentColor` doesn't follow the text. The color is the one the reference slide gives its icons: `denim` on light slides (slides 32 and 37); on a dark slide, the reference's light color, white when it shows none.
5. **Not in the list?** Keep the icon slot and say which Lucide icon the slide needs. Never write an icon's paths from memory.

## The icons

<!-- {{icons:markup}} -->
