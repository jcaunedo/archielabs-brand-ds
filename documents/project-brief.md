<!--
Created: Dec 02, 2026
Created by: Julio Caunedo
Last updated: Dec 02, 2026
Latest update: Aligned with PRD.md, now the full specification: the repository question is settled (repurposed as the system's source), the plan follows the PRD's roadmap, and the MVP templates are PowerPoint and Word. Earlier today: settled formats: the requester picks the format for each deliverable, presentations use the standard 16:9 size of PowerPoint and Google Slides as the system's default format, documents use portrait US Letter, and PDF is the main way deliverables are shared. Allowed client information with AI agents for now, until the company sets a written policy. Named Albert Santalo as the owner of the approved statement-of-work clauses. Why: one set of layouts then works in every tool, and a PDF looks the same wherever it's opened.
Recent updates: Created the brief: the system's purpose, principles, contents, deliverable types, how a deliverable gets made, what agents may do, the plan and the open decisions.
Scope: the whole project: what the Archie Labs Brand & Communications System is, who it serves, what it contains, how people and AI agents use it, and the plan to build it.
Purpose: give leadership, the team and the AI agents that work with them one agreed definition of the project before anything is built, so its scope and direction aren't reopened with each deliverable.
-->

# Archie Labs Brand & Communications System

**Project brief.** Draft for review. A summary for leadership: the full specification is [PRD.md](../PRD.md), and where the two differ, the PRD wins.

## In short

Archie Labs needs a design system for the work it hands to clients and to the company: presentations, proposals, reports and documents. We're not building a traditional UI design system (a component library for screens). We're building an **AI-ready brand and communications system**: one source of truth for how Archie Labs looks, sounds and structures its work, written so that both people and AI agents can use it.

The goal isn't a folder of templates. The goal is that anyone at Archie Labs can ask for a presentation, proposal, report or document, and get a deliverable that follows our design standards automatically, whether a person or an AI agent makes it. Templates are one output of the system, not the system itself.

## Why

Archie Labs is Archie's professional services arm: custom builds and consulting. Clients and prospects judge much of that work through its deliverables, long before they see any software. A proposal, a status report and a findings deck should all read as the same company.

Without a shared system, each deliverable's look, structure and quality depend on who made it and how much time they had. Templates alone don't fix that: they set the colors and fonts, but not what a proposal must contain, how a finding is written, or when a chart beats a table. More and more first drafts will come from AI agents, and an agent follows only the standards it can read. Standards that live in a designer's head, or in a PDF of brand guidelines, don't reach it.

ℹ️ The approach mirrors Archie's own: clarity before code. Archie writes a blueprint before it generates an app; this system defines a deliverable's structure and message before anyone designs a slide.

## What it is, and what it isn't

| | A traditional UI design system | This system |
| --- | --- | --- |
| Produces | App screens and websites | Presentations, proposals, reports, documents |
| Used by | Designers and developers | Everyone at Archie Labs, and AI agents |
| Building blocks | Buttons, inputs, cards | Slide layouts, document sections, tables, charts, diagrams |
| Rules cover | How the interface looks and behaves | How we look, sound, structure an argument and present evidence |
| Delivered as | Code components | Rules agents read, templates people use, and a reference both browse |

## Principles

1. **One source of truth.** Every color, font, layout and rule is defined once. Templates, guides and agent instructions are generated from it or point to it, never copied by hand.
2. **Written for machines and people.** Rules are explicit (always, never, when) and give their reason, with examples and counterexamples. "Make it feel premium" isn't a rule an agent can follow.
3. **Structure before styling.** Every deliverable starts as an outline: who it's for, what it must achieve, the key messages, the inputs it needs. The requester approves the outline before slides or pages are produced.
4. **Facts come from people.** The system shapes how we say things. Names, numbers, prices, dates and commitments always come from the requester or from our records, never from an agent's guess.
5. **On brand by default.** The easy path is the correct one. Making an off-brand deliverable should take more effort than making a correct one.
6. **A person signs off.** Nothing leaves Archie Labs without a person reviewing it. The system speeds up the work; it doesn't replace judgment.

## Who it's for

- **People who request and write deliverables:** consultants, delivery and project leads, business development and leadership. They don't need design skills to get a correct result.
- **AI agents** that draft deliverables with them, mainly Claude in the Archie team workspace and Claude Code.
- **The readers of those deliverables:** clients, prospects, partners and Archie leadership. The system serves them in the end: clear, credible, consistent work.
- **The designer who maintains the system,** who decides what changes and keeps every output in step.

## What's inside

1. **Brand foundations.** Logo and its uses, color, typography, imagery and icons, grids and spacing, and a chart palette. The values are kept as design tokens in one machine-readable file, which every output is generated from.
2. **Voice and content.** How Archie Labs sounds, with the tone for each audience (clients, prospects, internal). Naming rules: Archie, Archie Core and Archie Labs are three different things and are never used interchangeably. How we write about competitors: accurately and fairly, about the approach, never sneering at the company. Writing rules for headlines, findings, recommendations and numbers.
3. **Building blocks.** The parts every deliverable is made from: slide layouts (title, agenda, section, key message, comparison, data, timeline, team, pricing, closing) and document sections (cover, executive summary, scope, timeline, pricing table, assumptions, sign-off). Plus tables, charts and diagrams. Each one says when to use it, what it holds, how much content fits, and shows a good and a bad example.
4. **Deliverable recipes.** One per type of deliverable: its purpose and audience, the inputs it needs, its sections in order, which are required and which optional, its length, and the building blocks it uses.
5. **Agent instructions and a quality check.** How an agent takes a request, asks for missing inputs, proposes the outline and produces the deliverable. Then a checklist the agent runs on its own work, and a person can run too: brand, structure, names, facts.
6. **Ready-to-use templates.** Presentation and document templates generated from the foundations, for people who work by hand in their usual tools.

## Deliverables it covers

A starting list, to confirm against what the team actually produces (see "Plan", phase 1).

| Deliverable | What it's for | Read by | Format |
| --- | --- | --- | --- |
| Proposal | Win a project: the problem, our approach, scope, timeline, price | Prospect decision-makers | Deck or document |
| Capabilities deck | Introduce Archie Labs and what we do | Prospects, partners | Deck |
| Statement of work | Agree scope, deliverables, terms and price | Client stakeholders, procurement | Document |
| Discovery or findings report | Present what we learned and what we recommend | Client stakeholders | Document, with a summary deck |
| Solution design document | Describe what we'll build and how | Client technical teams | Document |
| Status report | Keep a project's progress, risks and next steps visible | Client project leads | Short document or deck |
| Workshop or meeting deck | Run a session with a client | Client teams | Deck |
| Case study | Show results from past work | Prospects, marketing | Document or one-pager |
| Internal memo or report | Inform or ask for a decision inside the company | Archie Labs and Archie leadership | Document |

## Formats

✅ **Resolved:** the requester chooses the format for each deliverable. The system supports them all from one set of foundations and building blocks:

- **Presentations:** PowerPoint, Google Slides, or Claude's Slides.
- **Documents:** Word, Google Docs, or Claude's Docs.
- **PDF:** the main way a deliverable is shared. Any of the formats above can export to it.

ℹ️ The MVP produces PowerPoint and Word files, which open in Google Slides and Google Docs too. Native Google files and Claude's Slides and Docs come later ([PRD.md](../PRD.md), "Future capabilities").

**Presentations use the standard 16:9 widescreen size** that PowerPoint and Google Slides both start with. Slide layouts are designed once for 16:9, so a deck looks the same whichever tool made it, and moving it from one tool to another doesn't reflow the slides. No other slide size is supported. 16:9 is the modern standard for presentations and the system's default format.

✅ **Resolved:** **documents use portrait US Letter.** Proposals, statements of work, reports and every other document are laid out for Letter in Word and Google Docs, so they print and read like a normal document. A4 isn't supported.

**Every deliverable is designed to work as a PDF,** because that's how most of them are read:

- Nothing relies on animations, transitions or video. Everything that carries meaning is visible on the page.
- Content never lives only in speaker notes. A reader of the PDF must get the full message.
- Fonts are embedded, so the PDF looks the same on any machine.
- Links and the table of contents still work in the PDF.

## How a deliverable gets made

1. **Ask.** Someone asks for a deliverable in plain words: "a proposal for a logistics client who needs a fleet-tracking app".
2. **Gather inputs.** The agent checks the deliverable's recipe and asks for anything required that's missing: the client, the problem, scope, budget, dates, the team.
3. **Agree the outline.** The agent proposes the structure and key message of each section, marking which content comes from the inputs and which it drafted. The requester edits and approves it.
4. **Produce.** The agent builds the deliverable from the building blocks, in the format the requester chose, and exports it to PDF when asked ("Formats").
5. **Check.** The agent runs the quality check and fixes what fails. Anything it couldn't confirm is left as a visible placeholder, never filled with a guess.
6. **Review and send.** The requester reviews the deliverable, asks for changes and sends it. The agent never sends anything outside the company.

People who work by hand follow the same path with the templates and recipes, and can run the same quality check.

## What AI agents may and may not do

Agents may draft, structure, rewrite, summarize and design within the system. They:

- Always ask for a missing required input, or leave a visible placeholder.
- Always show the outline for approval before producing a full deliverable.
- Only use the colors, fonts, logos and layouts the system defines.
- Never invent client names, results, metrics, quotes, prices, dates, team members or commitments.
- Never write contract or legal terms. A statement of work uses only approved clause text, word for word.

✅ **Resolved:** Albert Santalo provides and keeps the approved clauses for statements of work. A new clause, or a change to one, needs Albert's approval before any deliverable uses it. When a statement of work needs a term no approved clause covers, the agent leaves a visible placeholder and says the clause needs Albert's approval.
- Never send, share or publish a deliverable outside Archie Labs.

✅ **Resolved:** client information may be used with AI agents to make deliverables, for now. It's an interim rule: it holds until the company sets a written policy on client information and AI tools, and this brief changes to follow that policy.

Whatever that policy says, the system itself never stores client content: no client names, data or documents in its rules, recipes, templates or examples. Its examples use made-up data. Client information goes into a deliverable, never into the system.

## Where it lives

- **Source:** this repository. Tokens, rules, recipes and agent instructions are versioned here, so every change is reviewed and traceable.

  ✅ **Resolved:** the repository, which started from a React component library template, is repurposed as the system's source. The web tooling is removed, since no web or interactive deliverables are in scope. How it's organized is in [ARCHITECTURE.md](../ARCHITECTURE.md).

- **Reference:** a browsable brand site for people, generated from the source. Claude's Design System artifact type is a candidate: it's a reference agents read, and Claude's Slides and Design types build on it directly.
- **Agents:** the system's instructions installed where the team already works with Claude, so anyone can ask for a deliverable without opening this repository.
- **Templates:** a PowerPoint master and a Word template, built from the same tokens. They open in Google Slides and Google Docs too; native Google templates come later.

## Plan

1. **Specifications and setup.** The PRD, the core documentation, and the repository set up for its purpose.
2. **Brand foundations.** The existing brand assets gathered and approved, then written as tokens and guidelines.
3. **Technology check.** The candidate generation tools tested against the requirements before one is chosen.
4. **Presentations.** The specification, a master template, an approved example, the skill that makes decks, and its checks.
5. **Documents.** The same for Word.
6. **Review and rollout.** The brand-review skill, distribution to the team, and onboarding, tested with people who aren't designers.
7. **After the MVP.** Recipes for each deliverable type (proposal, statement of work, report…), then more formats as the need shows.

## How we'll know it works

- A non-designer makes a deliverable of each supported type without design help, and it passes the quality check.
- Deliverables made through the system come back from review without brand or structure corrections.
- Changing a token once, such as a brand color, updates every template and output the next time they're generated, with no edits by hand.
- The same deck built in PowerPoint and in Google Slides exports to PDFs that match: same layout, fonts, colors and page breaks.
- An agent asked for a deliverable with missing inputs asks for them instead of inventing them.
- The quality check catches an off-brand deliverable: a wrong font, an off-palette color, a missing required section, a misnamed product.

⚠️ **Decision needed:** whether to track numbers (time from request to first draft, share of deliverables made through the system) and what targets to set. None are set yet.

## Decisions needed

- 🙋 **Archie Labs and the Archie brand.** Does Archie Labs have its own visual identity, or use Archie's with a Labs endorsement? Which brand assets exist today, and where?
- 🙋 **Where agents run.** Claude in the Archie team workspace, Claude Code, or both? Recommended: the team workspace for everyone, Claude Code for maintaining the system.
- 🙋 **First examples.** What are the approved presentation and document examples about? Recommended: a capabilities deck and a client proposal, since they win the work.
- 🙋 **Ownership.** Who approves changes to the brand and to the rules, and who signs off each deliverable type?

## Out of scope

- The Archie product's own interface and its design system.
- The archie.com and archielabs.com websites, campaigns, social media and ads. The foundations can feed them later; this project is built for deliverables.
- Brand materials for Archie and Archie Core, unless the brand decision above says they share foundations.
- Storing, tracking or managing deliverables once they're made.
- Replacing a person's review before anything goes to a client.
