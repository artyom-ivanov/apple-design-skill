# Independent final HIG inventory verification

Verified the corrected `references/hig-topics.md` and `tests/coverage/2026-09-24/coverage.json` against the independently retrieved Apple sidebar snapshot.

## Result

- Markdown catalog: exactly **158 topic rows and 158 unique canonical URLs**. No missing, extra, or duplicate topics.
- All topic titles and section placements match the authoritative sidebar, including nested Components groups.
- JSON inventory: exactly 158 unique topics with matching titles, sections, and baseline statuses.
- Before: **78 partial summaries, 2 link-only, 78 absent**. After: **83 partial summaries, 75 source-on-demand**. Counts recomputed from individual rows match declared counts.
- Five formerly absent topics gained summaries: Design principles, Designing for iPhone Duo, Inclusion, File management, Live-viewing apps. Immersive experiences retained partial-summary status while gaining depth.
- All **83 local summary routes** resolve to existing files; specified anchors exist. Markdown routes match the JSON routes, and the three audit-evidence links resolve.
- Captured sidebar bytes match both the stored metadata hash and this reviewer's independent raw payload: `e39da05914674fe6050f19e7fb7fbeddfad017fb6b189657219a58a0c4b6b114`.
- The catalog explicitly distinguishes a complete index from complete substantive knowledge. It does not claim that all 158 pages have local summaries.

## Issue found and resolved during review

The first generated Markdown repeated all 158 topics under each of the 13 section headings (2,054 rows). This was reported; the parent fixed the missing section filter. The corrected file was independently rechecked and is 232 lines with correct section membership and no duplicate rows.

## Scope

Static inventory, routing, provenance, and count verification. This does not revalidate every HIG article, all API availability, or agent behavior for every topic. No workspace edits were made by this reviewer.

Machine-readable check details: [inventory checks](final-inventory-check-results.json) and [catalog checks](final-catalog-check-results.json).
