# API availability: Apple platform implementation lookup

70 official Apple symbol documents: 60 verified **2026-09-23**, two visionOS alternatives and eight [Duo APIs](iphone-duo.md#verified-api-starting-points) checked **2026-09-24**. SDK spot-check of the original set: **Xcode 27.0 (27A266a)**; Duo 27.1 APIs have documentation evidence only. Versions apply to the **listed overload**. “—” means support is not listed; do not infer it. Full signatures, platform-specific availability, URLs, dates, and hashes: [api-availability.json](api-availability.json). Read only the matching entry when needed.

Existing project: retain its target. New iOS/iPadOS project with no target: propose **26**, the previous released major, as a skill default. [iOS 27 shipped September 14, 2026](https://developer.apple.com/news/releases/?id=09142026a). Refresh this dated assumption for a later release; use the previous shipped release, not blind arithmetic across Apple's version-number changes.

Gate newer APIs with `if #available` and a usable fallback. A modifier's availability does not establish every enum case's support or behavior in every context.

## Tabs and search

| API / specific overload | iOS | macOS | Use |
|---|---:|---:|---|
| [`Tab.init(role:content:)`](https://developer.apple.com/documentation/swiftui/tab/init(role:content:)) | 18.0 | 15.0 | Search tab using a semantic role, not a manually placed magnifier. |
| [`Tab.init(value:role:content:)`](https://developer.apple.com/documentation/swiftui/tab/init(value:role:content:)) | 18.0 | 15.0 | Search tab participating in programmatic selection. |
| [`TabRole.search`](https://developer.apple.com/documentation/swiftui/tabrole/search) | 18.0 | 15.0 | Search role predates the iOS 26 floating tab appearance. |
| [`View.tabViewBottomAccessory(content:)`](https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(content:)) | 26.0 | — | Persistent compact content above or beside the tab bar. |
| [`View.tabViewBottomAccessory(isEnabled:content:)`](https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(isenabled:content:)) | 26.1 | — | Enable/disable accessory without replacing the surrounding hierarchy. |
| [`EnvironmentValues.tabViewBottomAccessoryPlacement`](https://developer.apple.com/documentation/swiftui/environmentvalues/tabviewbottomaccessoryplacement) | 26.0 | 26.0 | Adapt the accessory to inline versus expanded placement. |
| [`View.tabBarMinimizeBehavior(_:)`](https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:)) | 26.0 | 26.0 | Configure tab-bar minimization; nonautomatic cases are platform-specific. |
| [`View.searchToolbarBehavior(_:)`](https://developer.apple.com/documentation/swiftui/view/searchtoolbarbehavior(_:)) | 26.0 | 26.0 | Control toolbar search-field expansion behavior. |
## Glass and content under chrome

| API / specific overload | iOS | macOS | Use |
|---|---:|---:|---|
| [`View.glassEffect(_:in:)`](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:)) | 26.0 | 26.0 | Custom functional glass surface; do not apply to every content card. |
| [`GlassEffectContainer.init(spacing:content:)`](https://developer.apple.com/documentation/swiftui/glasseffectcontainer/init(spacing:content:)) | 26.0 | 26.0 | Coordinate neighboring glass surfaces and morphing. |
| [`View.glassEffectID(_:in:)`](https://developer.apple.com/documentation/swiftui/view/glasseffectid(_:in:)) | 26.0 | 26.0 | Stable identity for a glass surface within a namespace. |
| [`View.glassEffectUnion(id:namespace:)`](https://developer.apple.com/documentation/swiftui/view/glasseffectunion(id:namespace:)) | 26.0 | 26.0 | Combine related glass shapes into a unified surface. |
| [`View.glassEffectTransition(_:)`](https://developer.apple.com/documentation/swiftui/view/glasseffecttransition(_:)) | 26.0 | 26.0 | Choose transition behavior for glass identity changes. |
| [`PrimitiveButtonStyle.glass`](https://developer.apple.com/documentation/swiftui/primitivebuttonstyle/glass) | 26.0 | 26.0 | Standard glass button styling. |
| [`PrimitiveButtonStyle.glassProminent`](https://developer.apple.com/documentation/swiftui/primitivebuttonstyle/glassprominent) | 26.0 | 26.0 | Prominent glass button styling for the primary action. |
| [`Glass.clear`](https://developer.apple.com/documentation/swiftui/glass/clear) | 26.0 | 26.0 | Clear glass over visually rich content, with legibility checks. |
| [`Glass.interactive(_:)`](https://developer.apple.com/documentation/swiftui/glass/interactive(_:)) | 26.0 | 26.0 | Interactive response on a custom glass surface. |
| [`View.backgroundExtensionEffect()`](https://developer.apple.com/documentation/swiftui/view/backgroundextensioneffect()) | 26.0 | 26.0 | Extend content beneath adjacent system surfaces. |
| [`View.scrollEdgeEffectStyle(_:for:)`](https://developer.apple.com/documentation/swiftui/view/scrolledgeeffectstyle(_:for:)) | 26.0 | 26.0 | Configure edge separation where content scrolls beneath chrome. |
## Toolbars

| API / specific overload | iOS | macOS | Use |
|---|---:|---:|---|
| [`ToolbarSpacer.init(_:placement:)`](https://developer.apple.com/documentation/swiftui/toolbarspacer/init(_:placement:)) | 26.0 | 26.0 | Separate groups of toolbar items. |
| [`ToolbarContent.sharedBackgroundVisibility(_:)`](https://developer.apple.com/documentation/swiftui/toolbarcontent/sharedbackgroundvisibility(_:)) | 26.0 | 26.0 | Control shared toolbar backgrounds for exceptional custom content. |
| [`ToolbarContent.visibilityPriority(_:)`](https://developer.apple.com/documentation/swiftui/toolbarcontent/visibilitypriority(_:)) | 27.0 | 26.1 | Choose which toolbar items overflow first. |
| [`ToolbarOverflowMenu.init(content:)`](https://developer.apple.com/documentation/swiftui/toolbaroverflowmenu/init(content:)) | 27.0 | — | Commands that always belong in the overflow menu. |
| [`View.toolbarOverflowMenu(content:)`](https://developer.apple.com/documentation/swiftui/view/toolbaroverflowmenu(content:)) | 27.0 | — | Provide overflow menu commands from a view. |
| [`ToolbarItemPlacement.topBarPinnedTrailing`](https://developer.apple.com/documentation/swiftui/toolbaritemplacement/topbarpinnedtrailing) | 27.0 | — | Prefer keeping a trailing item visible; active search can still push it into overflow when space runs out. |
| [`View.toolbarMinimizationBehavior(_:for:)`](https://developer.apple.com/documentation/swiftui/view/toolbarminimizationbehavior(_:for:)) | 27.0 | 27.0 | Minimize selected bars during scrolling. |
| [`View.toolbarMinimizationSafeAreaAdjustment(_:for:)`](https://developer.apple.com/documentation/swiftui/view/toolbarminimizationsafeareaadjustment(_:for:)) | 27.0 | 27.0 | Choose whether safe areas follow minimizing bars. |
| [`ToolbarContent.contentMarginsRemoved(_:)`](https://developer.apple.com/documentation/swiftui/toolbarcontent/contentmarginsremoved(_:)) | 27.0 | 27.0 | Remove default margins from a particular toolbar item. |
| [`ToolbarPlacement.statusBar`](https://developer.apple.com/documentation/swiftui/toolbarplacement/statusbar) | 27.0 | — | Control status-bar visibility with toolbar APIs. |
| [`View.toolbarVisibility(_:for:)`](https://developer.apple.com/documentation/swiftui/view/toolbarvisibility(_:for:)) | 18.0 | 15.0 | Set toolbar visibility for selected placements. |
## Navigation, presentation, layout

| API / specific overload | iOS | macOS | Use |
|---|---:|---:|---|
| [`NavigationStack`](https://developer.apple.com/documentation/swiftui/navigationstack) | 16.0 | 13.0 | Hierarchical navigation with a path when needed. |
| [`NavigationSplitView`](https://developer.apple.com/documentation/swiftui/navigationsplitview) | 16.0 | 13.0 | Adaptive sidebar/content/detail navigation. |
| [`View.navigationDestination(for:destination:)`](https://developer.apple.com/documentation/swiftui/view/navigationdestination(for:destination:)) | 16.0 | 13.0 | Map typed navigation values to destinations. |
| [`View.navigationTransition(_:)`](https://developer.apple.com/documentation/swiftui/view/navigationtransition(_:)) | 18.0 | 15.0 | Configure supported navigation transitions. |
| [`NavigationTransition.zoom(sourceID:in:)`](https://developer.apple.com/documentation/swiftui/navigationtransition/zoom(sourceid:in:)) | 18.0 | — | Zoom from a matching source rather than inventing a custom transition. |
| [`View.matchedTransitionSource(id:in:)`](https://developer.apple.com/documentation/swiftui/view/matchedtransitionsource(id:in:)) | 18.0 | 15.0 | Identify the source view for a navigation transition. |
| [`View.sheet(item:onDismiss:content:)`](https://developer.apple.com/documentation/swiftui/view/sheet(item:ondismiss:content:)) | 13.0 | 10.15 | Present an identifiable item while its optional binding is nonnil. |
| [`View.presentationDetents(_:)`](https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:)) | 16.0 | 13.0 | Offer meaningful sheet heights; ensure contents fit. |
| [`View.presentationBackgroundInteraction(_:)`](https://developer.apple.com/documentation/swiftui/view/presentationbackgroundinteraction(_:)) | 16.4 | 13.3 | Control whether content behind a sheet remains interactive. |
| [`View.interactiveDismissDisabled(_:)`](https://developer.apple.com/documentation/swiftui/view/interactivedismissdisabled(_:)) | 15.0 | 12.0 | Prevent accidental dismissal only when task state warrants it. |
| [`View.searchable(text:placement:prompt:) [LocalizedStringResource]`](https://developer.apple.com/documentation/swiftui/view/searchable(text:placement:prompt:)) | 16.0 | 13.0 | Native search field with appropriate scope and states. |
| [`View.safeAreaInset(edge:alignment:spacing:content:) [HorizontalEdge]`](https://developer.apple.com/documentation/swiftui/view/safeareainset(edge:alignment:spacing:content:)) | 15.0 | 12.0 | Place controls while reserving content space. |
| [`View.contentShape(_:eoFill:)`](https://developer.apple.com/documentation/swiftui/view/contentshape(_:eofill:)) | 13.0 | 10.15 | Define actual interaction geometry independently of the glyph. |
## Accessibility and adaptive content

| API / specific overload | iOS | macOS | Use |
|---|---:|---:|---|
| [`View.accessibilityLabel(_:) [LocalizedStringResource]`](https://developer.apple.com/documentation/swiftui/view/accessibilitylabel(_:)) | 16.0 | 13.0 | Accessible name; avoid duplicating a standard control's semantics. |
| [`View.accessibilityValue(_:) [LocalizedStringResource]`](https://developer.apple.com/documentation/swiftui/view/accessibilityvalue(_:)) | 16.0 | 13.0 | Expose the current value or state to assistive technology. |
| [`View.accessibilityElement(children:)`](https://developer.apple.com/documentation/swiftui/view/accessibilityelement(children:)) | 13.0 | 10.15 | Choose grouping without hiding child actions. |
| [`View.accessibilitySortPriority(_:)`](https://developer.apple.com/documentation/swiftui/view/accessibilitysortpriority(_:)) | 14.0 | 11.0 | Adjust reading order only when the default is incorrect. |
| [`View.accessibilityAdjustableAction(_:)`](https://developer.apple.com/documentation/swiftui/view/accessibilityadjustableaction(_:)) | 13.0 | 10.15 | Support increment/decrement without a precision drag. |
| [`EnvironmentValues.accessibilityReduceMotion`](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion) | 13.0 | 10.15 | Choose a calmer transition while retaining meaning. |
| [`EnvironmentValues.accessibilityReduceTransparency`](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducetransparency) | 13.0 | 10.15 | Adapt custom translucent surfaces. |
| [`EnvironmentValues.colorSchemeContrast`](https://developer.apple.com/documentation/swiftui/environmentvalues/colorschemecontrast) | 13.0 | 10.15 | Read increased-contrast environment preference. |
| [`Font.custom(_:size:relativeTo:)`](https://developer.apple.com/documentation/swiftui/font/custom(_:size:relativeto:)) | 14.0 | 11.0 | Custom font scaled relative to a semantic text style. |
| [`ScaledMetric`](https://developer.apple.com/documentation/swiftui/scaledmetric) | 14.0 | 11.0 | Scale custom numeric geometry with Dynamic Type. |
| [`ViewThatFits`](https://developer.apple.com/documentation/swiftui/viewthatfits) | 16.0 | 13.0 | Choose the first child fitting available space. |
| [`View.containerRelativeFrame(_:alignment:)`](https://developer.apple.com/documentation/swiftui/view/containerrelativeframe(_:alignment:)) | 17.0 | 14.0 | Size relative to an actual container rather than device constants. |
| [`View.swipeActionsContainer()`](https://developer.apple.com/documentation/swiftui/view/swipeactionscontainer()) | 27.0 | 27.0 | Enable swipe actions in supported scrollable containers on SDK 27. |
| [`View.asyncImageURLSession(_:)`](https://developer.apple.com/documentation/swiftui/view/asyncimageurlsession(_:)) | 27.0 | 27.0 | Use a chosen URLSession for asynchronous image loading on SDK 27. |
| [`EnvironmentValues.dynamicTypeSize`](https://developer.apple.com/documentation/swiftui/environmentvalues/dynamictypesize) | 15.0 | 12.0 | Read the current Dynamic Type category; do not use a cap to conceal clipping. |
| [`UIFontMetrics.scaledFont(for:)`](https://developer.apple.com/documentation/uikit/uifontmetrics/scaledfont(for:)) | 11.0 | — | Scale a custom UIKit font, paired with adjustsFontForContentSizeCategory. |
| [`XCUIApplication.performAccessibilityAudit(for:_:)`](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:)) | 17.0 | 14.0 | Throwing UI-test audit; not a list-returning function or complete accessibility certification. |

## visionOS alternatives

| API / specific overload | visionOS | Use |
|---|---:|---|
| [`View.glassBackgroundEffect(displayMode:)`](https://developer.apple.com/documentation/swiftui/view/glassbackgroundeffect(displaymode:)) | 1.0 | Spatial glass background; use instead of unsupported `glassEffect`. |
| [`View.ornament(visibility:attachmentAnchor:contentAlignment:ornament:)`](https://developer.apple.com/documentation/swiftui/view/ornament(visibility:attachmentanchor:contentalignment:ornament:)) | 1.0 | Controls attached to a window, such as an ornament anchored to `.scene(.bottom)`. |

Glass background source reused from a hash-verified session cache; ornament source retrieved 2026-09-24. These APIs supply distinct spatial surfaces and placement, not drop-in equivalents for every Liquid Glass behavior.

## Traps worth remembering

- `Tab(role: .search)` is **18+**; its floating presentation changed in 26. The accessory's `isEnabled:` overload needs **26.1**, not 26.0. Read accessory placement inside its content.
- The SDK 27 API is **`toolbarMinimizationBehavior(_:for:)`**, type `ToolbarMinimizationBehavior`. Do not generate `toolbarMinimizeBehavior`. The tab API is separately `tabBarMinimizeBehavior(_:)`.
- Tab/toolbar minimization `.onScrollDown`, `.onScrollUp`, `.never` are iOS/iPadOS-specific; other listed platforms expose `.automatic`. Do not infer cases from the modifier's broad availability.
- Toolbar priority `.low`/`.high`: iOS 27, macOS 26.1; relative priority initializers need macOS 27. watchOS/tvOS/visionOS expose `.automatic`.
- The listed Liquid Glass effects, containers, identity/union/transition, and glass button styles **do not support visionOS**. Use the [visionOS alternatives](#visionos-alternatives). `navigationTransition` supports macOS; its `.zoom` style does not.
- The `searchable`, `accessibilityLabel`, and `accessibilityValue` rows name `LocalizedStringResource` overloads. Their minimum version is not the introduction date of the whole API family.

Migration and compatibility-key limits: [liquid-glass.md](liquid-glass.md). When documentation and a local reference disagree, inspect the actual declaration; do not guess a similarly named method.
