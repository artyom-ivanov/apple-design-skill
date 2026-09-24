---
name: apple-hig-design
description: Design, implement, and audit native Apple interfaces using Human Interface Guidelines. Use for iOS, iPadOS, macOS, watchOS, tvOS, and visionOS screens, flows, SwiftUI/UIKit components, Liquid Glass, accessibility, and design handoff. Accepts briefs, screenshots, design files, or code; not for unrelated web styling or backend-only Swift work.
metadata:
  version: "2.1.0"
---

# Apple HIG Design

Create distinctive, implementable Apple interfaces. Match the user's language; preserve product intent, brand, and deliberate choices.

## Work loop

1. **Understand.** Identify audience, task, success, platform, and constraints. Inspect existing components/tokens. Clarify only blocking decisions.
2. **Choose a target.** Read the existing project's target and SDK; preserve its deployment target. For a new project, propose the previous released major as an explicit assumption, not an Apple rule. Snapshot: iOS/iPadOS 27 → default minimum **26** (2026-09-23). Use current conventions; gate newer APIs and refresh stale release information.
3. **Design and build.** Choose the flow before styling. State a product-specific visual direction; create editable components/code with meaningful content and failure states. Preserve instances, tokens, and manual edits.
4. **Critique and fix.** Inspect hierarchy, primary action, recovery, large text, and alternate input. Fix observed problems; compare with the requested intent and original design.
5. **Deliver.** Provide the requested artifact or explanation. Summarize changes and executed checks; mark unavailable checks `not_run`. Keep reports proportional.

## Read only what the task needs

| Need | Reference |
|---|---|
| Native patterns, tabs/search, controls | [components.md](references/components.md) |
| Other HIG topics; complete dated sidebar lookup | [hig-topics.md](references/hig-topics.md); an index, not full offline guidance |
| API signatures and minimum OS; start here before API searches | [api-availability.md](references/api-availability.md) |
| Glass styles, materials, SDK 26 → 27 migration | [liquid-glass.md](references/liquid-glass.md) |
| Type scale, semantic colors, hit areas, accessibility | [foundations.md](references/foundations.md) |
| Platform adaptation | Relevant section of [platforms.md](references/platforms.md) |
| iPhone Duo: folding, dual displays, vertical bars | [iphone-duo.md](references/iphone-duo.md) |
| Flow states, permissions, account/payment design | [patterns.md](references/patterns.md) |
| Design principles, visual direction, editable design | [design-and-code.md](references/design-and-code.md) |
| Evidence-based review | [audit.md](references/audit.md) |
| Runtime/build checks | [validation.md](references/validation.md) |
| Widgets, AI, icons, CarPlay | [system-experiences.md](references/system-experiences.md) |
| Missing/conflicting/current sources | [sources.md](references/sources.md) |

## Evidence rules

- Separate Apple guidance, API requirements, project policy, and UX judgment. HIG advice is not an App Review rejection rule.
- Screenshots cannot prove hit regions, VoiceOver, Dynamic Type, or performance. Mark these `unverified`; distinguish pt/px and glyph/hit area.
- Start with the API table; check existing `.meta.json` and matching Markdown before fetching. Look up missing overloads/platforms, conflicts, or newer behavior. Do not claim unexecuted builds/tests.
- Findings need location, evidence, impact, fix, and source. Explain trade-offs; do not invent universal grids, radii, or prohibitions.
- Use available tools; an audit alone does not authorize external edits/comments. Without design tools, deliver an implementable specification, not a claimed native design file.

## Helpers

Python 3.9+, standard library; run from this skill directory:

```sh
python3 scripts/fetch_apple_doc.py materials --output /tmp/hig-materials.md
python3 scripts/contrast.py '#777777' '#FFFFFF' --threshold 4.5
```

The fetcher saves official Markdown plus provenance. Contrast inputs must be known opaque sRGB colors; choose the threshold for the actual text/context. Maintenance and behavioral checks: [evals.md](references/evals.md).
