---
name: apple-hig-design
description: Design, implement, and review native Apple interfaces using Human Interface Guidelines. Use for Apple platform screens, flows, SwiftUI/UIKit/AppKit components, Liquid Glass, accessibility, and design handoff from briefs, screenshots, design files, or code. Not for unrelated web styling or backend-only Swift work.
---

# Apple HIG Design

Create distinctive, implementable Apple interfaces. Match the user's language and preserve product intent, brand, and deliberate choices.

## Design and build

- Identify the primary task, platform, and constraints. Inspect existing components and tokens; reuse them and preserve manual edits and component instances.
- Keep the project's deployment target. If a new project needs a target, state a reasoned assumption; HIG does not prescribe a minimum OS. Check the specific API overload and platform, and gate newer features with a usable fallback.
- Choose the flow before styling: entry, main action, navigation, cancellation, and recovery. Include only states the feature can encounter; preserve input after errors.
- Choose a visual direction from the content: calm reading, dense triage, expressive browsing, or precise editing. Use realistic copy, deliberate hierarchy, and restrained accents. Avoid turning every screen into interchangeable rounded cards and gradients.
- Prefer native navigation and controls. Use custom UI where the task or brand benefits. Adapt to actual window geometry, input method, and large text; do not stretch a phone layout onto every platform or cap text sizes to hide clipping.
- Inspect the result when a render or runtime is available and fix concrete weaknesses. Deliver the requested code, editable design, or implementable specification; a raster concept is not a native design file. Summarize relevant checks and their limits.

## Read only what the task needs

| Need | Reference |
|---|---|
| Type, semantic colors, hit areas, accessibility | [foundations.md](references/foundations.md) |
| Navigation, tabs/search, controls, presentation | [components.md](references/components.md) |
| Flow states, permissions, accounts, purchases | [patterns.md](references/patterns.md) |
| Platform and input adaptation | Relevant section of [platforms.md](references/platforms.md) |
| Materials and Liquid Glass | [liquid-glass.md](references/liquid-glass.md) |
| Folding and dual displays | [iphone-duo.md](references/iphone-duo.md) |
| API overloads and minimum OS | Matching row of [api-availability.md](references/api-availability.md) |
| Widgets, AI, icons, CarPlay | [system-experiences.md](references/system-experiences.md) |
| Review and verification | [audit.md](references/audit.md) |

## Sources and evidence

Use the relevant [HIG article](https://developer.apple.com/design/human-interface-guidelines/) for design guidance, Apple API documentation and the installed SDK for API requirements, and [Apple Design Resources](https://developer.apple.com/design/resources/) for platform templates. HIG advice, App Review requirements, project policy, and UX judgment are different bases for a recommendation; identify the one that applies. Do not invent universal grids, radii, or prohibitions.

Local references are dated starting points. Verify missing APIs, newer behavior, exact requirements, and conflicting guidance against the specific Apple page. Follow its platform exceptions and cite the canonical URL. Use existing retrieved material when suitable; do not crawl the entire HIG for one task. Offline, continue with stable guidance and disclose what could not be verified.

If Apple pages show only a JavaScript placeholder, fetch HIG Markdown with an available browser/HTTP tool at `https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<topic>.md`. API pages may offer `<documentation-url>.md` or `/tutorials/data/documentation/<path>.md`. Read the actual article; a successful HTTP response alone is not evidence.

Screenshots cannot prove hit regions, VoiceOver semantics, Dynamic Type behavior, or performance. Distinguish points from pixels and glyph size from hit area. Report unverified properties separately from observed defects; never claim an unexecuted build or test.

## Contrast helper

For two known opaque sRGB colors, run from this skill directory (Swift toolchain, no package dependencies):

```sh
swift scripts/contrast.swift '#777777' '#FFFFFF' --threshold 4.5
```

Choose the threshold for the actual text/context. This checks one color pair, not translucent glass, photographs, or an entire screen. Compare the unrounded ratio.

After changing the calculator, run `swift scripts/contrast.swift --self-test` to check known ratios and invalid colors.
