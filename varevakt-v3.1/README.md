# Varevakt v3
Independent Norwegian prototype for BAMA Summer Internship 2027, project 3: master data quality. Six public Cevita references, simulated supplier rows, deterministic quality rules and explainable fuzzy matching. No real ERP connection, no private BAMA records, no trained ML.

## Run
Open `Varevakt_Demo.html` in a browser (no install). Or serve `docs/` using a static host. `python scripts/bundle.py` rebuilds the standalone file. To publish on GitHub Pages, create a public `varevakt` repository, upload project contents, then Settings > Pages > Deploy from a branch > main > /docs. Verify actual public URL before sharing.

## Test
`node --test tests/core.test.cjs`; `python tests/browser.py` (requires Playwright and Chromium). See RELEASE_REPORT.md, DATA_SOURCES.md, DESIGN.md, PRODUCT.md and DEMO_GUIDE.md. No data is transmitted; in-memory demo changes reset on reload. Use synthetic CSV only. Real operational approval and integration require authorization, reference governance and further security/accessibility review.

## v3.1 light-only hotfix
The app always requests light rendering and paints an explicit opaque background. Run `python tests/light_theme.py` (Playwright, Chromium and Pillow) for theme regression checks. Browser or extension overrides remain outside the application's control. See the release report.
