# Independent conceptual coverage review

Updated 2026-09-24 after the root agent added the principles table and the Duo route. Scope: current English SKILL.md and design, foundations, components, platforms, patterns, system-experience, audit, validation, and source references. No workspace edits; this is a static source-based audit, not a behavioral evaluation or a complete reading of every HIG article.

## New principles table: verified

The current `references/design-and-code.md` table correctly names the eight principles and faithfully compresses their decision implications. Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft, and Delight match the official article; framing them as trade-offs rather than a compliance score is also supported. No correction is needed. This conclusion compares actual table wording with [Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), retrieved 2026-09-24; it does not assert that all possible applications of the principles are covered.

Evidence: `/tmp/hig-full-audit/design-principles.md` and `.meta.json`, SHA-256 `1d58f4ac8c033025225560a953feeb8b51c25d9369a92aa0c210b0550453e3e2`.

The new `platforms.md` Duo route addresses the previous discovery gap. The parallel accuracy review owns its detailed behavior and API checks; this review does not duplicate that sign-off.

## Remaining material gaps

These are recommended improvements to the skill, not Apple requirements that every app implement every feature:

- **Inclusion:** current foundations focus on technical accessibility and localization. They do not guide choices in personal-data questions, imagery, audience assumptions, or the product's social model.
- **Document lifecycle:** the generic save-feedback/undo rows do not replace guidance about system browsing, autosave, previews, and unsaved changes.
- **Immersive tasks:** the visionOS paragraph describes comfort generally but does not route the agent through Shared/Full Space or deliberate entry and exit.
- **Live media:** remote/focus guidance alone does not explain live playback, program-guide browsing, or channel-change feedback.

## Proposed additions: about 200 words, task-conditional

**Inclusion — foundations/content briefs.** Check assumptions in required profile fields, example people, imagery, humor, vocabulary, and account/family models. Avoid assuming education, wealth, culture, ability, or family structure. Ask for personal characteristics only when needed. Evaluate whether intended audiences understand and feel welcome in the experience. [Inclusion](https://developer.apple.com/design/human-interface-guidelines/inclusion).

**Documents — patterns.** Use familiar system browsing and commands for create/open/edit/save. Prefer preserving work automatically; account for macOS autosave settings and clear unsaved-change disclosure. Let people choose name, format, and location where appropriate. Consider Quick Look for previews, including supported files the app cannot edit. [File management](https://developer.apple.com/design/human-interface-guidelines/file-management).

**Immersion — visionOS.** Choose Shared Space versus Full Space and the immersion style from the task. Let people intentionally enter and exit immersion with clear controls and gentle transitions. Support interaction without requiring movement; consider passthrough, surroundings, and tracking interruption. Read detailed comfort guidance before prescribing spatial limits. [Immersive experiences](https://developer.apple.com/design/human-interface-guidelines/immersive-experiences).

**Live viewing — media tasks.** Distinguish live from on-demand content and shorten the path to playback. Define channel-change feedback, program-guide browsing while watching, and context-appropriate audio. Add recording/scheduling flows only when supported. Retrieve Playing audio/video when those decisions arise. [Live-viewing apps](https://developer.apple.com/design/human-interface-guidelines/live-viewing-apps).

All four linked articles were retrieved and read on 2026-09-24. The matching pairs were SHA-256 checked: `/tmp/hig-full-audit/inclusion.md` + `inclusion.meta.json`; `/tmp/hig-full-audit/file-management.md` + `file-management.meta.json`; `/tmp/hig-full-audit/immersive-experiences.md` + `immersive-experiences.meta.json`; `/tmp/hig-full-audit/live-viewing-apps.md` + `live-viewing-apps.meta.json`. The proposed prioritization, wording, placement, and test selection are my editorial judgment; substantive recommendations derive from the cited Apple pages.

## Honest coverage and task lookup

The parallel inventory contains **158 distinct leaf topics** and **14 collection groups**, with no inaccessible collection branch. Verified artifacts: `topics.json`, `inventory-summary.json`, `collection-groups.json`, and the underlying collection responses. The inventory was additionally reconciled against the actual official sidebar index at `https://developer.apple.com/tutorials/data/index/design--human-interface-guidelines` (`sidebar-index.json` plus metadata). Its 158 leaves match the independently traversed DocC `topicSections`/`collectionGroup` graph; arbitrary cross-links are excluded. This establishes a dated navigation denominator, not substantive knowledge of all 158 articles.

Recommended lookup approach (my packaging judgment):

1. Keep title, canonical URL, group path, and stable slug for every leaf. Map actionable local guidance to its exact local section; use editorial aliases for natural-language task lookup.
2. Separate **actionable local guidance**, **task route/brief summary**, and **index only**. Keep retrieval status/date/hash separate from coverage. A bare link is not a distilled workflow; a fetched article is not a passed behavioral evaluation.
3. Select by task plus platform: document editor → File management; live sport → Live-viewing apps/Playing video; headset environment → Immersive experiences/Spatial layout. Read platform considerations and exceptions from selected articles.
4. Reuse matching cache first, otherwise retrieve the selected official page. Fetch API evidence separately when implementation needs it. If offline without the article, state the uncovered topic and continue only supported decisions.
5. Detect added/removed/moved topics by comparing navigation snapshots. Do not load the complete corpus for a single task or report one ambiguous “coverage percentage.”

Suggested claim: **“Task-focused Apple HIG guidance with a complete dated topic lookup index; specialized topics are consulted on demand.”** This becomes valid only after checking that the shipped index, not merely the scratch inventory, contains the complete snapshot.
