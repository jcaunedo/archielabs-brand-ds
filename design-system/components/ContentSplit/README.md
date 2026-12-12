# ContentSplit

The content slide made of two sides: a panel, full height, beside a white side. The panel is dark, except on the leader's profile. The most common layout in Archie Labs decks. Its preview rebuilds the eight reference slides of this kind, as HTML to start from.

Its rules are in `slides.md`, "Content slide layouts" and "Content slides: the reference set"; its source is the Content page of Figma's `archielabs-brand.ds`. The images of the slides as designed are in `assets/SlideReferences/`, named in each tile's caption.

## Using it in a Claude Slides deck

1. **Pick the slide by what it has to say,** from the captions: one figure and its reasons, two figures and an answer, two figures as bars, a statement and four reasons, questions for the audience (two versions), a leader's profile, a product or project and its screen. If none fits, see ContentDark and ContentLight.
2. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS once, and the chosen `<section class="slide">` into the slide.
3. **Replace every bracketed text and every 0 figure.** They're placeholders: never invent a figure, name or quote, and leave the placeholder when it isn't given. Keep each text within the lines its placeholder says.
4. **The panel:** `denim-950` by default, `amethyst-950` or `gradient-deep-denim` as in the references. Its width follows the content, from 806 to 1135 px; the leader's profile puts a 744 px light `gray-50` panel on the right, and the product screen a 1000 px `gradient-neutral-dark-top-bottom` panel.
5. **Positions are Figma's,** in px on the 1920 × 1080 canvas. Move a block only when its content needs it, and keep content 112 px from the edges.
6. **Icons, photos and screens are placeholders** (`.icon-slot`, "[Photo]", "[Product screenshot]"): an icon slot becomes a Lucide icon from the `Icons` component, at the slot's size, and a person's photo or a product's screenshot comes from the requester, as an `<img>` filling the device's screen.
7. The footer appears only where the reference has it (the bar comparison), and then the slide has no corner logo: the footer's logo is its only one (`slides.md`, "Footer"). Logos: `assets/Logos/archielabs-logo-white.png` on the dark panel, `archielabs-logo-gradient-red.png` on the leader's `gray-50` panel, `archielabs-logo-gradient-black.png` in the footer.
