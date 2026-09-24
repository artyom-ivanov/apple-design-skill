import SwiftUI

struct CheckoutFooter: View {
    let submit: () -> Void

    var body: some View {
        HStack {
            Text("Total: $24.00")
                .font(.body)
            Spacer()
            Button(action: submit) {
                Text("Confirm and place order")
                    .font(.headline)
                    .lineLimit(1)
                    .frame(width: 180, height: 44)
                    .clipped()
            }
            .buttonStyle(.borderedProminent)
            .tint(.indigo)
            .accessibilityIdentifier("checkout.submit")
        }
        .padding()
    }
}
