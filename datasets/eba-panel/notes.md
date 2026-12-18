# eba_panel — note

## Fonte

- EBA Transparency Exercise — panel per singola banca da `http_file` (`github.com/ericc001/european-bank-regulatory-data/dataset.parquet`), filtrato sui codici di `datasets/eba-panel/series_catalog.csv` e sul codelist `codelists/paesi_controparte.csv`. Copertura 2012-2025.

## Struttura

- Clean: 1100357 righe, 21 colonne (`banca`, `nome_banca`, `nome_legale`, `paese`, `nome_paese`, `tipo_ssm`, `finrep`, `lei`, `periodo`, `cadenza`, `metrica`, `metodo`, `classe_esposizione`, `descrizione`, `unita`, `paese_controparte`, `codice_paese_controparte`, `controparte_aggregata`, `valore`, `voci_origine`, `occorrenza`).
- Mart: `mart_banche_kpi` (4146 righe, 17 colonne), `mart_banche_snapshot` (152 righe, 16 colonne), `mart_esposizioni` (26122 righe, 26 colonne), `mart_esposizioni_metodo` (41213 righe, 11 colonne), `mart_banche_bilancio` (4146 righe, 21 colonne), `mart_banche_anagrafica` (152 righe, 11 colonne).

## Grano e chiave

- Clean: chiave `[banca, lei, periodo, metrica, metodo, classe_esposizione, paese_controparte, valore, occorrenza]` unica nello snapshot; `not_null`: `[banca, lei, periodo, metrica, valore, occorrenza]`.
  - Componenti nullable della chiave: `metodo`, `classe_esposizione` e `paese_controparte` hanno 129.258 NULL ciascuno nello snapshot; la chiave resta unica (i NULL sono raggruppati tra loro), ma `not_null` copre solo `[banca, lei, periodo, metrica, valore, occorrenza]`. Un consumer che assume una PK tutta non-null deve gestire questi NULL o usare una sentinella.
  - `mart_banche_kpi`: chiave `[banca, nome_banca, periodo]`, `not_null`: `[banca, periodo]`.
  - `mart_banche_snapshot`: chiave `[banca]`, `not_null`: `[banca, paese]`.
  - `mart_esposizioni`: chiave `[banca, periodo, paese_controparte]`, `not_null`: `[banca, paese_controparte, periodo, esposizione_totale_mld]`.
  - `mart_esposizioni_metodo`: chiave `[banca, periodo, paese_controparte, metodo]`, `not_null`: `[banca, paese_controparte, periodo, metodo, esposizione_mld]`.
  - `mart_banche_bilancio`: chiave `[banca, nome_banca, periodo]`, `not_null`: `[banca, periodo]`.
  - `mart_banche_anagrafica`: chiave `[banca]`, `not_null`: `[banca, paese]`.

## Qualità

- Null nel clean: `metodo` 129258, `classe_esposizione` 129258, `paese_controparte` 129258, `codice_paese_controparte` 158798.
- Null in `mart_banche_kpi`: `cet1_pct` 525, `capitale_totale_pct` 5, `leverage_pct` 388, `roe_pct` 739, `return_tier1_pct` 241, `attivo_totale_mld` 1304, `utile_netto_ytd_mld` 236, `margine_operativo_ytd_mld` 236, `cost_of_risk_pct` 5, `return_on_rwa_pct` 241.
- Null in `mart_banche_snapshot`: `periodo_attivo` 30, `periodo_roe` 2, `attivo_totale_mld` 30, `leverage_pct` 3, `roe_pct` 2, `return_tier1_pct` 2, `periodo_utile` 2, `utile_netto_ytd_mld` 2.
- Null in `mart_esposizioni`: `codice_paese_controparte` 772, `esposizione_altro_mld` 80, `esposizione_altre_classi_mld` 80, `rwa_altro_mld` 80, `rwa_altre_classi_mld` 80.
- Null in `mart_esposizioni_metodo`: `codice_paese_controparte` 915.
- Null in `mart_banche_bilancio`: `rwa_totale_mld` 3, `rwa_credito_mld` 3, `rwa_mercato_mld` 3, `rwa_operativo_mld` 3, `rwa_cva_mld` 128, `rwa_cartolarizzazioni_mld` 128, `quota_rwa_credito_pct` 5, `quota_rwa_mercato_pct` 5, `quota_rwa_operativo_pct` 5, `attivo_costo_ammortizzato_mld` 1304, `attivo_finanziario_mld` 1304, `quota_fair_value_pct` 1388, `prestiti_stage2_pct` 1388, `prestiti_stage3_pct` 1388, `copertura_stage3_pct` 1453.

## Cautele

- Il clean conserva più righe per la stessa banca/periodo/serie (totali seguiti dalle componenti, o entità diverse con lo stesso LEI master): `voci_origine` le conta. I mart usano MAX (non SUM), con test sul rapporto attivo finanziario <= attivo totale.
- `occorrenza` è additiva: distingue righe di origine identiche su tutte le colonne di business (55.758 gruppi di duplicati esatti nello snapshot) senza scartarle. La chiave del clean include valore e occorrenza.
- Per BPM esistono due nomi banca (BPM e Banca Popolare) con lo stesso codice: i mart `mart_banche_kpi` e `mart_banche_bilancio` includono `nome_banca` nella chiave.
- `mart_esposizioni` somma SA + IRB per paese controparte (per Intesa-Italia 2025H2: 133,3 mld, 31,7% del totale); il dettaglio per metodo è in `mart_esposizioni_metodo`.
- I ratio sono in punti percentuali (non frazioni), gli importi in miliardi di euro. Utile netto e margine operativo sono YTD cumulati: Q4 è l'esercizio, Q2 il semestre.
- CET1 e ROE partono dal 2015H2 e possono mancare per il 2025; `mart_banche_snapshot` usa l'ultimo periodo disponibile per variabile (`periodo_*`). `country_long_rank` è scartata; `gruppo` non esiste nella fonte.
