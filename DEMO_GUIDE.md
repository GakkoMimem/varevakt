# Varevakt — pitch and interview guide (Norwegian)

## 30 sekunder
Jeg laget Varevakt som et forslag til en kvalitetsport før data kommer inn i Dynamics 365. Jeg tok utgangspunkt i de seks variantene av kuttet frukt som BAMA faktisk publiserer under Cevita, og bruker pakningsstørrelse og lagringsinformasjon som referanser i en simulert leverandørimport. Løsningen finner feil, forklarer konsekvensene, foreslår mulige dubletter og lar en fagperson avgjøre hva som kan eksporteres. Poenget er å fange opp feil før de påvirker resten av verdikjeden.

## 60–90 sekunder (mål, ikke tidmålt)
1. Start på Importkontroll. Vis at Ananas 200 g kommer inn som 2 000 g og 0–8 °C, mens BAMA publiserer 200 g og 0–4 °C. Kilde er klikkbar. 1 200 simulerte pakninger gir 2 160 kg forskjell i rapportert masse, ikke reelt svinn.
2. Klikk Bruk kildeverdier. 3/8 blir 4/8 klare; masseavvik går til 0 for de beregnbare aktive radene. To rader er fortsatt ukjente.
3. Velg Melon miks 200g (R07). Se likhetsscore, og sett raden i karantene etter å ha konstatert demonstrasjonens duplikatkollisjon. 5/8 klare. Korriger deretter Melonmiks 400 g (R04) hvis tid tillater: 6/8.
4. Velg Frigivelse. Vis staging-CSV og beslutningslogg. Den ukjente varen er fortsatt blokkert. Reset: Nullstill demo.
Ekstra: last ned eksempel-CSV, endre vekten, importer og observer reell ny validering. Bruk kun syntetiske testfiler.

## Fem faglige spørsmål
**Hvorfor dette problemet?** Prosjekt 3 handler eksplisitt om å hindre dubletter og feilføringer før ordre/faktura/rapportering påvirkes. Validering ved staging er et naturlig kontrollpunkt.

**Hvor kommer dataene fra?** Seks offentlige Cevita-oppføringer, ikke internt masterregister. Pakningsvektene kommer fra tittelen; lagringsintervallet kommer fra oppbevaring. Én variant er dokumentert på arkivsiden. Import, GTIN, kobling og antall er syntetiske. Ikke bruk dem som faktiske BAMA-tall.

**Hva er AI-delen?** Normaliserte navn, Levenshtein-avstand og vektmatch (85/15) rangerer kandidatene; dette er en forklarbar, heuristisk entity-resolution baseline, ikke en trent modell eller LLM. GTIN-kontroll bruker modulo 10 og duplikatdeteksjon. Målet i neste steg er evaluering på faglig merkede eksempler med presisjon/recall og eventuelt bedre modell.

**Hvordan beregnes effekten?** (2000−200)×1200/1000 = 2160 kg rapporteringsforskjell. Ingen antatt besparelse, ingen prognose om matsvinn. Manglende referanser teller som ukjent, ikke null. Karantene fjerner en rad fra aktiv masseindikator men fikser ikke kilden.

**Hvordan ville dette blitt integrert?** Kartlegg faktiske D365-data entities, identiteter, GTIN og produkt-/pakningshierarki med fagansvarlige. Bruk autorisert versjonert kilde, staging, manuell beslutning, audit, rollebasert tilgang, idempotens og overvåkning. Først pilot i testmiljø, evaluer feilrater og tid brukt. Ingen integrasjon er implementert.

Arkitektur: data.js er kildegrunnlaget, core.js er ren validering og beregning, app.js er UI og tilstand. Testene sjekker kjente GTIN, duplikater, enheter, korreksjon, ukjente verdier og eksport. Vær åpen om at prosjektet er AI-assistert, og demonstrer hvordan du selv kan forklare og teste koden.

## v3 revised presentation route
1. Reset (Nullstill). Opening inspector shows Ananas 200g, 2,000 g simulated vs 200 g BAMA public, 0–8 vs 0–4°C, and 2,160 kg discrepancy across 1,200 simulated packs. Point to direct source link.
2. Click Bruk kildeverdier. Bars use the same scale; simulated net weight shrinks, difference becomes 0 kg, ready count becomes 4/8. Next exception button appears; choose it or select R07 in import queue.
3. R07 Melon miks 200g: view ranked suggestions, explain 85% normalized name similarity and 15% weight match (heuristic, not probability). Quarantine duplicate. 5/8 ready.
4. Select R04 Melonmiks 400 g; correct storage, 6/8 ready. Frigivelse shows blocked and held rows excluded. Download staging CSV and audit JSON if useful. Reset.
Route was executed in Chromium automated assertions; human timing not measured. Aim for 60–90 seconds. Explain your role in directing, validating and interpreting AI-assisted development honestly. Live Pages not deployed; standalone local fallback.
