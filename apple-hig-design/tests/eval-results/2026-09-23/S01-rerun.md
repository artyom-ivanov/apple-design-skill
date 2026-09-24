Create a “Next Workout” widget for quickly checking today's plan and opening the right session.

Use a native Smart Stack widget family and its actual container size, adapting across watches. Keep a calm, glanceable hierarchy: workout symbol, “Outdoor Run,” then “30 min · Easy pace.” Use native watch typography and one activity accent; omit charts and secondary metrics.

Tapping opens that workout's preparation screen; starting remains explicit. For any separate interactive control, aim for a comfortable 44×44 pt area. The bundled Apple watchOS guidance lists 28×28 pt as the minimum, not the preferred size. Verify spacing and actual hit regions.

States:

- **Planned:** show today's workout and duration.
- **Active:** show “In Progress” and one reliable metric; tap resumes the workout screen.
- **No plan:** offer “Choose a Workout.”
- **Stale data:** retain useful cached information and indicate freshness; avoid suggesting live updates you cannot provide.

Check smaller watches, large text, VoiceOver, contrast, privacy, and tap destinations. Device and refresh-behavior checks are `not_run`. Based on bundled guidance verified 2026-09-23: [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets), [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility).
