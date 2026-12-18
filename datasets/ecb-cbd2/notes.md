# ecb_cbd2 — note

## Fonte

- Banca Centrale Europea — Consolidated Banking Data (SDMX CBD2 Q), query per aggregati e per settori controparte filtrate da `series_catalog.csv`; copertura 2015-2026.

## Struttura

- Clean: 19212 righe, 11 colonne (`paese`, `anno`, `trimestre`, `periodo`, `metrica`, `descrizione`, `unita`, `valore`, `serie_id`, `chiave`, `frequenza`).
- Mart: `mart_bank_kpi` (1235 righe, 18 colonne), `mart_bank_snapshot` (28 righe, 11 colonne), `mart_benchmark` (90 righe, 12 colonne).

## Grano e chiave

- Clean: chiave `[paese, metrica, periodo]` unica nello snapshot; `not_null`: `[paese, metrica, periodo]`.
  - `mart_bank_kpi`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre]`.
  - `mart_bank_snapshot`: chiave `[paese]`, `not_null`: `[paese, roe_pct]`.
  - `mart_benchmark`: chiave `[area, anno, trimestre]`, `not_null`: `[area, anno, trimestre, roe_pct]`.

## Qualità

- Null nel clean: nessuno.
- Null in `mart_bank_kpi`: `roa_pct` 1, `costo_reddito_pct` 6, `margine_interesse_pct` 7, `cet1_pct` 1, `npl_ratio_pct` 14, `npl_ratio_famiglie_pct` 18, `npl_ratio_imprese_pct` 17, `copertura_npl_pct` 48, `lcr_pct` 344, `prestiti_deposits_pct` 50, `prestiti_attivo_pct` 51, `prestiti_attivo_nonfin_pct` 15.
- Null in `mart_bank_snapshot`: `roa_pct` 1, `costo_reddito_pct` 1, `copertura_npl_pct` 6, `lcr_pct` 5, `prestiti_deposits_pct` 1.
- Null in `mart_benchmark`: `copertura_npl_pct` 1, `lcr_pct` 90.

## Cautele

- ROE, ROA e margine d'interesse sono cumulati dall'inizio dell'anno (in Italia 2024: 3,91 → 7,89 → 10,95 → 13,73): `mart_bank_snapshot` usa solo i quarti trimestri per evitare di presentare un parziale come esercizio.
- Gli aggregati ufficiali B0/U2 stanno solo in `mart_benchmark` (area, area_nome), mai in `mart_bank_kpi`/`mart_bank_snapshot`.
- I ratio sono in punti percentuali; `npl_ratio_famiglie_pct` e `npl_ratio_imprese_pct` sono i dettagli per settore controparte.
- `mart_benchmark` ha `lcr_pct` NULL su tutte le 90 righe nello snapshot: aggregato non pubblicato per area/trimestre.
