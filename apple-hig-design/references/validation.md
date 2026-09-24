# Design and implementation validation

Choose checks according to the change and its risk. Checking one screen does not establish the quality of the entire app. Repeat successful checks only after a change, new failure, or newly identified uncovered risk.

## Test conditions

| Axis | Relevant variants | Observable result |
|---|---|---|
| Task and state | Primary path, cancel/back, relevant empty/loading/error/retry/offline | Clear actions, preserved data, recovery path |
| Layout | Small/large available window; supported orientation; resize; keyboard | Key content accessible, no overlap or lost controls |
| iPhone Duo | Outer/inner, open/close, partial fold, both inner orientations, Split View on either side, RTL, camera activation | State survives; reserved regions and vertical bars do not obscure content; actions remain reachable. Use the [Duo matrix](iphone-duo.md#verification) |
| Text | Default and large supported accessibility sizes, Bold Text | Legibility, reflow, accessible important labels/actions |
| Appearance | Light/Dark where applicable, Increase Contrast, Reduce Transparency | Meaning and controls remain distinguishable against the actual background |
| Input | VoiceOver; keyboard/pointer/focus/remote/eyes-hands as appropriate | Correct name/role/value, order, activation, focus restoration |
| Localization | Product languages plus relevant stress cases: de, ru, ar/he, ja | Wrapping, RTL, formats/plurals, accessible actions |
| Motion | Standard settings and Reduce Motion | Clear transitions, preserved meaning, interruptibility |
| Load | Representative data and a long operation where relevant | Actual responsiveness; performance supported by traces/measurements |

These are test dimensions, not a mandatory full Cartesian product. Choose representative combinations; prioritize width/text/localization for layout changes and cancel/undo/retry for a new destructive flow. Individual appearances/settings do not apply equally to all platforms.

## Connecting design to runtime

Match elements by identifier and semantics. Record build/commit, device/OS, window size, locale, text size, appearance, and state. Compare meaning and behavior before visual differences; do not require pixel equality across different OS versions, fonts, and device scales.

When a simulator/device is available, capture screenshots and exercise the critical path. Use the accessibility tree and direct interaction for VoiceOver/focus. If those tools are unavailable, prepare a precise manual verification scenario marked `not_run`.

## XCTest accessibility audit

The official [performAccessibilityAudit(for:_:)](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:)) method is a throwing API, not an array of issues. Check SDK availability and support for the current test destination. This example for an existing iOS UI test target with a supported simulator demonstrates only the call; the app name and screen navigation depend on the project:

```swift
import XCTest

final class ScreenAccessibilityTests: XCTestCase {
    @MainActor
    func testInitialScreenAccessibility() throws {
        guard #available(iOS 17.0, *) else {
            throw XCTSkip("Accessibility audit requires iOS 17 or later")
        }
        let app = XCUIApplication()
        app.launch()
        // Add project-specific navigation and a deterministic readiness check.
        try app.performAccessibilityAudit()
    }
}
```

Do not run the audit before the target screen is ready or replace readiness checks with arbitrary sleeps. Do not filter out every issue just to make a test pass; any exception needs a specific rationale. An audit of one view does not check the entire flow, VoiceOver order, or complete UX. It supplies additional evidence, not accessibility certification.

For visual regression, use the project's existing snapshot workflow when available. Do not install a new framework for an ordinary HIG review. Runtime performance needs measurements, such as Instruments traces; the number of blur layers in a mockup supports only a hypothesis.

## Validation report

For each check, record the condition, action, expected result, actual result, evidence (screenshot/test artifact/trace), and status `pass | fail | not_run | not_applicable`. Explain what is missing for `not_run` and why a check is `not_applicable`. Do not claim everything was verified when only code or a mockup was available.
