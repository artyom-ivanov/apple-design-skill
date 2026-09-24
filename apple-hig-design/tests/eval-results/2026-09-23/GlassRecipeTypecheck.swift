import SwiftUI
struct GlassRecipe: View { func save() {}
 func showMore() {}
 var body: some View {
GlassEffectContainer(spacing: 16) {
    HStack(spacing: 16) {
        Button("Save", action: save)
            .buttonStyle(.glassProminent)
        Button("More", systemImage: "ellipsis", action: showMore)
            .buttonStyle(.glass)
    }
}

} }
