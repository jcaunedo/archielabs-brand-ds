# GradientStyles

The brand's 26 gradient styles, from the Styles page of Figma's `archielabs-brand.ds`: 23 CSS gradients, the `gradient` tokens, and three mesh gradients, which are images.

Each swatch shows its token, `gradient-<name>` (Figma's `gradient/<group>/<name>`, with `/` and spaces turned into `-`), and the mesh gradients show their files in `assets/Gradients/`.

## Using a gradient

1. **Take it from the token,** `var(--gradient-<name>)`, or its value in `tokens.json`. Never retype the colors or stops.
2. **Diagonals:** the tokens at 135deg, 225deg and 45deg are written with Figma's nominal angle. Figma draws them corner to corner of whatever they fill, so on a box that isn't square (a 16:9 slide, a bar), write the corner keyword in place of the angle and keep the colors and stops: `to bottom right` for 135deg, `to bottom left` for 225deg, `to top right` for 45deg. The swatches here are square, where the two are the same.
3. **Mesh gradients** are a shader in Figma, so they exist only as the three 1920 × 1080 images: use `assets/Gradients/archielabs-gradient-mesh-1.png` to `-3.png` as a background image.

Which gradients the slides use is in `slides.md` (covers, Thank you, footer, eyebrow, roadmap bars). Rules for choosing a gradient elsewhere are still to be defined.
