# Review and verification

Review the primary path before cosmetic details. Match each finding to the platform, component, state, and applicable source; explain exceptions and trade-offs. Merge findings with a shared cause and rank by user impact. A correct screen does not need invented findings.

## What the evidence supports

| Input | Supports | Does not prove |
|---|---|---|
| Screenshot | Visible composition, text, overlap in that frame | Point scale without metadata, hit regions, VoiceOver, performance |
| Design nodes | Dimensions, constraints, tokens, instances | Runtime behavior or implementation fidelity |
| Code | API choices, state handling, intended semantics | Successful build, actual rendering or focus order |
| Runtime/test/trace | Observed behavior under recorded conditions | Other states or complete accessibility/HIG compliance |

Measure geometry in known units. For contrast, use actual composited colors; glass and photos need multiple rendered states. A small glyph is not necessarily a small hit region, an icon-only screenshot does not prove a missing accessibility label, and multiple blur layers do not prove poor performance.

## Report

State scope, then consequential findings: **location — observed issue — user impact — concrete fix — basis/source — verification**. Distinguish confirmed defects from risks and optional improvements. Keep unsupported properties in a short unverified list with the evidence needed to resolve them. Use structured output only when requested; do not invent a compliance percentage.

## Verify the change

Choose checks relevant to the change, using existing project tooling:

- Exercise the primary action, back/cancel, and relevant error/retry paths; confirm input and context survive.
- Check narrow/resized windows, keyboard overlap, large accessibility text, and long or RTL translations when layout changes.
- Check supported appearances, Increase Contrast, Reduce Transparency, and Reduce Motion when styling or motion changes.
- Inspect accessible names, roles, values, focus order, and activation with the platform's input methods. Test interactions, not just the accessibility tree.
- Build changed code against the actual target. Measure performance in runtime traces when it is in question.

If an existing XCTest UI target supports it, `try app.performAccessibilityAudit()` provides additional checks after navigation and a deterministic readiness check. It throws; it does not return an issue array. Verify [availability and destination support](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:)). Do not suppress all issues or treat one screen's audit as complete VoiceOver coverage.

Record the conditions and results of executed checks. When runtime or tools are unavailable, give a specific manual check and mark it not run. Do not add a test framework or an exhaustive device matrix for an ordinary design review.
