# Design, build, critique

## Apply the design principles

[Apple's eight principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), checked 2026-09-24, guide trade-offs rather than a compliance score:

| Principle | Decision it should change |
|---|---|
| Purpose | Prioritize the outcome people came for; give the product a reason to exist. |
| Agency | Keep people informed and able to leave, reverse, and recover. |
| Responsibility | Explain data use; minimize collection and prevent foreseeable misuse. |
| Familiarity | Reuse recognizable concepts and consistent behavior, with clear feedback. |
| Flexibility | Preserve context across sizes, inputs, accessibility needs, and platforms. |
| Simplicity | Keep necessary capabilities discoverable; visual sparseness alone is insufficient. |
| Craft | Prototype, inspect real use, refine details, and maintain quality after shipping. |
| Delight | Choose an appropriate emotional tone; personality must serve the task. |

## Define the experience

Reduce a vague brief to **audience → primary task → success → constraints**. Name the important assumption and continue; do not open with a long questionnaire. Map entry, destination, main action, back/cancel, and recovery before polishing an isolated screen.

Choose a short **visual direction** from the product's content and use: calm reading, fast dense triage, expressive browsing, precise editing. Specify hierarchy, density, typography, imagery, and one purposeful accent. Use realistic labels/data. Avoid defaulting every app to identical rounded cards, hero gradients, decorative metrics, and empty dashboard scaffolding. Branding belongs in content, accent, and typography without obscuring native navigation.

Build the requested artifact: code, an editable design, prototype, or implementable specification. A raster mockup communicates a concept; it is not a component hierarchy or production implementation.

## Preserve the design system

Reuse in this order: existing component → existing variant → existing token → appropriate system component → new primitive with a reason. Preserve instance identity, Auto Layout/constraints, variable bindings, and manual copy/layout changes. Before changing an existing screen, inspect current state; apply a focused diff, then compare the result. Do not rebuild the whole canvas or detach instances to simplify one edit.

## Compact handoff contract

| Area | Include only what the task needs |
|---|---|
| Flow | Entry, destinations, primary action, return/cancel, recovery |
| Components | Existing instance/token or native API; explain custom behavior |
| Layout | Container/safe-area rules, scrolling, narrow-window and large-text reflow |
| States | Relevant loading/empty/error/offline, disabled/selection, retry |
| Semantics | Name/role/value, focus, alternate input, meaning without color |
| Content | Actual labels, long translations, RTL, localized formats |
| Motion | Purpose, interruption, Reduce Motion equivalent |
| Implementation | Specific overload/minimum OS, fallback, changed files |
| Acceptance | Observable result and a way to reproduce it |

Example: a notes library uses a list with title/preview/date, scoped search, and a toolbar Create action. Opening a note preserves query and position on return. iPad can show list/detail together; a narrow window preserves selection. First use offers creation; no results offers query editing; sync failure keeps local notes visible. The brand supplies an accent while text and surfaces retain semantic roles.

## Implement efficiently

Read [api-availability.md](api-availability.md) first, then [components.md](components.md) and the applicable recipe. Preserve business logic and state ownership. Use a relevant framework skill for code correctness when available; this skill does not duplicate SwiftUI concurrency/state guidance.

Existing targets stay unchanged. For a new target, use the entrypoint's dated assumption. Gate newer APIs instead of silently raising minimum OS. Use actual window geometry, scalable fonts, and flexible text; do not hide clipping by capping accessibility sizes.

## Critique the result, then fix

Inspect a render when available. Ask:

1. Is the main task immediately understandable, with a deliberate hierarchy and useful content?
2. Did the change preserve intent, brand, component structure, and human edits?
3. Can the user complete, cancel, recover, and navigate with the relevant input methods?
4. Does the layout survive large text, narrow widths, translated labels, and supported appearances?

Correct concrete weaknesses before delivering. A token checklist alone is not visual critique. Use [audit.md](audit.md) for findings and [validation.md](validation.md) for execution. Report build/runtime evidence separately from inspection; never invent identifiers, screenshots, test passes, or native design files.

API references: [SwiftUI](https://developer.apple.com/documentation/swiftui), [UIKit](https://developer.apple.com/documentation/uikit), [AppKit](https://developer.apple.com/documentation/appkit).
