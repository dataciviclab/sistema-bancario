# ecb_mir — note

## Fonte

- Banca Centrale Europea — MFI Interest Rates (SDMX MIR mensile, query tassi e volumi), serie filtrate da `series_catalog.csv`; copertura 2003-2026.

## Struttura

- Clean: 72951 righe, 11 colonne (`paese`, `anno`, `trimestre`, `periodo`, `metrica`, `descrizione`, `unita`, `valore`, `serie_id`, `chiave`, `frequenza`).
- Mart: `mart_mir_rates` (1796 righe, 16 colonne), `mart_mir_snapshot` (21 righe, 14 colonne), `mart_mir_volumi` (1831 righe, 10 colonne).

## Grano e chiave

- Clean: chiave `[paese, metrica, periodo]` unica nello snapshot; `not_null`: `[paese, metrica, periodo]`.
  - `mart_mir_rates`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre, tasso_mutuo_pct]`.
  - `mart_mir_snapshot`: chiave `[paese]`, `not_null`: `[paese, tasso_mutuo_pct]`.
  - `mart_mir_volumi`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre]`.

## Qualità

- Null nel clean: nessuno.
- Null in `mart_mir_rates`: `tasso_mutuo_variabile_pct` 35, `tasso_mutuo_fisso_1_5a_pct` 194, `tasso_mutuo_fisso_5_10a_pct` 237, `tasso_imprese_pct` 94, `tasso_imprese_piccole_pct` 563, `tasso_consumo_pct` 111, `tasso_depositi_overnight_pct` 62, `tasso_depositi_scadenza_pct` 59, `tasso_depositi_preavviso_pct` 499, `spread_mutuo_deposito_pp` 59, `spread_imprese_overnight_pp` 156.
- Null in `mart_mir_snapshot`: `tasso_imprese_pct` 1, `tasso_consumo_pct` 1, `tasso_depositi_preavviso_pct` 6, `spread_imprese_overnight_pp` 1.
- Null in `mart_mir_volumi`: `volume_mutui_mld` 77, `volume_consumo_mld` 89, `volume_prestiti_piccole_mld` 38, `volume_prestiti_grandi_mld` 116, `quota_piccole_imprese_pct` 144.

## Cautele

- I tassi sono medie dei mesi del trimestre per la stessa serie; `mesi_osservati` dice quanti mesi contribuiscono (1-3).
- I volumi sono flussi mensili: nel trimestre si sommano (non si mediano). Per le imprese il totale è piccole + grandi; `mesi_mutui` conta i mesi con dato mutui, gli altri NULL indicano assenza nella fonte.
- I tassi sono in punti percentuali; `spread_*` sono differenze in punti percentuali (pp), non rapporti.
- Gli aggregati BCE sono esclusi dai mart paese; `mart_mir_snapshot` è l'ultimo trimestre disponibile per paese.
