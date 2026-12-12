<!--
Created: Nov 09, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: "Maintenance" adds a step: after a publish that adds or changes a slide, a SPEC.md rule or a token, run the design system agent check, and update its questions when the change touches what they cover.
Recent updates: On Dec 10, "Files and folders" came to name the slide parts and references without the `archielabs-` prefix, and "Figma sources" was added: a rule designed in Figma links to its page and node. On Dec 02, with no approval step, brand standards came to change without approval.
Scope: how this repository's work is named, organized, measured, branched, committed, versioned and traced, and how its specs are written.
Purpose: keep the team's workflow and writing rules in the repository, so they're the same for every person, machine and AI agent.
-->

# Conventions

How we name, organize, measure, version and trace work in this repository, and how specs are written. These rules add to [CLAUDE.md](CLAUDE.md); where the two overlap, CLAUDE.md wins.

## Files and folders

- **Names:** lowercase kebab-case for folders and files (`voice-and-tone.md`, `data-visualization.md`). The exceptions are the root docs and each format's `SPEC.md`, which are uppercase so they stand out.
- **A folder only with a job.** Create a folder when its first real content arrives, and give it a defined responsibility in [ARCHITECTURE.md](ARCHITECTURE.md). No empty placeholder folders.
- **One home per thing.** A value lives in `foundations/`, a rule that needs judgment in `guidelines/`, a format rule in its `SPEC.md`. Elsewhere, refer to it by its name or link to it.
- **Assets:** `archielabs-<element>-<variant>.<ext>`, for example `archielabs-logo-white-red.svg`. The variant is the component's or style's name in Figma, in lowercase with hyphens: `Archie Labs Logo - (White, Red)` is `archielabs-logo-white-red`, and `gradient/mesh/1` is `archielabs-gradient-mesh-1`. The default variant has none (`archielabs-logo.svg`), and the mark is its own element (`Archie Labs Mark` is `archielabs-mark.png`). Keep the source file and the formats Office needs (SVG and PNG). Files in `assets/slide-parts/` and `assets/slide-references/` keep the names the design system and SPEC.md use for them (`divider-number-01.svg`, `content-leader.png`), without the prefix: they are parts and images of slides, not brand assets to hand out.
- **Token names** come from Figma's names, with `/` and spaces turned into `-` and the group's prefix dropped: `color/denim/600` is `denim-600`, `colors/tone/brand/brand` is `brand`, `colors/tone/brand/on-brand` is `on-brand`, `spacing/0_5` is `space-0_5`, `radius/full` is `radius-full`, `font-size/xs` is `size-xs`, `line-height/xs` is `leading-xs`, `font-weight/bold` is `weight-bold`, the text style `xs/xs -medium` is `text-xs-medium`, the paint style `gradient/spectrum/logo` is `gradient-spectrum-logo`, and `gradient/neutral/dark top-bottom` is `gradient-neutral-dark-top-bottom`. A renamed token breaks the decks that use it, so it's a major change ("Versioning").

## Units

✅ **Resolved:** tokens use the Archie Labs Design System's format and units ([PRD.md](PRD.md), "Design requirements").

- **Lengths:** pixels (px), on Claude Slides' 1920 × 1080 canvas: type sizes, line heights, spacing, radius, margins and grids. Figma slide frames are the same size, so values carry over as they are.
- **Every length carries its unit** in the token file (`"value": "16px"`).
- **Colors:** hex (`#RRGGBB`). A translucent color, as in a shadow, is `rgb(r g b / alpha)`.

## Formats

- **Markdown** for everything people and agents read: specs, guidelines, skills.
- **JSON in the design system's token format** for machine-readable brand values: `foundations/tokens.json`, in the shape the design system reads ([ARCHITECTURE.md](ARCHITECTURE.md), "Tokens").
- **Examples:** the deck's or doc's link, plus its PDF export, in the format module's `examples/` folder.

## Output

- **Generated deliverables go to `output/`,** which Git ignores. They're never committed, because they may hold client content.
- **Examples are committed** (link and PDF export), in their format module's `examples/` folder, and use made-up data only.
- **Generated file names:** `<yyyy-mm-dd>-<topic>-<type>.<ext>`, for example `2026-12-02-capabilities-presentation.pptx`.

## Branches

One branch per unit of work, named by type:

| Prefix    | For                                                                  |
| --------- | -------------------------------------------------------------------- |
| `feat/`   | A new slide pattern, recipe, skill, check or format                  |
| `fix/`    | A bug or a visual correction                                         |
| `design/` | A change to brand standards: foundations, guidelines, design language |
| `docs/`   | Specs, documentation, conventions                                    |
| `chore/`  | Tooling, scripts, repository housekeeping                            |

## Commits

Format: `type(scope): summary [ID…]`

- `type` is one of the branch prefixes above (`feat`, `fix`, `design`, `docs`, `chore`), plus `ci` for CI config.
- `scope` is the area touched: a format (`presentations`, `documents`, `pdf`), `foundations`, `guidelines`, a skill (`brand-review`), `validation`, `prd`, `repo`…
- `[ID…]` cites the ticket IDs the change serves (see "IDs"). Leave it out when there are none.

Examples:

- `design(foundations): add the color palette`
- `feat(presentations): add the comparison layout`
- `docs(prd): settle the MVP channels`

## IDs

⚠️ **Not set:** where the project tracks its work (Jira, Linear…), and the ID prefixes it uses. Specs here don't mint their own IDs until this is set.

## Versioning

The system has one version, in SemVer, recorded in [CHANGELOG.md](CHANGELOG.md):

- **Patch:** a fix that doesn't change a standard: a slide pattern bug, a broken check, a typo in a guideline.
- **Minor:** something new that doesn't break what exists: a slide pattern, a recipe, a skill, a token, a format, a content type.
- **Major:** a change that breaks existing deliverables or packages: a token or layout renamed or removed, a changed slide or page size, a changed brand standard.

Below 1.0.0, any change may still break. 1.0.0 is the first release with the foundations and the MVP complete ([PRD.md](PRD.md), "MVP scope").

## Releases and tags

- **Changelog first.** Every change to a standard, the design system, a skill or a check adds a line under "Unreleased" in [CHANGELOG.md](CHANGELOG.md), in the same change.
- **A release** moves "Unreleased" under a new version heading with the date, commits it, and tags it `vX.Y.Z`.
- **Packages and the published design system** carry the version they were built from.

## Maintenance

- **Brand standards change in Figma** and are synced here, recorded in [CHANGELOG.md](CHANGELOG.md). They need no approval ([PRD.md](PRD.md), "Governance and ownership").
- **After a foundations change,** republish the Archie Labs Design System, run the checks on the examples, and rebuild the packages.
- **After a publish that adds or changes a slide, a SPEC.md rule or a token,** run the design system agent check ([validation/design-system-agent/README.md](validation/design-system-agent/README.md)), and update its questions when the change touches what they cover.
- **A decision someone might reopen** gets an entry in [DECISIONS.md](DECISIONS.md).

## Spec writing

Conventions for [PRD.md](PRD.md), each format's `SPEC.md` and the other docs with a creation header. When a change settles a decision, CLAUDE.md → "Keeping the docs current" says which file to update.

### Status labels

Every inline prose note that flags a gap, risk, decision, confirmation or fix gets an emoji **plus a bold word label**, right after the emoji:

- ⚠️ for anything unresolved or needing attention: `**Gap:**`, `**Constraint:**`, `**Risk:**`, `**Decision needed:**`, `**Assumption:**`, `**Pending:**`, `**Accessibility:**`, `**Conflict:**`, or a more specific word that fits. Use `**Conflict:**` when new information contradicts a decision a spec already made; `**Gap:**` is for something never resolved; `**Pending:**` for a brand definition waiting on approved material.
- 🙋 for an open question: something nobody has answered yet. Each bullet in an "Open questions" list starts with it, and an open question written inline reads `🙋 **Open question:**`. It's a question for someone to answer, where ⚠️ flags a known problem.
- ✅ for anything resolved, decided or confirmed. The tag is always `✅ **Resolved:**`, and only that: no date, no who decided, no ID, no other word. The note follows the tag; its rationale and rules go in that text or in the spec's sections, never in the tag.
- ℹ️ for purely informative notes, with **no bold label**.

Lists where every line already starts with the same emoji don't need labels.

**Why:** specs must be scannable for status at a glance. The word names the status, so a reader doesn't rely on the icon alone and doesn't mistake framing text for an open risk.

### Figma sources

A rule designed in Figma links to it: the page it's on, and the component, component set or frame it comes from, as a `figma.com/design/<fileKey>/…?node-id=<id>` link. A format's SPEC.md also lists its Figma pages near the top. Link text names what the link opens (the component's or page's name), and a new or moved Figma node updates its link in the same change.

**Why:** the spec states the rule in token names; the link takes a reader, or Claude with the Figma tools, to the design it was read from, to check it or sync it again.

### Superseded decisions

When a new decision replaces an earlier one, don't delete the earlier one: strike it through, whether it's a ✅ note (tag and all) or the rule's old text, and write the new decision right after it with `✅ **Resolved:**`. The struck text shows what changed; what follows it is what holds now.

> ~~✅ **Resolved:** documents use A4.~~ ✅ **Resolved:** documents use portrait US Letter.

If that decision is replaced too, strike it as well and add the newest after it, so they read oldest to newest.

**Why:** the spec keeps track of the decisions that were replaced, next to the rule they changed, so an old decision isn't brought back by mistake.

### Creation header

New docs open with this comment block. Rewrite the update lines on every change, never append to them:

```html
<!--
Created: Dec 02, 2026
Created by: <name>
Last updated: Dec 02, 2026
Latest update: what changed, and what it improves. Why: the reason, when there is one.
Recent updates: a short paragraph on the most recent earlier updates. Left out until there is one.
Scope: one or two lines on what the file governs.
Purpose: one or two lines on why the file exists.
-->
```

A new doc has `Latest update: Created.` Several changes in a day share one "Latest update". When the next update comes, the latest moves into "Recent updates", and what's older drops out.
