# iPhone Duo: displays, folding, and resizable scenes

Verified 2026-09-24. This is an iPhone adaptation, not an iPad interface selected by device name. Preserve the existing deployment target; gate new APIs. Full-screen edge-to-edge layout and automatic vertical bars require building with the **iOS 27.1 SDK**, available through **Xcode 27.1 beta** at this snapshot. Older builds still run with compatibility sizing. This snapshot was reviewed with Xcode 27.0 installed; new API compilation and Duo runtime checks were not run. [Preparation](https://developer.apple.com/videos/play/tech-talks/111461/), [release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes).

## Layout and navigation

- Design one continuous task across the compact outer and larger inner display. Preserve selection, navigation, drafts, scroll position, and ongoing work across opening/closing; expose the same functionality. Let split navigation collapse or reveal another hierarchy level. Use actual container/scene geometry and both size classes, never a hardcoded screen size or an “iPhone means narrow” branch. [HIG](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo).
- Native controls become **vertical on the outer display and inner landscape**; inner portrait retains horizontal bars. In Split View multitasking, controls sit at each app's outer edge; the left app's controls can be on the left. Hardware-aligned bars do not switch sides for RTL. Respect each inset independently; do not mirror or double one side's padding. [HIG](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo).
- Use bars supplied by navigation containers. Order Back/Close, then prominent completion actions, then related groups. Supply both title and symbol so the system chooses a representation; retain meaningful standalone text horizontally. Prioritize frequent actions/status, consolidate system overflow, and avoid manual fixed spacers. Vertical bars have no default scroll-edge effect; test their Reduce Transparency background. Inspectors/sidebar columns and centered inner-display sheets retain horizontal bars. [Bars](https://developer.apple.com/videos/play/tech-talks/111462/).

## Fold, cameras, and orientation

Safe areas protect foreground controls; backgrounds may extend beyond them. Reserved regions add fold divisions and camera occlusions. The outer camera is always an obstruction; the inner camera becomes one when active. Prefer standard adaptive containers. For custom layouts, move only affected controls/contextual content, keeping related elements together; continuous feeds/articles need not jump away from the fold. Arrangement views coordinate two content regions; navigation containers belong outside them. Use region/layout APIs for layout, not raw hinge-angle thresholds. [Adaptive layouts](https://developer.apple.com/videos/play/tech-talks/111463/), [preparation documentation](https://developer.apple.com/documentation/technologyoverviews/preparing-your-app-for-iphone-duo).

The outer display follows normal supported-orientation behavior; the inner display does not restrict available geometry to that mask. `UIRequiresFullScreen` compatibility may scale orientation-restricted content but still cannot prevent open/close resizing or guarantee full-screen presentation. Treat supported orientations as configuration to test, not a layout classifier. [Preparation, 2:46–5:01](https://developer.apple.com/videos/play/tech-talks/111461/).

## Scenes and multitasking

Support side-by-side apps and video/app stacking through scene geometry. Multiple app instances can be created on the inner display; creation is unavailable on the outer display, so handle failed scene requests. Keep document data shared where appropriate and navigation/editing state scoped to its scene. Scene accessories are optional, dynamically available experiences; do not assume both displays always host independent full app windows. Camera accessories require the appropriate active capture/full-screen inner-display conditions. [Displays and scenes](https://developer.apple.com/videos/play/tech-talks/111464/).

## Verified API starting points

These declarations were checked in Apple documentation; full signatures and platform metadata are in [api-availability.json](api-availability.json). SDK 27.0 compilation is **not** evidence for 27.1 APIs.

| API | iOS minimum | Use |
|---|---:|---|
| [`defaultTabBarPlacement(_:)`](https://developer.apple.com/documentation/swiftui/view/defaulttabbarplacement(_:)) | 27.0 | With `.sidebarAdaptable`, prefer a sidebar; this modifier has no effect on iPadOS |
| [`axisBehavior(_:)`](https://developer.apple.com/documentation/swiftui/toolbarcontent/axisbehavior(_:)) | 27.1 | Custom toolbar item's supported axis |
| [`toolbarVerticalEdge`](https://developer.apple.com/documentation/swiftui/environmentvalues/toolbarverticaledge) | 27.1 | Current vertical-bar edge |
| [`toolbarVerticalCompressionBehavior(_:)`](https://developer.apple.com/documentation/swiftui/view/toolbarverticalcompressionbehavior(_:)) | 27.1 | Prioritize tabs versus toolbar items |
| [`GeometryProxy.reservedRegions(kind:options:layoutDirectionBehavior:)`](https://developer.apple.com/documentation/swiftui/geometryproxy/reservedregions(kind:options:layoutdirectionbehavior:)) | 27.1 | Query actual divisions/occlusions |
| [`ArrangementView`](https://developer.apple.com/documentation/swiftui/arrangementview) | 27.1 | Adaptive split/overlay content |

UIKit: [`UIView.reservedRegions(kind:options:)`](https://developer.apple.com/documentation/uikit/uiview/reservedregions(kind:options:)) and [`UIArrangementViewController`](https://developer.apple.com/documentation/uikit/uiarrangementviewcontroller), both iOS 27.1. Check other platforms individually.

## Verification

In Xcode 27.1 Device Hub, exercise closed portrait/landscape, open portrait/landscape, book/tabletop partial folds, and transitions during editing, selection, scrolling, and presentation. Check Split View on **both sides**, stacked video, keyboard/overflow, camera activation, RTL, large text, and Reduce Transparency. Verify state continuity, reachable actions, fold clearance, and correct scene/accessory availability. Record SDK/runtime, pose, geometry, action, and evidence. These checks are a plan; none were executed here. Beta simulator limitations include most app extensions and StandBy; consult the current release notes.
