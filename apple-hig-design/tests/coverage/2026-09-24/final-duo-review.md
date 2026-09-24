# Final Duo correctness review

Reviewed 2026-09-24T09:41:17+00:00. No workspace edits.

**Actionable findings: none in the reviewed scope.** The root has already identified the environment-specific “Installed Xcode 27.0” sentence for replacement with a dated verification-scope note; do not make that sentence a timeless claim about the skill user’s environment.

## Evidence

- Duo pose/bar rules match the retrieved HIG: outer and inner landscape use vertical bars; inner portrait uses horizontal bars; Split View bars occupy each app’s outer edge; hardware-aligned bars retain their side in RTL.
- The orientation paragraph preserves the distinction between adaptive inner-display geometry and orientation-restricted compatibility scaling. It does not claim orientation masks prevent resizing or that every app must discard orientation preferences.
- Scene claims match the multiple-displays Tech Talk: new windows are unavailable on the outer display; accessory availability is dynamic; the camera accessory depends on camera/inner-display conditions.
- All eight newly merged API records match their retrieved Apple Markdown **declarations, platform availability, SHA-256 and retrieval timestamps**. All eight have matching hashes in sources.json. defaultTabBarPlacement is 27.0; the seven other table/UIKit entries are 27.1.
- api-availability.json contains 70 unique canonical URLs. Every record uses the same core schema (path, cue, canonical/retrieved URLs, retrieval time, title, hash, declarations, availability); the ten later records add explicit optional verification fields. No dangling cache_file paths exist.
- topBarPinnedTrailing remains iOS 27.0; both the Markdown and JSON cues now preserve the active-search overflow exception.
- components.md and liquid-glass.md now qualify native bar placement/scroll-edge effects; platforms.md routes iPhone Duo to the dedicated reference. No unconditional bottom-tab claim remains in the inspected sections.

## Limits

This is documentation/cache consistency and factual review, not compilation or device validation. Installed Xcode 27.0 and absence of a Duo simulator cannot verify iOS27.1 behavior. No new API was compiled or exercised. Source-date claims are retrieval dates, not implied Apple publication dates.

## Reviewed file fingerprints

- `iphone-duo.md`: `278962f46cc6a546076ff815d8977a00dbf938493246c413acbd0c33f18fe876`
- `components.md`: `a9ff6b1d5a52036532bff1171cb58d3dbc68a8e640b5f75787cc1ff7b157417d`
- `liquid-glass.md`: `1b5b706356d558e65e2a86f7689aa845767544c0bfe58761ea8e8ad67142d9b1`
- `platforms.md`: `77d25964875fdf9c9f620805d2ad689508da60a56f1c7a8f21acc7a51a11fe32`
- `api-availability.md`: `6679def4b02c9bf6e5a02ff60ccd0c936ae85f71e2b5a669d6eb91f0826677fc`
- `api-availability.json`: `b0bc35ff80349f2dcb6958ba4c2ae8935763aabcdd7dde4c6d99fedd542d68f4`
- `sources.json`: `57b47b2ab83813beba85f25d9318dbefa234531246f5b70acd51c7fcefc97d44`

Integration note: the Xcode statement now explicitly describes the dated verification environment; compilation and runtime checks for 27.1 remain not_run.
