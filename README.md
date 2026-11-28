<div align="center">

# Varevakt

**Riktig varedata, fra start.**

An evidence-driven master data quality gateway for fresh produce.

*Detect discrepancies, trace them to published product specifications and resolve exceptions before ERP import.*

[**Launch Varevakt**](https://gakkomimem.github.io/varevakt/) · [Application source](docs/index.html) · [Download standalone demo](https://raw.githubusercontent.com/GakkoMimem/varevakt/main/Varevakt_Demo.html) · [Public source register](DATA_SOURCES.md)

**6 public product references · 20 engine regression tests · Browser-based analysis**

</div>

![Varevakt — interactive product inspection workspace](screenshots/light-lock-1440-light.png)

## Overview

Accurate product master data is essential to reliable orders, invoices and reporting. A misplaced decimal, incorrect storage specification or duplicate product identity can introduce errors far beyond the original supplier file.

Varevakt is an independent proof of concept that checks simulated incoming supplier records against a dated snapshot of **publicly published BAMA / Cevita product specifications**. It combines deterministic validation, explainable product matching, quantitative impact analysis and human review in one Norwegian-language workbench.

## One product. One discrepancy. A measurable consequence.

The default demonstration uses [Cevita Ananas 200 g](https://www.bama.no/cevita/produkter/kuttet-frukt/ananas-200g).

| Field | Published reference | Simulated incoming record |
| --- | ---: | ---: |
| Net weight | 200 g | 2,000 g |
| Storage temperature | 0–4 °C | 0–8 °C |
| Reported weight for 1,200 hypothetical packages | 240 kg | 2,400 kg |

**Calculated reporting discrepancy: 2,160 kg.**

The application traces the discrepancy to its source, presents the proposed correction and recalculates the result when the reviewer applies the published values. The quantity is hypothetical; the difference is not actual food waste, inventory loss or financial savings.

![Varevakt — corrected record and recalculated impact](screenshots/corrected.png)

## Interactive workbench

| Capability | What it demonstrates |
| --- | --- |
| **Importkontroll** | Inspect incoming records, compare published values and review validation exceptions. |
| **Evidence-based correction** | Apply supported reference values, immediately revalidate and inspect the resulting change. |
| **Entity resolution** | Rank potential matches using normalized names, edit distance and package weights. |
| **GTIN validation** | Check supported identifier formats, check digits and duplicate identities. |
| **Impact analysis** | Calculate potential weight-reporting discrepancies from simulated quantities. |
| **Produktkilder** | Inspect six public Cevita references and their original source links. |
| **Frigivelse** | Quarantine unresolved records, export validated staging data and download the decision log. |
| **CSV experimentation** | Modify the example supplier file and import it again to test new errors. |

![Varevakt — release workspace](screenshots/release.png)

## Public reference catalogue

| Product | Published net weight | Published storage |
| --- | ---: | --- |
| [Ananas](https://www.bama.no/cevita/produkter/kuttet-frukt/ananas-200g) | 200 g | 0–4 °C |
| [Ananas](https://old.bama.no/cevita/produkter/kuttet-frukt/ananas-400g/) | 400 g | 0–4 °C |
| [Melonmiks](https://old.bama.no/cevita/produkter/kuttet-frukt/melonmiks-200g/) | 200 g | 0–4 °C |
| [Melonmiks](https://www.bama.no/cevita/produkter/kuttet-frukt/melonmiks) | 400 g | 0–4 °C |
| [Vannmelon](https://www.bama.no/cevita/produkter/kuttet-frukt/vannmelon-200g) | 200 g | 0–4 °C |
| [Vannmelon](https://old.bama.no/cevita/produkter/kuttet-frukt/vannmelon-370g/) | 370 g | 0–4 °C |

Reference snapshot: 27 November 2026. Some attributes are corroborated by archived publisher pages; see the [source register](DATA_SOURCES.md) for provenance, caveats and the GS1 methodology. All incoming supplier records, identifiers and order quantities are simulated.

## Architecture

```mermaid
flowchart LR
    A[Simulated supplier CSV] --> C[Validation engine]
    B[Published product references] --> C
    C --> D[Exception review]
    D --> E[Correction and revalidation]
    D --> F[Quarantine]
    E --> C
    C --> G[Validated staging CSV]
    D --> H[Decision log]
```

The core analysis runs locally in JavaScript in the visitor's browser. No backend, API key, login or external runtime dependency is required.

| Component | Responsibility |
| --- | --- |
| [data.js](docs/data.js) | Public reference snapshot |
| [core.js](docs/core.js) | Validation, matching and calculations |
| [app.js](docs/app.js) | Interactive review, state management and exports |
| [index.html](docs/index.html) / [style.css](docs/style.css) | Responsive, light-only Norwegian interface |
| [tests](tests) | Unit, browser and theme regression checks |
| [scripts](scripts) | Standalone HTML bundling |

## Run locally

Download the [standalone HTML](https://raw.githubusercontent.com/GakkoMimem/varevakt/main/Varevakt_Demo.html), save it as an HTML file and open it in a browser. Alternatively:

```bash
git clone https://github.com/GakkoMimem/varevakt.git
cd varevakt
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/.

The application is published via GitHub Pages from the `main` branch, `/docs` folder: [gakkomimem.github.io/varevakt/](https://gakkomimem.github.io/varevakt/).

## Verification

```bash
node --test tests/core.test.cjs
python3 scripts/bundle.py
```

The v3.1 release checks recorded **20/20 passing engine tests**, covering GTIN checksums and padded duplicates, product matching, numeric validation, impact calculations, quarantine, CSV parsing and formula-injection escaping. Browser checks of the standalone bundle covered correction, quarantine, CSV import/export, audit logging, keyboard navigation, reduced motion and six viewport widths (320, 390, 720, 768, 1280 and 1440 px), with no page errors observed. Light and dark system preferences produced identical screenshots at desktop and mobile test widths. Full accessibility and production security audits were not performed; browser or extension overrides can still affect appearance. These results concern the release tests, not a fresh end-to-end test of the hosted page.

For browser testing, install Python Playwright, Chromium and Pillow; run `python3 tests/browser.py` and `python3 tests/light_theme.py` from the project directory. The local harness may require adjustment to the Chromium executable path.

## Scope and limitations

- Independent, non-production prototype; not affiliated with or endorsed by BAMA or Cevita.
- Public product attributes are a dated reference snapshot, not authoritative internal ERP master data or a live catalogue.
- Incoming records, identifiers and quantities are synthetic. Use synthetic CSV files only.
- Validation and matching are deterministic and heuristic; no trained ML model or live language model is executed.
- Staging export demonstrates a possible pre-ERP workflow, not an actual Dynamics 365 integration.
- Decision history is session-local; reload resets the demo. Production deployment requires authorization, data governance, security and accessibility review.

---

<div align="center">

**Traceable product data. Explainable decisions. Controlled release.**

</div>
