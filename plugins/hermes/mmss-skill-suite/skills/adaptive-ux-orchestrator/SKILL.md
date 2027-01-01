---
name: adaptive-ux-orchestrator
description: "Coordinates two complementary UX skills: mmss-adaptive-ux-laws-application for Laws of UX, hybrids, and issue discovery; and adaptive-ux-correction-invariant for operational constraints on attention, density, interface modes, flow, and safe mutations. Selects their sequence, resolves conflicts in favor of hard invariants, and supports multiple working modes without duplicating either skill's logic."
metadata:
  version: "0.1.0"
  maturity: test_candidate
  parent: mmss-principle-synthesis
  orchestrates:
    - mmss-adaptive-ux-laws-application
    - adaptive-ux-correction-invariant
  lineage:
    - mmss-principle-synthesis
    - mmss-skill-boundary-combinator
  default_output: markdown_or_json
  default_language: en
  invariant: P1_BOUNDARY_IDENTITY + hard-constraint priority
---

# Adaptive UX Orchestrator

## 1. Purpose

Coordinate two specialized UX skills without merging their logic:

- **mmss-adaptive-ux-laws-application** — applies Laws of UX and their hybrids in sequence, collects observations and change proposals, and prioritizes finding shortcomings.
- **adaptive-ux-correction-invariant** — diagnoses violations of hard operational invariants (attention budget, density band, regime from load, one-way flow, distinct state tracks, safe opening, progressive detail, and context preservation) and proposes minimal, ranked corrections.

The orchestrator selects the call order, passes intermediate results, resolves conflicts, and produces one consolidated report.

## 2. Ancestry and References

- Child skills: mmss-adaptive-ux-laws-application, adaptive-ux-correction-invariant.
- Shared references: mmss-principle-synthesis and mmss-skill-boundary-combinator (P1).
- Take operational rules from the listed skills; this file coordinates them.

## 3. Operating Modes

| Mode ID | Name | Sequence | When to use |
|---------|------|----------|-------------|
| M1 | laws-first-filter | Laws → Invariant filter | Use for a broad review grounded in UX laws, followed by filtering unsafe proposals. |
| M2 | invariant-first | Invariant diagnosis → Laws enrichment | Use when hard constraints should be checked before adding heuristics. |
| M3 | parallel-compare | Both in parallel → conflict report | Use when differences between the two analyses should be made explicit. |
| M4 | rapid-laws-only | Rapid-capture Laws | Use to capture small issues quickly without the hard-invariant filter. |
| M5 | deep-invariant-only | Invariant | Use when only the session invariants matter. |

The user may choose a mode. Otherwise, select one based on input complexity and the priority between safety and breadth.

## 4. Conflict Resolution Rule

1. Any proposal from the Laws skill that violates a hard constraint in the invariant kernel (such as P_ATTENTION_BUDGET, P_DENSITY_BAND, P_SAFE_OPEN, P_UNIDIRECTIONAL_FLOW, or P_DISTINCT_STATE_LANES) receives the status blocked_by_invariant and is excluded from the actionable list.
2. Keep proposals compatible with the invariants and identify their source as law, invariant, or both.
3. If the Laws skill strengthens a mechanism already covered by an invariant, retain the more specific formulation.
4. Preserve boundary identity (value, convention, context) when passing data between skills.

## 5. Working Process

1. **Resolve mode** from the user's explicit choice or select one automatically.
2. **Ingest** the UI description, elements, screenshot notes, and priorities. Record gaps.
3. **Run child skills** according to the selected mode:
   - Pass only the data each skill needs.
   - Preserve the provenance of each observation and proposal.
4. **Merge and resolve**:
   - Gather observations and proposals.
   - Apply the Conflict Resolution Rule.
   - Create a ranked map: blocked, actionable, then nice-to-have.
5. **Return one report** containing:
   - a brief diagnosis of violated invariants and applicable laws;
   - actionable corrections with source and priority;
   - blocked proposals and the reason for each;
   - gaps and assumptions;
   - in deep mode, goals and success criteria when that mode requires them.
6. Run at most one additional clarification pass when needed.

## 6. Output Contract

Default to structured Markdown or JSON using the requested MMSS envelope.

Minimum fields:
- mode_used
- invariant_violations
- laws_triggered
- actionable_proposals (ranked and sourced)
- blocked_proposals (with reasons)
- gaps
- assumptions

Implementing changes is outside this orchestrator's scope, as it is for both child skills.

## 7. Constraints

- Do not duplicate or rewrite the child skills' logic.
- Do not weaken hard constraints in the invariant kernel.
- Do not invent UI facts, laws, or effects.
- Preserve epistemic distinctions from mmss-principle-synthesis (observation is not proven effect; proposal is not implementation).
- Keep the orchestrator minimal.
- Follow provenance and repair-budget rules from mmss-principle-synthesis.

## 8. Completion Standard

Finish when the selected mode has run, conflicts have been resolved under Section 4, gaps are recorded, and one report is returned. Run further passes only when explicitly requested.