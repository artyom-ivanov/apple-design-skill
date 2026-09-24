# Foundations: practical defaults

Snapshot: 2026-09-23. Values below are platform-specific guidance, not universal lint rules.

## Layout and hit areas

Use container width, safe areas, readable width, and keyboard avoidance rather than device constants. Let backgrounds extend under chrome while primary content and actions stay reachable. A project may use a 4/8 pt spacing scale; Apple does not mandate one universal grid or card radius. [Layout](https://developer.apple.com/design/human-interface-guidelines/layout).

[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) distinguishes control sizes (pt):

| Platform | Default | Minimum |
|---|---:|---:|
| iOS / iPadOS | 44×44 | 28×28 |
| macOS | 28×28 | 20×20 |
| tvOS | 66×66 | 56×56 |
| visionOS | 60×60 | 28×28 |
| watchOS | 44×44 | 28×28 |

[Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) separately recommends a 44×44 pt hit region, or 60×60 in visionOS. Its Mini/Small/Regular/Large/Extra large **28/32/44/52/64 pt table is visionOS-specific**, not iOS button geometry. Prefer comfortable defaults; account for neighbors and input method before applying minimums. A stricter project policy remains project policy.

Expand the **button label's layout and hit shape**, not the glyph:

```swift
Button(action: goBack) {
    Image(systemName: "chevron.backward")
        .frame(minWidth: 44, minHeight: 44)
        .contentShape(Rectangle())
}
.buttonStyle(.plain)
.accessibilityLabel("Back")
```

Prefer the system navigation-back control when applicable. In UIKit, give `UIButton` adequate bounds while retaining the image's intended size. Verify actual taps and nonoverlapping targets; `contentShape` alone does not enlarge layout. A small screenshot glyph cannot establish the hit region. [contentShape](https://developer.apple.com/documentation/swiftui/view/contentshape(_:eofill:)).

## Typography: iOS/iPadOS default Dynamic Type

[Typography](https://developer.apple.com/design/human-interface-guidelines/typography), **Large (default)** category; size/leading in pt. Use the style API, not these numbers as fixed fonts.

| SwiftUI style | Size / leading | Weight |
|---|---:|---|
| `.largeTitle` | 34 / 41 | Regular |
| `.title` | 28 / 34 | Regular |
| `.title2` | 22 / 28 | Regular |
| `.title3` | 20 / 25 | Regular |
| `.headline` | 17 / 22 | Semibold |
| `.body` | 17 / 22 | Regular |
| `.callout` | 16 / 21 | Regular |
| `.subheadline` | 15 / 20 | Regular |
| `.footnote` | 13 / 18 | Regular |
| `.caption` | 12 / 16 | Regular |
| `.caption2` | 11 / 13 | Regular |

SwiftUI: `.font(.body)`, `.font(.custom("BrandFont", size: 17, relativeTo: .body))`, `@ScaledMetric(relativeTo:)` for related dimensions. UIKit: preferred text styles, `UIFontMetrics` for custom fonts, `adjustsFontForContentSizeCategory = true`. Allow wrapping and horizontal-to-vertical reflow; do not cap Dynamic Type to hide clipping. Check default and large accessibility sizes. macOS text scaling is not iOS Dynamic Type; use its platform guidance.

## Semantic color roles

Use roles and appearance variants instead of freezing system HEX values. Brand colors remain valid when tested. [Color](https://developer.apple.com/design/human-interface-guidelines/color), [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode).

| Role | UIKit token | SwiftUI on iOS |
|---|---|---|
| Main / supporting text | `label` / `secondaryLabel` | `.foregroundStyle(.primary / .secondary)` |
| Lower emphasis | `tertiaryLabel` / `quaternaryLabel` | Hierarchical foreground style, or explicit UIKit color |
| Plain surfaces, layered | `systemBackground`, `secondarySystemBackground`, `tertiarySystemBackground` | `Color(uiColor: ...)` |
| Grouped surfaces, layered | `systemGroupedBackground`, `secondarySystemGroupedBackground`, `tertiarySystemGroupedBackground` | `Color(uiColor: ...)` |
| Control fills | `systemFill` and secondary/tertiary/quaternary variants | Appropriate system material/style or `Color(uiColor: ...)` |
| Dividers | `separator` / `opaqueSeparator` | `Divider()` or explicit color |
| Links / placeholder | `link` / `placeholderText` | Native link/text-field styling |
| Interactive accent | App tint / semantic action asset | `.tint(...)` |

Do not use low-emphasis roles for critical text just because they are system colors. Compare actual composited foreground/background. Glass, photos, and gradients need multiple rendered states. The Accessibility contrast table uses 4.5:1 and 3:1 depending on text size/weight and discusses Increase Contrast; choose the applicable row before setting a threshold. Do not confuse Apple pt with CSS units. `contrast.swift` measures opaque sRGB pairs only; 4.478 does not pass 4.5 after rounding.

## Semantics, motion, and localization

**Inclusion goes beyond accessibility.** Review assumptions in profile fields, examples, imagery, humor, and family/account models. Avoid requiring personal characteristics the task does not need; check whether intended audiences understand and recognize themselves in the experience. [Inclusion](https://developer.apple.com/design/human-interface-guidelines/inclusion).

English casing map (checked 2026-09-24): [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons), [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts), [Writing](https://developer.apple.com/design/human-interface-guidelines/writing).

| Text | Casing and punctuation | Example |
|---|---|---|
| Button label, including alert actions | Title style; no ending punctuation | “Add to Cart” |
| Alert title: sentence fragment | Title style; no ending punctuation | “Unable to Save” |
| Alert title: complete sentence | Sentence style; appropriate ending punctuation | “The file could not be saved.” |
| Alert message | Complete sentences, sentence style, appropriate punctuation | “Check your connection and try again.” |
| Other headings, descriptions, helper text | Follow the product's consistent style per element type; sentence style suits explanatory prose. This is a copywriting default, not a universal HIG mandate | “Choose where to save your files.” |

Localize casing; preserve user-authored text and deliberate product style.

- Check accessible name, role, value/state, grouping, focus order, and alternate activation. Native components may supply labels implicitly. [VoiceOver](https://developer.apple.com/design/human-interface-guidelines/voiceover).
- Motion should explain change; offer a calmer equivalent under Reduce Motion. State must also be understandable without sound/haptics. [Motion](https://developer.apple.com/design/human-interface-guidelines/motion), [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics).
- Use leading/trailing layout, localized plurals/formats, and flexible widths. Mirror directional navigation where appropriate, not photos/logos automatically. [Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left).
- Prefer familiar SF Symbols for standard actions; custom brand/content artwork is valid. Check symbol availability, rendering mode, scale, and meaning. Decorative images and informative images need different semantics. [SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols), [Images](https://developer.apple.com/design/human-interface-guidelines/images).
