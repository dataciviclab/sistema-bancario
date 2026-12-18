# ecb_bls — note

## Fonte

- Banca Centrale Europea — Bank Lending Survey (SDMX BLS Q, `data-api.ecb.europa.eu`, serie filtrate da `series_catalog.csv`); copertura 2003-2026.

## Struttura

- Clean: 23858 righe, 11 colonne (`paese`, `anno`, `trimestre`, `periodo`, `metrica`, `descrizione`, `unita`, `valore`, `serie_id`, `chiave`, `frequenza`).
- Mart: `mart_bls_credit` (1482 righe, 21 colonne), `mart_bls_snapshot` (18 righe, 11 colonne).

## Grano e chiave

- Clean: chiave `[paese, metrica, periodo]` unica nello snapshot; `not_null`: `[paese, metrica, periodo]`.
  - `mart_bls_credit`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre, cs_imprese]`.
  - `mart_bls_snapshot`: chiave `[paese]`, `not_null`: `[paese, cs_imprese]`.

## Qualità

- Null nel clean: nessuno.
- Null in `mart_bls_credit`: `rifiutate_imprese_pct` 668, `det_tolleranza_rischio` 668.

## Cautele

- Le misure sono indici di diffusione (bilancio delle opinioni, punti percentuali), non importi né tassi.
- `det_tolleranza_rischio` e `rifiutate_imprese_pct` coprono solo parte del periodo (circa 45% delle celle): non trattarle come zero.
- `mart_bls_snapshot` prende l'ultimo trimestre disponibile per paese; `mart_bls_credit` è il pannello completo paese × anno × trimestre.
- `serie_id` è costruito dalla concatenazione delle dimensioni SDMX; il catalogo `series_catalog.csv` è la fonte delle serie ammesse.
