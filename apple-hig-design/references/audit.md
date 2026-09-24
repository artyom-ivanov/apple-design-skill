# Audit: evidence, priority, and fixes

## Establish the limits of observation

| Input | What it actually reveals | What it does not prove |
|---|---|---|
| Screenshot | Composition, visible text, overlap, the state of that specific frame | OS/SDK, point scale without metadata, hit regions, VoiceOver, animation, all appearances |
| Figma/Sketch nodes + render | Design structure, styles/tokens, constraints, component instances, design dimensions | Runtime semantics, actual taps, performance, implementation fidelity |
| Code | Selected APIs, bindings, branches, intended semantics | Actual rendering and focus order, environment values, a successful build |
| Runtime tree / interaction | Semantics/interaction state in a particular run | Other screens and states, complete accessibility coverage |
| Audit/test/trace | A specific check's result under known conditions | Complete HIG compliance or performance in other scenarios |

Do not increase trust solely because the input is JSON: it may be an unverified specification. Correlate design nodes, code locations, and runtime elements through identifiers/content/actions; flag uncertain matches.

## Practical review

1. Record platform/target, scenario, input artifacts, states, units, and source dates. Describe a screenshot-only review as visual analysis.
2. Trace the primary action and navigation. Then check layout/type/color, states, input, and accessibility using the relevant references.
3. Support numeric findings with measurements. Use the calculator for known composited sRGB colors, and nodes or runtime bounds with known units for geometry. Do not treat SwiftUI regex checks as a definitive HIG linter.
4. Match each rule to the platform, component, version, and exceptions. Explain conflicting sources; do not select the strictest threshold just to produce more findings.
5. Merge duplicate findings with a common cause. Rank by impact on the task, and give a concrete fix and verification method. There is no need to find an error on every screen.

## Two independent scales

**Basis:** `apple_guidance`, `api_requirement`, `project_policy`, `ux_judgment`.

**Severity:**

- `error` — an observed defect (such as a primary CTA made inaccessible by overlap) or a confirmed violation of an applicable requirement/explicit policy.
- `warning` — a supported risk or departure from guidance with likely user impact.
- `review` — a decision that depends on context, audience, and trade-offs.
- `info` — an optional improvement or alternative implementation.

**Evidence status:** `observed`, `measured`, `inferred`, `unverified`. **Confidence:** `high`, `medium`, `low`, with a brief explanation. Do not assign an uncalibrated finding spurious precision such as `0.99`.

Keep `unverified` items in the unverified section, not among proven errors. A CI blocker requires a reproducible defect or an explicit, testable project contract; severity and measurement alone do not create a blocking policy.

## Short report

State the review scope, then present consequential findings. For each:

> **[severity] Location — issue.** What was observed and under which conditions; how it interferes with the task. Fix. Basis + direct source link. Confidence and next test.

End with genuinely unverified properties and the evidence needed. Do not assign an overall HIG compliance percentage without a defined set of checks and denominator.

## Structured report for handoff/QA

Use JSON with `context`, `findings`, `unverified`, and `validation`. Include platform, minimum_os, sdk (or null), inputs, inspected_states, and source_checked_at in `context`. Give each finding a stable local `rule_id` (for example, `layout.action-obscured`; this is not an Apple identifier).

Example with **hypothetical data**, not the result of testing an actual app:

```json
{
  "id": "F-001",
  "rule_id": "input.hit-region-project-policy",
  "basis": "project_policy",
  "severity": "error",
  "evidence_status": "measured",
  "confidence": "high",
  "location": {"artifact": "runtime-measurement.json", "element": "backButton"},
  "evidence": {"width": 32, "height": 32, "unit": "pt", "state": "detail/default"},
  "expected": "Project policy: interactive hit regions at least 44 × 44 pt",
  "impact": "Small effective area makes returning harder",
  "fix": "Expand hit region without enlarging the glyph; check adjacent targets",
  "source": {"kind": "project_policy", "location": "design-system.md#targets"},
  "verify": "Measure again and exercise touch and assistive activation"
}
```

Sources/locations in a real report must exist; null/unknown is better than an invented file. For Apple-based findings, include the canonical URL, section, and actual verification date in the source. Create output files when the task needs them; a short question does not require `audit.json`.

## Common traps

- Small glyph → establish the hit region first; do not automatically enlarge the icon.
- Icon-only screenshot → label is `unverified`, not “VoiceOver is missing.”
- Brand color → check specific states rather than banning HEX values.
- Blur layers → potential performance risk; an `error` needs runtime evidence.
- Truncated line → assess importance and access to full content; not all truncation is a defect.
- Attractive native screen → still check the primary path and potential data loss; aesthetics do not establish usability.
