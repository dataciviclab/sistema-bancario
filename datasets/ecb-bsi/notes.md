# ecb_bsi — note

## Fonte

- Banca Centrale Europea — Balance Sheet Items (SDMX BSI: stock trimestrali Q e crediti mensili M), serie filtrate da `series_catalog.csv`; copertura 2003-2026.

## Struttura

- Conteggi e null riferiti allo snapshot pubblicato su GCS (`last_run` 2026-12-02, anno 2026), verificati con `gcs_query`.
- Clean: 31953 righe, 11 colonne (`paese`, `anno`, `trimestre`, `periodo`, `metrica`, `descrizione`, `unita`, `valore`, `serie_id`, `chiave`, `frequenza`).
- Mart: `mart_bsi_balance` (1459 righe, 12 colonne), `mart_bsi_deposits` (1459 righe, 9 colonne), `mart_bsi_snapshot` (21 righe, 10 colonne), `mart_bsi_crediti` (2387 righe, 8 colonne).

## Grano e chiave

- Clean: chiave `[paese, metrica, periodo]` unica nello snapshot; `not_null`: `[paese, metrica, periodo]`.
  - `mart_bsi_balance`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre, attivo_totale_mld, prestiti_mld, depositi_mld]`.
  - `mart_bsi_deposits`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre, depositi_totali_mld]`.
  - `mart_bsi_snapshot`: chiave `[paese]`, `not_null`: `[paese, attivo_totale_mld]`.
  - `mart_bsi_crediti`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre]`.

## Qualità

- Null nel clean: nessuno.
- Null in `mart_bsi_balance`: `prestiti_famiglie_imprese_mld` 8, `depositi_famiglie_imprese_mld` 8, `obbligazioni_mld` 8.
- Null in `mart_bsi_deposits`: `depositi_famiglie_imprese_mld` 8, `depositi_banche_mld` 8, `pct_famiglie_imprese` 8, `pct_banche` 8.
- Null in `mart_bsi_snapshot`: `prestiti_mld` 3, `depositi_mld` 3, `capitale_mld` 3, `rapporto_prestiti_deposits_pct` 3, `prestiti_pct_attivo` 3.

## Cautele

- Gli importi sono convertiti in miliardi di euro dal moltiplicatore del catalogo (fonte in milioni).
- I crediti mensili sono attribuiti al trimestre e il mart `mart_bsi_crediti` prende l'ultimo mese del trimestre (es. dicembre per T4), come stock e non come media.
- Gli aggregati sopranazionali (es. U2) restano esclusi dai mart paese; i mart di paese hanno chiave `paese,anno,trimestre`.
- Alcune voci di composizione (famiglie/imprese, obbligazioni, capitale) mancano in 3-8 righe dello snapshot: leggere i NULL come dati non pubblicati.
- `mart_bsi_snapshot` usa l'ultimo trimestre con attivo totale per paese.
