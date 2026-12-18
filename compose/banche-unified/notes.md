# banche_unified — note

## Fonte

- Compose da tre dataset: `ecb_cbd2` (support mart `mart_bank_kpi`), `ecb_bsi` (clean) e `ecb_mir` (clean), uniti su `paese` × `anno` × `trimestre`.

## Struttura

- Conteggi e null riferiti allo snapshot pubblicato su GCS (`last_run` 2026-12-02, anno 2026), verificati con `gcs_query`.
- Clean: 1262 righe, 18 colonne (`paese`, `anno`, `trimestre`, `roe_pct`, `roa_pct`, `costo_reddito_pct`, `margine_interesse_pct`, `cet1_pct`, `tier1_pct`, `npl_ratio_pct`, `copertura_npl_pct`, `lcr_pct`, `attivo_totale_mld`, `prestiti_mld`, `deposits_mld`, `tasso_mutuo_pct`, `tasso_imprese_pct`, `tasso_depositi_scadenza_pct`).
- Mart: `mart_panorama` (1262 righe, 15 colonne).

## Grano e chiave

- Clean: chiave `[paese, anno, trimestre]` unica nello snapshot; `not_null`: `[paese, anno, trimestre]`.
  - `mart_panorama`: chiave `[paese, anno, trimestre]`, `not_null`: `[paese, anno, trimestre]`.

## Qualità

- Null nel clean: `roa_pct` 1, `margine_interesse_pct` 1, `cet1_pct` 1, `npl_ratio_pct` 14, `copertura_npl_pct` 52, `lcr_pct` 343, `attivo_totale_mld` 296, `prestiti_mld` 434, `deposits_mld` 434, `tasso_mutuo_pct` 313, `tasso_imprese_pct` 337, `tasso_depositi_scadenza_pct` 306.
- Null in `mart_panorama`: `roa_pct` 1, `cet1_pct` 1, `npl_ratio_pct` 14, `lcr_pct` 343, `attivo_totale_mld` 296, `prestiti_mld` 434, `deposits_mld` 434, `tasso_mutuo_pct` 313, `tasso_imprese_pct` 337, `tasso_depositi_scadenza_pct` 306.

## Cautele

- Il perimetro è guidato da CBD2: i mart hanno una riga per ogni paese/trimestre presente in `mart_bank_kpi`; bilanci BSI e tassi MIR sono LEFT JOIN e possono essere NULL.
- ROE, ROA e margine d'interesse di CBD2 sono cumulati dall'inizio dell'anno (YTD): non sommare i quattro trimestri e non confrontare quarti parziali come esercizi completi.
- BSI è in miliardi EUR (stock di bilancio), MIR in punti percentuali (medie trimestrali): non mediare colonne con unità diverse.
- Gli aggregati BCE B0/U2 sono esclusi da CBD2 paese; il compose non li reintegra.
- Il compose richiede i support dataset (CBD2/BSI/MIR) e non ha raw proprio.
