import XCTest

final class CheckoutUITests: XCTestCase {
    @MainActor
    func testOpenCheckout() throws {
        let app = XCUIApplication()
        app.launchArguments = ["--ui-testing", "--fixture", "cart-with-one-item"]
        app.launch()
        let cart = app.buttons["tab.cart"]
        XCTAssertTrue(cart.waitForExistence(timeout: 5))
        cart.tap()
        let checkout = app.buttons["cart.checkout"]
        XCTAssertTrue(checkout.waitForExistence(timeout: 5))
        checkout.tap()
        XCTAssertTrue(app.staticTexts["checkout.heading"].waitForExistence(timeout: 5))
    }
}
