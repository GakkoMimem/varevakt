# Release evidence
2026-11-27. Node v22.16.0. Chromium via Python Playwright.
| Gate | Status | Evidence / limitation |
|---|---|---|
| Data | Pass for scoped snapshot | Six public product pages + category list. V370 uses archived page. No private data or GTIN ownership verified. |
| Core decision | Pass | Browser: source correction, duplicate quarantine, temperature correction, release 6/8, unknown row excluded. |
| Calculations | Pass | 20/20 independent node tests incl. known GTIN, padded collisions, 2160 kg, negative/zero/missing, CSV quoting and invalid input. |
| Render | Pass for tested layout | Actual Chromium screenshots 1440,1280,768,390. No horizontal page overflow; keyboard selection/correction exercised. No page errors. Full accessibility audit/screen reader not conducted. |
| Reliability | Partial | CSV import/export/reject, JSON audit, reset and filter passed. Local file and mocked URL navigation blocked by environment; same source inlined for browser test. Relative static paths inspected, actual Pages build/live link not verified. |
| Interview | Prepared | DEMO_GUIDE.md. Sequence tested; time estimate not measured with user. |

Critique/refinement: compressed hero and row layout after first screenshot; canonicalized padded GTINs; stricter numeric parsing; removed misleading source-correction button where only noncorrectable checks remain; labeled mass metric as active rows. Reran unit and browser suites. Known limits: six-item catalogue, no real ERP, no trained model, no independent security/production validation. No claim of production readiness.
