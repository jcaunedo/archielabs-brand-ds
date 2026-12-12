# ContentDark

The content slide dark from edge to edge (`denim-950` or its gradient to `denim-900`, or `gradient-neutral-dark-1`, `amethyst-950`, `gray-800` and `gradient-spectrum-to-bottom-right`): the words on the left or above, a chart, diagram or quote on the right or below. Its preview rebuilds the ten reference slides of this kind, as HTML to start from.

Its rules are in `slides.md`, "Content slide layouts" and "Content slides: the reference set"; its source is the Content page of Figma's `archielabs-brand.ds`. The images of the slides as designed are in `assets/SlideReferences/`, named in each tile's caption.

## Using it in a Claude Slides deck

1. **Pick the slide by what it has to say,** from the captions: nested market sizes, a share of a whole as dots, a ratio of people, growth over time, a plan over time (roadmap), points and how two options compare (radar chart). If none fits, see ContentSplit and ContentLight.
2. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS once, and the chosen `<section class="slide dark">` into the slide.
3. **Replace every bracketed text and every 0 figure.** They're placeholders: never invent a figure, a label or a source, and leave the placeholder when it isn't given.
4. **Charts are SVG shapes, their labels HTML text placed over them,** as Claude Slides needs. Redraw the shapes from the real data: the dot field's share, the number of people of each color (13 a row; a person split in two halves shows a fraction), the line's points, the radar's values (each point's distance from the center over the 354 px radius). On the roadmap, place each workstream over the periods it spans (424 px a period) and keep one per row. Keep the colors, strokes and sizes as they are.
5. **The person pictogram** is the `Pictogram / Person` component from Figma, as an SVG path: copy it from the preview.
6. **Positions are Figma's,** in px on the 1920 × 1080 canvas; content stays 112 px from the edges. Icons are placeholders (`.icon-slot`): in a deck, each becomes a Lucide icon from the `Icons` component, at the slot's size.
7. The logo is `assets/Logos/archielabs-logo-white.png`. Dark slides have no footer yet.

The line chart's spectrum stroke is an SVG `linearGradient`. If Claude Slides draws the line flat, use `denim` instead.
