import SwiftUI
struct LibraryView: View { var body: some View { Text("Library") } }
struct SearchResultsView: View { var query: String; var body: some View { Text(query) } }
struct NowPlayingAccessory: View { var body: some View { Text("Now Playing") } }
struct Components0: View { @State private var query = ""; var body: some View {
TabView {
    Tab("Library", systemImage: "books.vertical") {
        NavigationStack { LibraryView() }
    }
    Tab(role: .search) {
        NavigationStack { SearchResultsView(query: query) }
            .searchable(text: $query)
    }
}
.tabViewBottomAccessory { NowPlayingAccessory() }
.tabBarMinimizeBehavior(.onScrollDown)

} }
struct Foundations0: View { func goBack() {}
 var body: some View {
Button(action: goBack) {
    Image(systemName: "chevron.backward")
        .frame(minWidth: 44, minHeight: 44)
        .contentShape(Rectangle())
}
.buttonStyle(.plain)
.accessibilityLabel("Back")

} }
struct SidebarCheck: View { var body: some View { TabView { Tab("Library", systemImage: "books.vertical") { Text("Library") } }.tabViewStyle(.sidebarAdaptable) } }
