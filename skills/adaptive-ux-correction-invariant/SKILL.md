---
name: adaptive-ux-correction-invariant
description: "Diagnoses UX problems and proposes minimal, ranked corrections using deformation-stable invariants for attention, information density, interface modes, one-way flow, distinct state tracks, and safe mutations. Use to review interfaces, check UX practices against these invariants, and identify focused improvements."
metadata:
  version: "0.1.0"
  maturity: test_candidate
  parent: mmss-principle-synthesis
  lineage:
    - mmss-principle-synthesis
    - mmss-skill-boundary-combinator
    - data-to-skill
    - session-to-skill
  default_output: markdown_or_json
  default_language: en
  invariant: P_UNIVERSAL_CONSTRUCTIVE_METHOD + P1_BOUNDARY_IDENTITY
---

# Adaptive UX Correction Invariant

## 1. Purpose

Diagnose UX violations and propose minimal corrections using deformation-stable invariants for attention, information density, interface modes, one-way flow, separation of state tracks, and safe mutations.

This skill is intentionally compact. It states its diagnostic process directly and refers to repository skills for architecture and boundary guidance. It does not depend on a skill that is absent from this repository.

## 2. Ancestry and References

- **mmss-principle-synthesis** — provenance, epistemic distinctions, minimum sufficiency, and truthful reporting.
- **mmss-skill-boundary-combinator** — P1 boundary identity (value, convention, context).
- **data-to-skill / session-to-skill** — selective principle-extraction lineage.

Apply the relevant contracts of these skills when extending or repairing this skill. They are references, not a requirement to load every one for each UX review.

## 3. Robust Kernel

| ID | Statement |
|----|-----------|
| P_ATTENTION_BUDGET | Attention and cognitive capacity have hard budgets. Allocate them to maximize utility while staying within those limits. |
| P_DENSITY_BAND | Keep regional information density within an acceptable interval. If it leaves that interval, redistribute or compress information. |
| P_REGIME_FROM_LOAD | Select a discrete interface mode from a dimensionless load ratio and scale factor. Limit how quickly modes can change. |
| P_UNIDIRECTIONAL_FLOW | Actions → clean state → clean projections → one side-effect application point. Rendering must not cause repeated mutations. |
| P_DISTINCT_STATE_LANES | Execution state, check completion, automatic conclusions, and user decisions are four independent tracks. |
| P_SAFE_OPEN | Opening and previewing must not start computation or mutations. Every mutation requires an explicit trigger and confirmation. |
| P_PROGRESSIVE_DETAIL | Keep the ordinary mode compact; let the advanced mode expose technical detail. Never silently hide errors. |
| P_CONTEXT_PRESERVE | Restore context (version, request, filters, selected object) after every return. |
| P_SNAPSHOT_AUTONOMY | Reports and exports consume only a clean, immutable snapshot. |
| P_BOUNDARY_IDENTITY | Carry the triple (value, convention, context) across every representation boundary. |

## 4. Practical Operator Categories

Use these names to organize diagnosis: IMPORTANCE, SCALE, DENSITY, ATTENTION, COGNITIVE_LOAD, REGIME_CLASSIFIER, RESOURCE_ALLOCATOR, DECOUPLE_CHANNELS, SNAPSHOT_EXPORT, and FEEDBACK_MODULATION.

These are diagnostic categories in this skill. It does not provide mathematical formula definitions for them; do not invent missing formulas.

## 5. Working Process

1. Accept the current UI state, problem description, or mockup as S. Record the boundary identity.
2. Extract relevant properties and compare them with the robust-kernel categories.
3. Diagnose violations:
   - excessive attention or cognitive load;
   - information density outside its acceptable band;
   - interface mode mismatched to load;
   - mixing pure and impure operations;
   - collapsing distinct state tracks;
   - unsafe opening or preview behavior;
   - lost context;
   - missing progressive detail.
4. Propose minimal, ranked corrections, such as reallocating space, selecting a lower mode, separating channels, requiring explicit confirmation, or defining a context-restoration contract.
5. Return the diagnosis and corrections. Materialize a patch or local invariant only when explicitly requested.
6. Check hard constraints and record assumptions and information loss.

## 6. Output Contract

- Default: a Markdown diagnosis with ranked corrections, or JSON using the requested MMSS envelope.
- Materialize a new SKILL.md only after an explicit request and completion of the repair passes.
- Route commercial packaging through adaptive-commercial-specializer.

## 7. Constraints

- Do not introduce UX laws absent from the supplied session invariants.
- Do not claim that this skill inherits formulas or an envelope from an unavailable source.
- The repair budget is two passes; both were used during creation.
- Do not invent quantitative targets or empirical baselines.
- Color/contrast and light-field operators are outside this robust kernel because they are presentation-specific; add them only when requested.

## 8. Completion Standard

Finish when the practical diagnosis and minimal correction set are returned, or when the exact gap is recorded. Keep unknowns, partial results, and failures visible.

The skill remains usable without the original domain-session JSON.