<div align="center">

# Varevakt

**Riktig varedata, fra start.**

An evidence-driven master data quality gateway for fresh produce.

*Detect discrepancies, trace them to published product specifications and resolve exceptions before ERP import.*

[**Application source**](varevakt-v3.1/docs/index.html) · [Download standalone demo](https://raw.githubusercontent.com/GakkoMimem/varevakt/main/varevakt-v3.1/Varevakt_Demo.html) · [Public source register](varevakt-v3.1/DATA_SOURCES.md)

**6 public product references · 20 engine regression tests · Browser-based analysis**

</div>

![Varevakt — interactive product inspection workspace](varevakt-v3.1/screenshots/light-lock-1440-light.png)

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

![Varevakt — corrected record and recalculated impact](varevakt-v3.1/screenshots/corrected.png)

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

![Varevakt — release workspace](varevakt-v3.1/screenshots/release.png)

## Public reference catalogue

| Product | Published net weight | Published storage |
| --- | ---: | --- |
| [Ananas](https://www.bama.no/cevita/produkter/kuttet-frukt/ananas-200g) | 200 g | 0–4 °C |
| [Ananas](https://old.bama.no/cevita/produkter/kuttet-frukt/ananas-400g/) | 400 g | 0–4 °C |
| [Melonmiks](https://old.bama.no/cevita/produkter/kuttet-frukt/melonmiks-200g/) | 200 g | 0–4 °C |
| [Melonmiks](https://www.bama.no/cevita/produkter/kuttet-frukt/melonmiks) | 400 g | 0–4 °C |
| [Vannmelon](https://www.bama.no/cevita/produkter/kuttet-frukt/vannmelon-200g) | 200 g | 0–4 °C |
| [Vannmelon](https://old.bama.no/cevita/produkter/kuttet-frukt/vannmelon-370g/) | 370 g | 0–4 °C |

Reference snapshot: 27 November 2026. Some attributes are corroborated by archived publisher pages; see the [source register](varevakt-v3.1/DATA_SOURCES.md) for provenance, caveats and the GS1 methodology. All incoming supplier records, identifiers and order quantities are simulated.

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
| [data.js](varevakt-v3.1/docs/data.js) | Public reference snapshot |
| [core.js](varevakt-v3.1/docs/core.js) | Validation, matching and calculations |
| [app.js](varevakt-v3.1/docs/app.js) | Interactive review, state management and exports |
| [index.html](varevakt-v3.1/docs/index.html) / [style.css](varevakt-v3.1/docs/style.css) | Responsive, light-only Norwegian interface |
| [tests](varevakt-v3.1/tests) | Unit, browser and theme regression checks |
| [scripts](varevakt-v3.1/scripts) | Standalone HTML bundling |

## Run locally

Download the [standalone HTML](https://raw.githubusercontent.com/GakkoMimem/varevakt/main/varevakt-v3.1/Varevakt_Demo.html), save it as an HTML file and open it in a browser. Alternatively:

```bash
git clone https://github.com/GakkoMimem/varevakt.git
cd varevakt/varevakt-v3.1
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000/.

The public GitHub Pages deployment is not yet verified.

## Verification

```bash
cd varevakt-v3.1
node --test tests/core.test.cjs
python3 scripts/bundle.py
```

From the repository root, these commands reproduce the unit checks and standalone build. The included [unit test results](varevakt-v3.1/UNIT_RESULTS.txt) record 20 passing regression tests. The [browser checks](varevakt-v3.1/BROWSER_RESULTS.txt) cover correction, quarantine, CSV import/export, audit logging and responsive layouts at six viewport sizes. [Theme checks](varevakt-v3.1/LIGHT_THEME_RESULTS.txt) document the light-only rendering update.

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
