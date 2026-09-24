# Patterns: behavior over time

Do not mechanically add every state below to every screen. Choose the states users can actually encounter.

| Scenario | Decision | Checks | Source |
|---|---|---|---|
| First use | Help people reach value; explain complex features in context | Skip/return, progress restoration; required steps have a reason | [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) |
| Launch and restoration | Quickly restore useful context; align the launch screen with the initial UI | Cold/warm launch, deep links, state restoration | [Launching](https://developer.apple.com/design/human-interface-guidelines/launching) |
| Loading | Explain what is happening and preserve useful content | Unknown duration, retry/cancel, stale data, error/offline; do not substitute an endless spinner for an empty state | [Loading](https://developer.apple.com/design/human-interface-guidelines/loading) |
| Empty state | Explain the cause and an available next step | Distinguish first use from no results, denied permissions, and server failure | [Writing](https://developer.apple.com/design/human-interface-guidelines/writing) |
| Focused task | Use modality when needed to retain context and complete a task | Cancel/back/dismiss, nested modals, input preservation | [Modality](https://developer.apple.com/design/human-interface-guidelines/modality) |
| Save/change | Provide noticeable, proportionate feedback | Repeated taps, pending/success/failure, no unnecessary alert | [Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback) |
| Delete and undo | Choose undo/confirmation based on reversibility and the cost of mistakes | Specific object name, recovery, cancellation, partial success | [Undo and redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo) |
| Data entry | Reduce repeated input and help correct errors | Autofill, focus, keyboard, required/optional fields, submission, input preservation | [Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data) |
| Account | Request sign-in where the feature needs it | Guest path, account recovery, sign-in cancellation, account management | [Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts) |
| Permission | Explain the specific benefit in the action's context | Denied/restricted state, returning to the flow, accessible alternative | [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy) |
| Settings | Separate frequent actions from lasting preferences | Finding a setting, applying it, default/reset, device/account scope | [Settings](https://developer.apple.com/design/human-interface-guidelines/settings) |
| Gesture or drag/drop | Offer a familiar shortcut with an accessible alternative | Discoverability, system-edge conflicts, keyboard/assistive path | [Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures), [Drag and drop](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop) |
| Collaboration | Show who has access and what changed | Sharing scope, revocation, conflicts, offline behavior, private content | [Collaboration and sharing](https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing) |
| Documents | Use familiar system browsing and commands; prefer automatic preservation, respecting macOS autosave settings; consider Quick Look previews | Trace create/open → edit → save/recover → export/share; distinguish original and export. Check name, format, location, failed saves, and return to work | [File management](https://developer.apple.com/design/human-interface-guidelines/file-management) |

Trace the actual flow: entry → action → result → return; then important branches: cancellation, error, retry, network loss, interruption, and recovery. Explain where context is stored and how the user understands the outcome.

HIG guidance on accounts, payments, or permissions does not replace App Review Guidelines or the relevant API requirements. Check those separately when the task involves them; do not turn an ordinary design answer into a legal audit.

## Conditional release-sensitive flows

Only inspect the applicable product features. These are separate from HIG aesthetics; verify the current [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) and regional exceptions before a release finding.

| Feature | Design the complete path |
|---|---|
| Protected data | Explain the purpose at the point of need; prefer a scoped picker when sufficient; denial retains a useful alternative |
| Account creation | Include an in-app account-deletion path; avoid forced sign-in when the core task does not need an account (5.1.1(v)) |
| Social sign-in | Check whether 4.8 requires an equivalent privacy-preserving option and whether an exception applies |
| Digital purchases | Check 3.1.1 and applicable storefront rules; represent purchase, cancellation, restore, pending, and failure |
| Personal data sent to third-party AI | Explain the destination/use and required permission before transmission; provide the applicable opt-out/fallback (5.1.2(i)) |

Do not infer a missing flow from one screen. Trace the actual reachable paths and cite the specific rule; do not call a design preference a store blocker.
