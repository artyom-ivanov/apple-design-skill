# Liquid Glass: multiplatform recipes and migration

Platform scope checked 2026-09-24. Core SwiftUI glass effects, containers, and button styles support **iOS/iPadOS, Mac Catalyst, macOS, tvOS, and watchOS 26+**. Related layout/toolbar APIs have their own availability; use [API availability](api-availability.md). visionOS uses the separate APIs below.

## Choose the surface

| Use | Prefer | Avoid |
|---|---|---|
| System navigation, tabs, toolbar | Native components; let the system supply glass | Extra glass/background over an already glass bar |
| Custom functional control | `.glassEffect(.regular, in: Capsule())` | Glass on every content card |
| Primary / secondary action | `.buttonStyle(.glassProminent)` / `.buttonStyle(.glass)` | Equal emphasis on all actions or a second glass effect over the style |
| Control over rich media | `.clear` after checking readability | Clear over arbitrary text-heavy backgrounds |
| Related custom surfaces | `GlassEffectContainer`, identity/union as needed | Independent overlapping glass layers |
| Content grouping | Standard materials or semantic surfaces | Converting content into navigation chrome |
| visionOS window surface / attached controls | `glassBackgroundEffect(displayMode:)` / `ornament(visibility:attachmentAnchor:contentAlignment:ornament:)`, both visionOS 1+; [API details](api-availability.md#visionos-alternatives) | Substituting unsupported `glassEffect` or iOS toolbar geometry |

[Materials](https://developer.apple.com/design/human-interface-guidelines/materials) permits transient glass in content controls such as slider/toggle interaction. For Clear over a **bright** background, Apple suggests considering a **35% dark dimming layer**; sufficiently dark content or AVKit's own dimming may need none. This is conditional legibility guidance, not a universal opacity token. User appearance preferences also change the result.

## Custom glass API map

- `glassEffect(_:in:)`: apply after layout/padding so the shape covers the intended surface; `.regular` balances separation and legibility.
- `.regular.tint(color).interactive()`: meaningful color and interaction response for a custom control. Prefer native button styles for ordinary buttons.
- `GlassEffectContainer(spacing:)`: coordinate neighboring effects; spacing influences when shapes merge during movement.
- `glassEffectID(_:in:)` + `@Namespace`: identity for morphing surfaces. `glassEffectUnion(id:namespace:)`: combine related shapes. `glassEffectTransition(_:)`: choose their transition behavior.
- `backgroundExtensionEffect()`: extend content beneath adjacent chrome; it is not a replacement for safe-area layout.
- `scrollEdgeEffectStyle(_:for:)`: separation where content scrolls beneath controls. Native bars handle their platform's edges; [Duo vertical bars](iphone-duo.md) have no default scroll-edge effect. Avoid a second opaque strip that fights system behavior.

[Applying Liquid Glass](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views) and [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) explain grouping and why glass-on-glass layering should be avoided. [Color](https://developer.apple.com/design/human-interface-guidelines/color) guides restrained, meaningful tint. Design rationale: [WWDC25 — Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/).

A pair of actions with one clear priority (enclosing view supplies callbacks):

```swift
GlassEffectContainer(spacing: 16) {
    HStack(spacing: 16) {
        Button("Save", action: save)
            .buttonStyle(.glassProminent)
        Button("More", systemImage: "ellipsis", action: showMore)
            .buttonStyle(.glass)
    }
}
```

## SDK 26 → 27 migration

1. Build with the intended SDK; inspect native bars first. Remove only custom backgrounds, shadows, or geometry that interfere with the system.
2. Keep content readable under scrolling chrome; test bright/dark media, overlap, resizing, large text, and action states.
3. Use iOS 26 tabs/accessories from [components.md](components.md). On 27, selectively add overflow/pinning/priority or `toolbarMinimizationBehavior(_:for:)`; gate them for a 26 minimum target.
4. Test Reduce Transparency, Increase Contrast, Reduce Motion, and user appearance choices. [iOS 26.1 added Clear/Tinted settings](https://support.apple.com/en-gb/123075). These are not the same as developer `.regular`/`.clear` variants; do not hardcode a settings path across releases.
5. Audit [UIDesignRequiresCompatibility](https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility). It is a **temporary** compatibility key, not a durable styling option. Apple says it is ignored when building for iOS/iPadOS/Mac Catalyst/macOS/tvOS 27+. The document describes SDK linking; do not assume a minimum deployment target of 26 preserves the escape hatch in an SDK 27 build. This is documentation-based guidance, not a runtime experiment.

Keep an intentional custom aesthetic if the user requests it; explain trade-offs and validate it. On visionOS, use its own materials and spatial guidance. On tvOS check focus, and on watchOS check glanceability and modal orientation.
