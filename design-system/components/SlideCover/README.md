# SlideCover

The first slide of an Archie Labs deck, in five styles: Light (the default), Dark, Spectrum 1, Spectrum 2 and Spectrum 3.

Its rules are in `slides.md`, "Cover"; its source is the `Cover` component set on the Presentation Covers page of Figma's `archielabs-brand.ds`. Images of the five styles as designed: `assets/SlideReferences/cover-light.png`, `cover-dark.png`, `cover-spectrum-1.png` to `-3.png`.

## Using it in a Claude Slides deck

1. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS, and one `<section class="slide cover-…">` into the cover slide.
2. Each `<img>` names its file in `data-asset`: point its `src` at that file of this design system (`assets/Logos/archielabs-logo-gradient-black.png` on Light, `assets/Logos/archielabs-logo-white-red.png` on the others, and `assets/Gradients/archielabs-gradient-mesh-2.png` behind Spectrum 3).
3. Replace the bracketed text. The kicker says what the deck is; the title has two lines at most; "Prepared for" names the client. Never invent the client or the date: leave the placeholder.
4. One deck uses one cover style. The cover has no footer.

The gradients are written out in the CSS, each with its token's name: Claude Slides draws one plain `linear-gradient` per box. The notice's wording is as designed and still to be confirmed.
