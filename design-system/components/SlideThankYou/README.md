# SlideThankYou

The last slide of an Archie Labs deck: the logo, "Thank you", the presenter's name and contact, and the website, centered, in three styles: Light (the default), Dark and Spectrum 1.

Its rules are in `slides.md`, "Thank you"; its source is the three "Thank you" frames on the Content page of Figma's `archielabs-brand.ds`. Images of the three styles as designed: `assets/SlideReferences/thank-you-light.png`, `thank-you-dark.png` and `thank-you-spectrum-1.png`.

## Using it in a Claude Slides deck

1. Copy the slide CSS from the preview, between "Slide CSS" and "end of slide CSS", into the deck's CSS, and one `<section class="slide ty-…">` into the last slide.
2. **Take the style of the deck's cover:** Light after a Light cover, Dark after Dark, Spectrum 1 after any Spectrum cover.
3. Each `<img>` names its file in `data-asset`: point its `src` at that file of this design system. The logo is `assets/Logos/archielabs-logo-gradient-black.png` on Light and `assets/Logos/archielabs-logo-white.png` on the others. The icons are `assets/SlideParts/icon-mail-<color>.svg` and `icon-smartphone-<color>.svg`: `foreground` on Light, `white` on the others.
4. **Replace the bracketed name, email and phone** with the presenter's. Never invent them or take someone else's: ask, or leave the placeholder. "Thank you" and "archielabs.com" stay as they are.
5. The slide has no footer.

The white logo's long shadow is a CSS `filter`, as designed in Figma; if Claude Slides drops it, the logo shows without it.
