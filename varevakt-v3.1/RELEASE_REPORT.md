# Varevakt v3 — release evidence
Date: 2026-11-27. Scope: visual/interaction redesign; existing validation engine and six product values preserved. The seven supplied Jarvis skills and consolidated guidance were applied as workflows, not independent agents. External specialist plugins not installed or claimed.

| Gate | Status | Evidence and limitations |
|---|---|---|
| brand | pass (scoped) | Official homepage, employer ad, documented historical BAMA/Cevita design cases; independent navy/fruit-family direction. Unrelated-demo comparison unverified, no official palette claim. |
| visual | pass | Actual Chromium screenshots before, first draft and final; inspection at 1440, 1280 and 390; source/action visibility and mobile prioritization refined; fixed-scale comparison. |
| interaction | pass | Actual correction, next exception, quarantine, reset, keyboard disclosure, reduced motion and state transitions checked. |
| data | pass (snapshot) | Six public product attributes corroborated; archive fallback for A400/M200/V370; exact source links, explicit simulation labels. No internal data. |
| logic | pass | Original 20/20 unit tests retained; core.js and data.js byte-identical. Browser verifies 3/8→4/8→5/8→6/8 and 2160→0 kg; duplicate/unknown excluded from CSV; audit includes 3 events. |
| accessibility | unverified overall | Keyboard route, focus outline, semantic labels, non-color statuses, reduced motion, widths 320/390/720/768/1280/1440 and no document overflow passed. Actual 200% desktop browser zoom, full assistive-technology/WCAG audit not performed. |
| engineering | pass for offline bundle; deployment unverified | Node syntax and unit checks, browser workflow on inline bundle (exact same JS/CSS), no external runtime dependencies or page errors. File navigation blocked by environment, live GitHub Pages not deployed or tested. |
| interview | pass for functional route; timing unverified | Tested exact interaction route; 90s guide is rehearsal target, not timed human session. |

## Reproduction
`node --test tests/core.test.cjs` (UNIT_RESULTS.txt), `python scripts/bundle.py`, `python tests/browser.py` (BROWSER_RESULTS.txt). Browser harness requires Python Playwright and Chromium executable `/usr/bin/chromium`. Screenshots stored in `screenshots/`. `before.png` freshly rendered from baseline ZIP at 1440×900; `first.png` and `first-mobile.png` initial v3; `final-1440.png`, `final-1280.png`, `final-390.png`, `corrected.png`, `release.png` final. Browser uses set_content of exact standalone bundle due administrator-blocked file navigation. Browser test asserts laptop correction within viewport; phone 390 first view shows correction near fold (may need small scroll at larger text). 720px width is a reflow proxy, not actual browser zoom. Overall readiness not certified due outstanding accessibility/live deployment checks; functional prototype ready for local rehearsal.

## Independent calculation
(2000−200) × 1200 / 1000 = 2160 kg; correction sets 200 g and max 4 °C. Result is reporting discrepancy, not actual loss or savings. After duplicate quarantine R07 and temperature correction R04: 6 ready, 1 blocked (unknown R08), 1 quarantined. No actual Dynamics 365 integration or trained AI.

## v3.1 — fixed light theme
- Scope: theme-only hotfix; no changes to JS, catalogue, validation, layout or workflow. Applied Jarvis orchestration, frontend engineering and QA workflows.
- `only light` in the document metadata and CSS, explicit opaque light canvas on html/body (inline priority to withstand competing host CSS). Native accessibility forced colors remain supported by the browser; no theme switch.
- Rebuilt standalone HTML; all 20 core tests and full existing browser workflow passed. Added `tests/light_theme.py`: desktop/mobile light and dark preferences rendered pixel-identically, including a simulated conflicting host stylesheet and Chromium auto-dark flag under dark preference. Screenshots are in `screenshots/light-lock-*`.
- Browser's experimental forced-dark flag with a contradictory light preference did override colors in this environment; browser extensions or host-level filters can also override author styles. Actual ChatGPT preview and deployed GitHub Pages remain unverified. Direct file navigation blocked; tests use set_content with exact bundled code.
- CSS reference: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme
