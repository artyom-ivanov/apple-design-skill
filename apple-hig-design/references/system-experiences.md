# System experiences and specialized tasks

This file routes to guidance for specific technologies. Do not add an API, capability, or service merely because it appears here. Read the linked source and check availability before writing a detailed specification.

| Task | Design decision and checks | Source |
|---|---|---|
| Widget | One useful piece of information/action, legible at the available size; freshness, privacy, system appearances | [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets) |
| Ongoing event | A Live Activity represents a time-bounded activity, shows current status, and ends correctly; check supported surfaces | [Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities) |
| Quick system action | A Control has a clear name, reflects state, and works in its system context | [Controls](https://developer.apple.com/design/human-interface-guidelines/controls) |
| Notification | Timely value, clear destination and actions; permission/quiet/denied states, no sensitive details on exposed surfaces | [Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications) |
| Shortcut / Siri | Clear entity and action, predictable outcome, continuation in the app when needed | [App Shortcuts](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts), [Siri](https://developer.apple.com/design/human-interface-guidelines/siri) |
| Payment | System payment flow, clear amount and purchase, cancel/failure/success; verify platform/service requirements | [Apple Pay](https://developer.apple.com/design/human-interface-guidelines/apple-pay) |
| Sign-in | Familiar system control, appropriate placement in the account flow, denial/cancellation states | [Sign in with Apple](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple) |
| CarPlay | Verify the supported category and system templates; minimize distraction and keep actions simple | [CarPlay](https://developer.apple.com/design/human-interface-guidelines/carplay) |
| Games | Consider input, focus, legibility, pausing, platform conventions, and accessibility; do not impose a productivity-app structure | [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games) |
| Live viewing | Distinguish live/on-demand content and shorten the path to playback. Define channel-change feedback, guide browsing while watching, and contextual audio; recording/scheduling are optional separate flows | [Live-viewing apps](https://developer.apple.com/design/human-interface-guidelines/live-viewing-apps) |

For watchOS Smart Stack widgets, use the system widget family and actual container size; do not invent one fixed canvas for every watch. For interactive controls, the verified [watchOS sizing table](foundations.md#layout-and-hit-areas) gives 44×44 pt default and 28×28 pt minimum, not an ideal target to shrink toward. Keep one useful status/action and test small watches, freshness, privacy, and the tap destination.

## Generative AI

Explain where AI is used and what it does. Give people control over results: review, edit, retry, and undo where applicable. Account for latency, unavailable models/network, unwanted output, and feedback. Do not present generated content as human-authored; disclose limitations where they affect decisions. Distinguish on-device and server processing in privacy explanations.

Do not automatically add “by Apple Intelligence” to third-party model output. The general [Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai) page does not establish that universal attribution. Check a specific Apple technology's branding in its documentation. Model, framework, and special animation are separate decisions; do not imply that the product is part of the system.

For nongenerative features, see [Machine learning](https://developer.apple.com/design/human-interface-guidelines/machine-learning). Avoid an unnecessary chat interface when a conventional action or inline suggestion solves the task more simply.

## App icons and assets

Choose a recognizable concept that remains legible at small sizes; check silhouette, background, and supported appearances. Use current target-platform templates rather than a universal baked-in mask/shadow. Verify layers and export in [App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons), [Icon Composer](https://developer.apple.com/icon-composer/), and [Apple Design Resources](https://developer.apple.com/design/resources/).

For handoff, specify platform, asset purpose, variants, format, and template source. Do not repackage Apple's official UI kits, fonts, or images into the skill. If an image is needed, use an available generation/editing tool; preserve the appropriate workflow for existing vector/code assets.
