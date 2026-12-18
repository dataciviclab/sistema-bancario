# banche_unified — note

## Fonte

- Compose da tre dataset: `ecb_cbd2` (support mart `mart_bank_kpi`), `ecb_bsi` (clean) e `ecb_mir` (clean), uniti su `paese` × `anno` × `trimestre`.

## Struttura

- Clean: 1235 righe, 18 colonne (`paese`, `anno`, `trimestre`, `roe_pct`, `roa_pct`, `costo_reddito_pct`, `margine_interesse_pct`, `cet1_pct`, `tier1_pct`, `npl_ratio_pct`, `copertura_npl_pct`, `lcr_pct`, `attivo_totale_mld`, `prestiti_mld`, `deposits_mld`, `tasso_mutuo_pct`, `tasso_imprese_pct`, `tasso_depositi_scadenza_pct`).
- Mart: `mart_panorama` (1235 righe, 15 colonne).

## Grano e chiave

- Clean: chiave `[paese, anno, trimestre]` unica nello snapshot; `not_null`: `[paese, anno, trimestre]`.
  - `mart_panorama`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre]`.

## Qualità

- Null nel clean: `roa_pct` 1, `costo_reddito_pct` 6, `margine_interesse_pct` 7, `cet1_pct` 1, `npl_ratio_pct` 14, `copertura_npl_pct` 48, `lcr_pct` 344, `attivo_totale_mld` 318, `prestiti_mld` 453, `deposits_mld` 453, `tasso_mutuo_pct` 307, `tasso_imprese_pct` 331, `tasso_depositi_scadenza_pct` 300.
- Null in `mart_panorama`: `roa_pct` 1, `costo_reddito_pct` 6, `cet1_pct` 1, `npl_ratio_pct` 14, `lcr_pct` 344, `attivo_totale_mld` 318, `prestiti_mld` 453, `deposits_mld` 453, `tasso_mutuo_pct` 307, `tasso_imprese_pct` 331, `tasso_depositi_scadenza_pct` 300.

## Cautele

- Il perimetro è guidato da CBD2: i mart hanno una riga per ogni paese/trimestre presente in `mart_bank_kpi`; bilanci BSI e tassi MIR sono LEFT JOIN e possono essere NULL.
- ROE, ROA e margine d'interesse di CBD2 sono cumulati dall'inizio dell'anno (YTD): non sommare i quattro trimestri e non confrontare quarti parziali come esercizi completi.
- BSI è in miliardi EUR (stock di bilancio), MIR in punti percentuali (medie trimestrali): non mediare colonne con unità diverse.
- Gli aggregati BCE B0/U2 sono esclusi da CBD2 paese; il compose non li reintegra.
- Il compose richiede i support dataset (CBD2/BSI/MIR) e non ha raw proprio.
