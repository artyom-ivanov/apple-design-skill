# Platforms and input methods

Read the target platform's section. A flow can retain its purpose across platforms, but geometry, navigation, density, and interactions depend on the device. Consult the relevant Apple page for exact measurements and new OS behavior.

## iOS

Design for both brief and sustained touch interactions, accessible primary actions, and a clear sense of place. Distinguish top-level tabs, hierarchical navigation, and temporary tasks. Check compact widths, the keyboard, long text, and returning from sheets/deep links. Use actual safe areas; extra device space does not mean more features are needed. New form factors require current device guidance and runtime checks when transitioning between available sizes.

Source: [Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios).

For **iPhone Duo**, read [iphone-duo.md](iphone-duo.md): preserve the task across inner/outer displays and folds, respect reserved regions, and let system navigation adapt to vertical bars. Ordinary iPhone bottom-bar assumptions do not apply to every pose.

## iPadOS

Design for resizable windows, multiple windows, and different inputs: touch, keyboard, pointer, and Pencil where relevant. A sidebar/split view can show structure and detail together; preserve selection and access to sections as the window shrinks. Do not determine layout solely from device name or orientation. Check keyboard commands, the menu bar, drag and drop, and contextual actions where they support the task. Avoid simply stretching iPhone rows across a larger screen.

Sources: [Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados), [Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking), [Windows](https://developer.apple.com/design/human-interface-guidelines/windows).

## macOS

Organize work around windows, menus, and commands. Account for keyboard navigation, shortcuts, pointer input, focus, selection, contextual menus, undo, and multiple documents/windows when the product needs them. Sidebars and toolbars can preserve context during dense workflows. Prefer state local to a particular window over global assumptions about one active screen. Do not automatically transfer full-screen mobile sheets, touch spacing, or iOS Dynamic Type behavior to the Mac; check legibility and accessibility using macOS conventions and tools.

Source: [Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos).

## watchOS

Prioritize the most useful information and a short action. Support quick glances, the Digital Crown, and interruption; reduce lengthy input or move it to a suitable context. Smart Stack widgets and complications should show current state rather than a miniature full interface. Check legibility on the smaller screen, large text, contrast, action accessibility, and applicable Always On behavior. Choose watch-specific typography and components.

Sources: [Designing for watchOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-watchos), [Digital Crown](https://developer.apple.com/design/human-interface-guidelines/digital-crown), [Complications](https://developer.apple.com/design/human-interface-guidelines/complications).

## tvOS

Design for viewing at a distance and sequential focus movement with a remote/controller. Each interactive element needs clear focused/selected states and predictable neighbors; preserve the user's place on return. Do not use iPhone touch-target sizing as the sole metric. Check focus scaling, text, overscan/safe areas, remote Back/Menu behavior, and input without a keyboard. Verify text-scaling support against the OS/SDK: current Typography HIG includes tvOS, but that does not establish availability on older targets.

Sources: [Designing for tvOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-tvos), [Focus and selection](https://developer.apple.com/design/human-interface-guidelines/focus-and-selection), [Remotes](https://developer.apple.com/design/human-interface-guidelines/remotes).

## visionOS

Start with a window unless the task needs a spatial or immersive environment. Choose a volume or immersion for a concrete benefit while preserving comfort, control, and awareness of surroundings. Eye and hand input needs distinguishable shapes, spacing between centers, hover feedback, and system hit regions. Do not pack many small adjacent targets into a window simply because they fit. Controls in ornaments can separate actions from content. Do not mechanically transfer iOS Dark Mode behavior: visionOS materials adapt to the surroundings. Check comfort in physical space, depth, occlusion, and alternative input.

Sources: [Designing for visionOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-visionos), [Spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout), [Eyes](https://developer.apple.com/design/human-interface-guidelines/eyes), [Ornaments](https://developer.apple.com/design/human-interface-guidelines/ornaments).

For immersion, choose Shared Space versus Full Space and an appropriate immersion style from the task. Let people intentionally enter and exit, retain orientation through transitions, and interact without requiring movement. Account for surroundings, passthrough, tracking interruptions, and comfort. Read [Immersive experiences](https://developer.apple.com/design/human-interface-guidelines/immersive-experiences) before prescribing spatial limits.

## Multiple platforms

Preserve entity names, command meanings, and data. Define the navigation shell, density, input/focus, presentation, and state restoration separately for each platform. Shared SwiftUI code does not guarantee equally good UX. Do not add another platform unless it is part of the task.
