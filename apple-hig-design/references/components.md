# Components: choose by task

The mappings below are implementation starting points, not promises that every API is available on every target. Check Apple documentation/the SDK for a specific modifier. HIG does not require replacing UIKit or AppKit with SwiftUI.

## Navigation and structure

| Task | Decision and checks | Possible implementation | Source |
|---|---|---|---|
| Move between peer sections | Tab bar; clear labels and selection state, context preserved when switching. A Create command need not be a separate destination | SwiftUI `TabView`; UIKit `UITabBarController` | [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) |
| Navigate deeper into an object | Hierarchical navigation with predictable back behavior; avoid a new modal stack for every detail | `NavigationStack`; `UINavigationController` | [Navigation and search](https://developer.apple.com/design/human-interface-guidelines/navigation-and-search) |
| Show sections and details together | Sidebar/split view; collapsing preserves selection and section access | `NavigationSplitView`; `UISplitViewController`; AppKit `NSSplitViewController` | [Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars), [Split views](https://developer.apple.com/design/human-interface-guidelines/split-views) |
| Act on the current context | Toolbar; group related actions and keep important ones accessible when space is limited | `.toolbar`; `UIToolbar` / navigation item; `NSToolbar` | [Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars) |
| Find content | Define scope, results, empty query/no results, cancellation, and query preservation. Choose global search or local filtering to suit the task | `.searchable`; `UISearchController`; `NSSearchField` | [Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields), [Searching](https://developer.apple.com/design/human-interface-guidelines/searching) |

Prefer visible tabs for frequently visited peer destinations and a sidebar for a richer hierarchy on wide windows. Put a frequent context action in the toolbar or near the content it changes. A hamburger menu hides destinations; reserve overflow menus for secondary commands rather than making primary navigation undiscoverable. A floating action can suit a canvas/map if it preserves content, safe areas, and accessible input. These are UX trade-offs, not blanket Apple bans.

## iOS 26 tabs and search recipe

Checked 2026-09-23; exact versions/overloads are in [api-availability.md](api-availability.md).

| Need | API | Decision |
|---|---|---|
| Typed destinations | `Tab` inside `TabView` (iOS 18+) | Each tab owns a stable destination; use navigation inside the destination |
| App-wide search | `Tab(role: .search)` + `.searchable(text:)` | Search is a destination when it spans the app; a local filter stays with its collection |
| Adapt tabs to a sidebar | `.tabViewStyle(.sidebarAdaptable)` (iOS/iPadOS 18+) | Preserve selection; bar placement depends on platform and available space. For iPhone Duo, follow [its vertical bars and sidebar rules](iphone-duo.md) |
| Persistent mini player / ongoing task | `.tabViewBottomAccessory { ... }` (26+) | Let the tab system place it; do not overlay a second hand-positioned bar |
| Compact accessory content | `@Environment(\.tabViewBottomAccessoryPlacement)` (26+) | Read **inside the accessory**; respond to `.inline` vs `.expanded`; handle nil |
| More content while scrolling | `.tabBarMinimizeBehavior(.onScrollDown)` (26+) | Keep important actions discoverable; `.never` is valid when persistence matters |
| Search expansion behavior | `.searchToolbarBehavior(...)` (26+) | Pick the documented behavior for the actual search context |

Minimal structure (iOS 26+, enclosing view owns `query`; child views are project-specific):

```swift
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
```

Native bars provide their platform's material and edge treatment; Duo vertical bars have no scroll-edge effect by default. Do not add `.glassEffect()` to the entire `TabView`. Use a bottom accessory only when the product has a real ongoing task. UIKit equivalents start with `UITabBarController`, `UITab`, and `UISearchTab`; check the specific modifier/placement before translating SwiftUI behavior.

## Presentation

| Context | Choice | Checks | Source |
|---|---|---|---|
| Focused temporary task | Sheet | Save/cancel, unsaved input, dismissal, keyboard, enough room for content | [Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) |
| Information/action anchored to an object | Popover | Anchor, dismissal, compact presentation behavior | [Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers) |
| Urgent decision requiring attention | Alert | Specific wording and outcomes, destructive role; do not turn an alert into a plan catalog or long form | [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts) |
| Related commands | Menu / context menu / confirmation dialog | Primary action visibility, clear labels, grouping, access without a hidden gesture | [Menus](https://developer.apple.com/design/human-interface-guidelines/menus) |

SwiftUI: `.sheet`, `.popover`, `.alert`, `.confirmationDialog`, `Menu`; UIKit: presentation controllers, `UIAlertController`, `UIMenu`. AppKit: sheets/popovers/alerts following its window model. Do not replace ordinary navigation with modality solely for a visual effect.

## Controls and input

| Intent | Component / API starting point | Checks |
|---|---|---|
| Perform an action | [Button](https://developer.apple.com/design/human-interface-guidelines/buttons): `Button`, `UIButton`, `NSButton` | Descriptive action, title-style English label, role, press/disabled/loading feedback; distinguish glyph from hit region |
| Toggle an independent setting | [Toggle](https://developer.apple.com/design/human-interface-guidelines/toggles): `Toggle`, `UISwitch` | Label describes state; the change applies as expected |
| Select one option | [Picker](https://developer.apple.com/design/human-interface-guidelines/pickers): `Picker`, platform picker | Current selection is visible; option length and count influence presentation |
| Switch related modes/filters | [Segmented control](https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | Do not substitute for top-level navigation; localized labels fit |
| Adjust an approximate value | [Slider](https://developer.apple.com/design/human-interface-guidelines/sliders) | Clear range/unit; accessible adjustment without dragging |
| Adjust a discrete quantity | [Stepper](https://developer.apple.com/design/human-interface-guidelines/steppers) | Visible value and limits, clear increment |
| Enter short text | [Text field](https://developer.apple.com/design/human-interface-guidelines/text-fields): `TextField`, `UITextField`, `NSTextField` | Label remains meaningful after input; keyboard/content type/autofill, validation, and focus |

Use an editor for long text and an appropriate date picker for dates. Do not make a placeholder the field's only accessible identification. Errors should preserve input and explain the correction; place the message near the field and verify its assistive-technology announcement.

## Content and status

- [Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables): repeatable structure, clear primary/secondary labels, selection, and row actions. `List`/`Table`, `UITableView`/`UICollectionView`, and `NSTableView` suit different tasks. Avoid conflicting nested tap actions in a row.
- [Collections](https://developer.apple.com/design/human-interface-guidelines/collections): grids suit content where visuals help selection; check reflow, labels, loading, and focus. A card is a composition, with no universal HIG radius.
- [Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators): use determinate progress only for known values. Preserve context and cancellation for long tasks; do not fabricate percentages. SwiftUI `ProgressView`, UIKit progress/activity views.
- [Charts](https://developer.apple.com/design/human-interface-guidelines/charts): label axes/units, explain the important takeaway, and provide an accessible representation of values. Color must not be the sole way to distinguish series.

For system experiences, read [system-experiences.md](system-experiences.md); for flow behavior, read [patterns.md](patterns.md).
