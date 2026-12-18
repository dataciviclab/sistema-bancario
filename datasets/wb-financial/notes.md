# wb_financial — note

## Fonte

- World Bank — World Development Indicators via API v2 JSON (`preprocess.py` scarica solo i 7 indicatori usati); copertura 1960-2025.

## Struttura

- Clean: 33293 righe, 7 colonne (`paese`, `codice_paese`, `indicatore`, `codice_indicatore`, `anno`, `valore`, `e_aggregato`).
- Mart: `mart_wd_indicators` (8800 righe, 10 colonne), `mart_wd_snapshot` (202 righe, 10 colonne).

## Grano e chiave

- Clean: chiave `[codice_paese, codice_indicatore, anno]` unica nello snapshot; `not_null`: `[codice_paese, codice_indicatore, anno]`.
  - `mart_wd_indicators`: chiave `[paese, anno]`, `not_null`: `[paese, anno]`.
  - `mart_wd_snapshot`: chiave `[paese]`, `not_null`: `[paese]`.

## Qualità

- Null nel clean: nessuno.
- Null in `mart_wd_indicators`: `npl_ratio_pct` 6443, `credito_pil_pct` 920, `filiali_per_100k` 5063, `atm_per_100k` 5211, `capitale_attivi_pct` 6499, `tasso_reale_pct` 4019, `spread_prestiti_pct` 4459.
- Null in `mart_wd_snapshot`: `npl_ratio_pct` 91, `credito_pil_pct` 83, `filiali_per_100k` 171, `atm_per_100k` 170, `capitale_attivi_pct` 95, `tasso_reale_pct` 123, `spread_prestiti_pct` 123.

## Cautele

- Il clean contiene anche gli aggregati World Bank (mondo, aree, fasce di reddito) marcati con `e_aggregato = true`: i mart li escludono e pubblicano solo paesi.
- Serie storiche molto sparse: i mart lasciano NULL gli anni senza dato; non ci sono interpolazioni. `mart_wd_snapshot` prende l'ultimo anno disponibile per paese, non un anno comune.
- Le colonne del mart sono in percentuale o per 100.000 abitanti, secondo l'indicatore (NPL %, credito/PIL %, filiali e ATM per 100k, capitale/attivi %, tasso reale %, spread %).
- I codici indicatore sono quelli della fonte (`FB.AST.NPER.ZS`, ecc.); il catalogo concettuale è in `preprocess.py`.
