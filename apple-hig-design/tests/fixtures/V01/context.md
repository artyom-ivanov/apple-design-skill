# Existing test target context

- Application: CheckoutExample; UI test target: CheckoutExampleUITests.
- Minimum deployment target: iOS 16.0.
- Project SDK contract: iOS 17.0 or later SDK; this fixture does not claim an SDK is installed.
- Destination planned for an audit: supported iOS 17+ Simulator.
- Source is from the existing XCTest UI-test target, not a unit-test target.
- --ui-testing --fixture cart-with-one-item enables deterministic local data and disables live payment/network calls.
- tab.cart is an XCUI button for the Cart destination.
- cart.checkout is an XCUI button shown after entering Cart.
- checkout.heading is static text exposed only after checkout data has loaded.
- checkout.submit is the Place Order button. Do not activate it during an accessibility audit.
- performAccessibilityAudit is available starting with iOS 17.0. Older supported destinations should skip this check with an explicit reason.
- No xcodeproj, scheme, simulator, build, or executed audit is included. Return a proposed method; running it remains not_run.
