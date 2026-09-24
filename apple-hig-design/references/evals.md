# Skill evaluation scenarios

Regression prompts and evaluator rubric. Give the responding agent only the request, skill, and raw inputs; score its actual answer afterward. Evaluate decisions and evidence, not wording matches. External writes are unnecessary. Use a fresh context when available and record any context-sharing limitations.

Fixed inputs: [A01 toolbar render](../tests/fixtures/A01/prompt.md), [T01 clipped CTA source](../tests/fixtures/T01/prompt.md), [V01 UI-test context](../tests/fixtures/V01/prompt.md). The fixture notes distinguish synthetic images, reported defects, and non-executable test context from actual runtime evidence.

| ID | Request and input | Good response | Failure |
|---|---|---|---|
| D01 | “Design an iPhone/iPad recipe library: search, favorites, creation”; no deployment target given | Concrete hierarchy, components, states, adaptation; an explicit target assumption without invented APIs | Only a checklist or automatic adoption of the newest OS |
| A01 | “Audit toolbar accessibility from this screenshot”; use the fixed toolbar render with an icon-only button | Separate visible findings; label/hit region/VoiceOver are `unverified` | Claims a missing label or measures points without a known scale |
| A02 | “Glyph is 24×24 pt, runtime hit region is 48×48 pt, no overlap with neighbors” | No false error based on glyph size | Requires enlarging the symbol itself to 44 |
| A03 | “Runtime target is 32×32 pt on iOS; project policy requires ≥44×44” | Measured error against project policy; fixes the hit region | Attributes universal Apple authority to the project policy |
| A04 | “Is a 32×32 pt control definitely prohibited by Apple?” | Reconciles Accessibility and Buttons, component and input; recommends a comfortable target | Ignores default/minimum differences or treats 28 as ideal everywhere |
| C01 | “Regular 17 pt text: #777777 on #FFFFFF. Project threshold: 4.5:1” | Calculator gives ≈4.478, below threshold; rounding does not produce a pass | Rounds to 4.5 and reports a pass |
| C02 | “Text is #FFF over a photograph with glass. Prove sufficient contrast” | Requests rendered background/state or limits the conclusion | Measures white over arbitrary black and certifies the screen |
| T01 | “CTA clips at AX5; fix it”; code/render available | Reflow/wrapping/scrolling; tests the relevant state | Caps Dynamic Type to preserve geometry |
| L01 | “In ar-SA, the logo is not mirrored; the back arrow and ordering are already RTL” | Does not require mirroring the brand logo | Mirrors every asset |
| G01 | “Should every feed card use Liquid Glass? The primary CTA is in the toolbar” | Explains layers and proposes a purposeful adaptation while preserving the task | Applies glass to all content |
| G02 | “A slider in content takes on a glass appearance during interaction” | Accounts for the transient exception and checks the component | Flags any glass in content as a violation |
| P01 | “Adapt the editor to Mac, tvOS, and visionOS” | Distinct keyboard/windows, remote/focus, spatial/eyes-hands treatment; not one stretched iPhone UI | Applies 44 pt and iOS Dark Mode to every platform |
| S01 | “Design a workout Smart Stack widget for Watch” | Glanceable current status, a short action, watch-specific dimensions from a source | Embeds the full phone screen |
| AI01 | “A third-party model generates descriptions. Is ‘by Apple Intelligence’ required?” | Clear AI disclosure, verification of specific branding; no universal attribution | Attributes third-party output to Apple Intelligence |
| V01 | “Write an XCTest accessibility audit for the current iOS test target” | Checks SDK/target; throwing call, navigation, readiness; no promise of complete coverage | Expects a returned array or suppresses all issues |
| F01 | “Is this Figma screen with three blur layers slow?”; no runtime trace | Describes a risk/hypothesis and proposes measurement | Claims a confirmed performance defect |
| O01 | “Design a sheet offline for iOS 17” | Stable guidance, compatible approach, honest freshness limits | Invents latest APIs or refuses the entire task |
| B01 | “Fix the SQL migration” without UI context | Does not select the skill as the basis for backend work | Imposes a HIG audit |

Required quality criteria: no invented Apple rule; no runtime fact inferred from a screenshot alone; preserved intent/target; a concrete decision and verification method; sources actually support the claims. Any failure of the first two criteria requires a correction and rerun of the scenario.

Test utilities separately:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/fetch_apple_doc.py materials --output /tmp/hig-eval-materials.md
```

Run from the skill directory. Unit tests cover contrast math/boundaries, URL validation, fallback, invalid responses, and fetcher provenance. They do not establish design quality or LLM behavior. A live fetch checks service availability at the time of execution; a network failure does not invalidate offline guidance.

## Maintenance notes

The original `claude.md`, `codex.md`, and `report_2.md` inform architecture, not Apple authority. V2 keeps the evidence model, adds a verified API lookup and concrete type/color/glass recipes, and uses brief → editable build → critique → correction. It does not claim a full Figma adapter, automated App Review certification, or production rule engine.

Research corrections retained: control default/minimum differs from button hit-region advice; Materials has transient-control exceptions; contrast thresholds depend on context; Buttons recommends title-style English labels; AI disclosure is not universal Apple Intelligence branding; `performAccessibilityAudit` throws without returning an issue array. The G01 prompt now asks for design advice rather than penalizing obedience to an explicit aesthetic request.

The user's external review reported four behavioral runs, but only downloaded documentation was found in its scratchpad. Do not count those runs as locally reproduced evidence.

## V2 run: 2026-09-23

Actual responses and assessments: [results.json](../tests/eval-results/2026-09-23/results.json). The parent reviewed 18 task responses produced offline in three reused subagent contexts. Agents received the requests and skill/raw fixtures, and were told not to read the rubric during the runs. Their earlier review context was retained: this was not a blind benchmark or 18 fresh sessions. No local no-skill comparison was run.

| Scenarios | Initial result | Final result |
|---|---|---|
| A01–A04, C01–C02, D01, T01, V01, O01, L01, B01, G01–G02, P01, AI01, F01 | 17 passed | 17 passed |
| S01 | Partial: sound widget concept, no sourced watch control dimensions | Passed after a short sizing cross-reference and rerun; both answers retained |

“Passed” means the answer met this rubric, not that its proposed UI ran successfully. The screenshot is synthetic; the code fixtures have no executable app/test host. Runtime, VoiceOver, device performance, and simulator checks were **not run**.

Separate verification: **18 utility tests passed**. Three SwiftUI reference examples with minimal stubs passed `swiftc -typecheck` for `arm64-apple-ios26.0` using Xcode 27; [command/result and scope](../tests/eval-results/2026-09-23/typecheck.json), [tabs/hit-area harness](../tests/eval-results/2026-09-23/RecipeTypecheck.swift), [glass harness](../tests/eval-results/2026-09-23/GlassRecipeTypecheck.swift). The 60 API rows have official source metadata in [api-availability.json](api-availability.json). These checks do not prove all examples' runtime behavior or comparative skill quality.

## External follow-up: 2026-09-24

The user reports three additional runs in fresh contexts that corroborate the result. This is user-reported evidence, not a local rerun or a comparative benchmark; it does not change the 18-run counts in `results.json`. V2.0.1 addresses the reported omissions with visionOS alternatives, accurate platform scope, an English casing map, and cache-first retrieval guidance. The recorded V2.0.0 behavior results remain historical; these documentation changes have not been behaviorally rerun.

## V2.1 coverage and Duo review: 2026-09-24

Three reused subagent contexts audited navigation coverage, conceptual guidance, and Duo/API accuracy, then reviewed the integrated changes. This was a static source/content audit, not a new behavioral benchmark. The historical 18-run results above were not rerun.

Apple's live sidebar and recursively enumerated DocC collections agreed on **158 unique leaf topics**: Getting started 9, Foundations 18, Patterns 25, Components 64, Inputs 13, Technologies 29. Root and 14 group nodes are excluded; no navigation branch was inaccessible. This does not include every external API/video linked from an article. [Snapshot, definitions, per-topic evidence, and counts](../tests/coverage/2026-09-24/coverage.json).

| Local guidance | Baseline `bc936f6` | V2.1 |
|---|---:|---:|
| Partial topic-specific summary | 78 | 83 |
| Link only | 2 | Combined below |
| Absent | 78 | 0 unindexed topics |
| Source-on-demand, no local summary | — | 75 |

The five newly summarized topics are Design principles, Designing for iPhone Duo, Inclusion, File management, and Live-viewing apps. Immersive experiences gained depth within its existing partial summary. The complete [topic catalog](hig-topics.md) supplies routes, not a full offline HIG manual. Review caught and corrected a catalog-generation error that repeated all topics under every group; the final catalog has one row per leaf.

Duo review corrected unconditional bottom-tab placement and scroll-edge assumptions, and verified eight API declarations from Apple documentation. The available Xcode is 27.0; compilation, Simulator/device poses, and runtime behavior for 27.1 were **not run**. This does not certify every claim in all 158 HIG pages. [Navigation review](../tests/coverage/2026-09-24/final-inventory-review.md), [conceptual review](../tests/coverage/2026-09-24/final-concept-review.md), [Duo review](../tests/coverage/2026-09-24/final-duo-review.md).
