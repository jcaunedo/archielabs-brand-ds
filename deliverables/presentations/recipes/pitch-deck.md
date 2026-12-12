<!--
Created: Dec 12, 2026
Created by: Julio Caunedo
Last updated: Dec 12, 2026
Latest update: Created, as a draft outline.
Scope: the pitch deck's recipe: its purpose and audience, the inputs to ask for, its sections in order and the reference slides each one uses, and the slides it needs that the reference set doesn't have.
Purpose: give Claude one structure for a pitch deck, so a deck isn't laid out from scratch each time, and show which slide designs are still missing for it.
-->

# Pitch deck

⚠️ **Pending:** this is a draft outline. Every section, its order and the slides it uses are proposals until the maintainer approves them. The rules it applies (never inventing content, the brand, the slide designs) are already set in [CLAUDE.md](../../../CLAUDE.md), [PRD.md](../../../PRD.md) and [SPEC.md](../SPEC.md), and this recipe only points to them.

ℹ️ Slide numbers are the reference set's, in [SPEC.md](../SPEC.md), "Content slides: the reference set". Where a section lists several, the first is the default and the others are its "another version".

## Purpose and audience

A pitch deck wins one client opportunity: the client's challenge, our approach, and why Archie Labs ([PRD.md](../../../PRD.md), "Content types"). Its readers are the client's decision-makers. It's made for one opportunity, where a capabilities deck is for any audience (⚠️ **Assumption:** in PRD.md's open questions).

It doesn't carry a price, a contract term or a statement of work: price belongs to the client proposal, and contract terms are never written by Claude.

## Inputs

Asked for before the outline. What isn't given becomes a visible placeholder, never a guess.

**Required:**

1. The client's name, and the opportunity in a sentence or two.
2. Who will read it: their roles, and whether it's presented in a meeting or sent.
3. The client's challenge as they described it (meeting notes, a brief, an RFP).
4. What we propose: the approach, and what we'd deliver.
5. The presenter, for the Thank you: name, role, email and phone.

**If available:**

6. Figures about the client or their market, each with its source.
7. A case study cleared for use with this client: what we did, and results that the past client approved sharing.
8. Quotes, only ones their author approved, word for word.
9. A rough timeline: phases and the dates the requester gives.
10. Questions we want to ask them.
11. Screens of Archie or of past work, cleared for use.

## Structure

Four sections, each opening with a section divider ([SPEC.md](../SPEC.md), "Section divider"; one style for the whole deck). ⚠️ **Assumption:** the first deck built with the system followed a similar arc (why we're here, who we are, a case study, what has changed, the client's perspective), which this outline generalizes.

1. **Cover** (`SlideCover`, the Light style unless the requester picks another). The client's name and the deck's title.
2. **Agenda** (22). The four sections below.

**Section 1: Your situation.** What we understand, in the client's terms.

3. **The opportunity in one statement** (26, 13). What's at stake for them, in a sentence or two.
4. **Key figures** (32, 37, 1, 2, 10, 18). Their scale or their market, each figure with its source. Left out when there are no sourced figures.
5. **Their challenge** (25, 11, 33). The three or four problems they named, in their words.

**Section 2: Our approach.** How we'd solve it.

6. **How we'd work** (19 for phases over time; 11 or 33 for principles). ⚠️ **Gap:** no reference shows a process as steps.
7. **What we'd deliver** (36, 25, 17). The workstreams or modules, each with an icon, a name and a line.
8. **Options compared** (34), when the client weighs alternatives (build or buy, us or another approach). Competitors are described fairly: the critique is about the approach, never the company.
9. **How we keep it reliable** (33), when AI is part of the work: what the AI decides, what rules and people decide.

**Section 3: Why Archie Labs.** Who we are, and proof.

10. **Who we are** (23, 31). Archie Labs, its history and what it does. Archie Labs, Archie and Archie Core are never used interchangeably.
11. **Leadership** (16). Albert Santalo, with approved details only.
12. **Archie** (20, 35), when the approach uses it: the screens show Archie, not Archie Core.
13. **Proof** (35 for before and after; 32 or 37 for results; 27 to 30 for a quote). ⚠️ **Gap:** no reference lays out a whole case study (challenge, approach, results) on one slide.

**Section 4: Next steps.**

14. **Timeline** (19). Phases and the dates the requester gave; without dates, periods without dates.
15. **Questions for you** (15, 24). What we want to learn from them.
16. **Next steps.** ⚠️ **Gap:** no reference for a call to action (the next meeting, a decision, a pilot).
17. **Thank you** (`SlideThankYou`, in the cover's style). The presenter's details.

## Length

⚠️ **Assumption:** 14 to 20 slides with the dividers. Sections or slides without inputs are left out rather than filled with placeholders, and the outline says which.

## Slides this recipe needs that the set doesn't have

1. **Process or workflow:** steps in order, for "How we'd work" (PRD.md lists the pattern, "Presentations").
2. **Case study:** a past project's challenge, approach and results on one slide (PRD.md lists it).
3. **Next steps:** the call to action before the Thank you.
4. **Executive summary:** the whole pitch on one slide, for a deck that's sent rather than presented (PRD.md lists it). Not in the outline above until it exists.
5. **Team:** the people who'd work with the client, several at once (slide 16 shows one leader).

## Open questions

- 🙋 Is the four-section arc right, and in this order (their situation first, Archie Labs third)?
- 🙋 Should the agenda always be there, or only above a length?
- 🙋 Does a pitch deck that's sent, not presented, start with an executive summary?
