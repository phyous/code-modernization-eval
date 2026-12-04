# Data Objects — dolibarr

## calcul_price_total result array (positional 0..26 price vector)
Source: `legacy/dolibarr/htdocs/core/lib/price.lib.php:90`

| Field | Type | Note |
|---|---|---|
| [0] total_ht | string (numeric, price2num 'MT') | Set at price.lib.php:307 (HT base) or 324 (TTC base). Docblock is at price.lib.php:57-88 |
| [1] total_vat | string numeric 'MT' | Main VAT only, computed as TTC - (HT + local tax) |
| [2] total_ttc | string numeric 'MT' | HT + VAT + local taxes. NPR (info_bits&1) zeroes the VAT component |
| [3] pu_ht | string numeric 'MU' |  |
| [4] pu_vat | string numeric 'MU' | Docblock says it should not be used |
| [5] pu_ttc | string numeric 'MU' | Docblock says it should not be used |
| [6] total_ht_without_discount | string numeric 'MT' |  |
| [7] total_vat_without_discount | string numeric 'MT' |  |
| [8] total_ttc_without_discount | string numeric 'MT' |  |
| [9] total_localtax1 | string numeric 'MT' |  |
| [10] total_localtax2 | string numeric 'MT' |  |
| [11] pu_localtax1 | string numeric 'MU' |  |
| [12] pu_localtax2 | string numeric 'MU' |  |
| [13] unknown | int 0 | Docblock marks this as '??'. It is initialised to 0 at price.lib.php:220-222 |
| [14] localtax1 on total_ht_without_discount | string numeric 'MT' |  |
| [15] localtax2 on total_ht_without_discount | string numeric 'MT' |  |
| [16..26] multicurrency_total_ht, _tva, _ttc, _pu_ht, _pu_vat, _pu_ttc, _total_h… | string numeric | Copied from a recursive call that uses pu_devise when multicurrency_tx != 1 (price.lib.php:409-445). Otherwise mirrors [0..10] (price.lib.php:446-458) |
| empty array() | array{} | Returned on bad price/currency combinations (price.lib.php:184, 196) |

Used by: Line net total from quantity, unit price, line discount and situation progress, Optional discount-on-unit-price rounding mode (e-invoice compatible), HT vs TTC price base: deriving HT, VAT and TTC totals, NPR VAT (non perçue récupérable) excluded from TTC but still reported, Local tax applicability and base by local tax type, Non-decimal total rounding rule (e.g. nearest 0.05), Multicurrency amounts recomputed in the foreign currency, Rejection of inconsistent price/currency inputs, External module override of computed line totals

## calcul_price_total input parameters (line pricing request)
Source: `legacy/dolibarr/htdocs/core/lib/price.lib.php:90`

| Field | Type | Note |
|---|---|---|
| qty | float |  |
| pu | float | Unit price. It is HT or TTC depending on price_base_type. Derived as pu_devise/multicurrency_tx when empty (price.lib.php:179-186) |
| remise_percent_ligne | float | Line discount % |
| txtva | float | VAT rate. Logged as an error if it is non-numeric or >= 1000 (price.lib.php:115-119) |
| uselocaltax1_rate / uselocaltax2_rate | float | 0 = off, >0 = apply, -1 = autodetect from seller->localtaxN_assuj (price.lib.php:132-137) |
| notused | int | Dead parameter |
| price_base_type | string 'HT'/'TTC' |  |
| info_bits | int bitmask | Bit 1 = NPR VAT |
| type | int 0/1 | Product or service |
| seller | Societe/null | Falls back to global $mysoc (price.lib.php:103-111) |
| localtaxes_array | array{0:type1,1:rate1,2:type2,3:rate2,...} | If empty, a deprecated SQL lookup on llx_c_tva runs instead (price.lib.php:153-176) |
| progress | float 0-100 | Situation invoice % (default 100) |
| multicurrency_tx | float | Default 1 |
| pu_devise | float | Unit price in the foreign currency |
| multicurrency_code | string ISO 4217 | Selects the MAIN_MAX_DECIMALS_*_<code> and MAIN_ROUNDING_RULE_TOT_<code> overrides |

Used by: Line net total from quantity, unit price, line discount and situation progress, Optional discount-on-unit-price rounding mode (e-invoice compatible), HT vs TTC price base: deriving HT, VAT and TTC totals, NPR VAT (non perçue récupérable) excluded from TTC but still reported, Local tax applicability and base by local tax type, Local tax enablement and rate source, Multicurrency amounts recomputed in the foreign currency, Rejection of inconsistent price/currency inputs

## localtaxes_array (getLocalTaxesFromRate result)
Source: `legacy/dolibarr/htdocs/core/lib/functions.lib.php:5138`

| Field | Type | Note |
|---|---|---|
| 0 localtax1_type | string '0'..'6' | Built from llx_c_tva.localtax1_type (functions.lib.php:5184) |
| 1 localtax1 rate | int/string | Comes from get_localtax(). Can be a multi-value string such as '-19:-15:-9' |
| 2 localtax2_type | string |  |
| 3 localtax2 rate | int/string |  |
| 4 accountancy_code_sell | string |  |
| 5 accountancy_code_buy | string |  |
| empty array() | array{} | Returned when not found (functions.lib.php:5189) |

Used by: Local tax applicability and base by local tax type, Local tax enablement and rate source

## llx_c_tva (VAT / local tax dictionary row)
Source: `legacy/dolibarr/htdocs/install/mysql/tables/llx_c_tva.sql:1`

| Field | Type | Note |
|---|---|---|
| rowid | integer PK |  |
| entity | integer |  |
| fk_pays | integer | Country |
| fk_department_buyer | integer NULL |  |
| code | varchar(10) |  |
| type_vat | smallint | 0 = all, 1 = sell, 2 = purchase |
| taux | double | VAT rate |
| localtax1 | varchar(20) | Rate or colon-separated list of rates |
| localtax1_type | varchar(10) |  |
| localtax2 | varchar(20) |  |
| localtax2_type | varchar(10) |  |
| use_default | tinyint |  |
| recuperableonly | integer | NPR flag (France) |
| einvoice_vatex | varchar(32) |  |
| active | tinyint |  |
| accountancy_code_sell / accountancy_code_buy | varchar(32) |  |

Used by: Local tax enablement and rate source, Local tax applicability and base by local tax type, NPR VAT (non perçue récupérable) excluded from TTC but still reported

## Societe (seller / buyer third party, incl. $mysoc)
Source: `legacy/dolibarr/htdocs/societe/class/societe.class.php:57`

| Field | Type | Note |
|---|---|---|
| country_id | int | Line 319. Used as the c_tva lookup key (price.lib.php:123) |
| country_code | string | get_localtax applies a special rule when it is 'ES' (functions.lib.php:4892) |
| tva_assuj | int | Line 508. Default is 1 |
| localtax1_assuj | int/string | Line 529. Used when uselocaltax1_rate is -1 |
| localtax2_assuj | int/string | Line 537 |

Used by: Local tax enablement and rate source, Local tax applicability and base by local tax type

## CommonObjectLine (abstract document line base)
Source: `legacy/dolibarr/htdocs/core/class/commonobjectline.class.php:37`

| Field | Type | Note |
|---|---|---|
| product_type | int | Line 150 |
| fk_product | int | Line 155 |
| qty | float | Line 219 |
| remise_percent | float | Line 227 |
| info_bits | int | Line 235. Bit 1 = NPR |
| special_code | int | Line 240 |
| subprice | float | Line 246. Unit price HT |
| subprice_ttc | float | Line 252 |
| tva_tx | float/string | Line 257 |
| fk_multicurrency | int | Line 262 |
| multicurrency_code | string | Line 267 |
| multicurrency_subprice | float | Line 272 |
| multicurrency_subprice_ttc | float | Line 277 |
| multicurrency_total_ht | float | Line 282 |
| multicurrency_total_tva | float | Line 287 |
| multicurrency_total_localtax1/2 | float | Not in the database |
| multicurrency_total_ttc | float | Line 302 |

Used by: Line net total from quantity, unit price, line discount and situation progress, HT vs TTC price base: deriving HT, VAT and TTC totals, Multicurrency amounts recomputed in the foreign currency

## CommonInvoiceLine (invoice line base)
Source: `legacy/dolibarr/htdocs/core/class/commoninvoice.class.php:2497`

| Field | Type | Note |
|---|---|---|
| label / product_ref / product_label / product_desc | string | Lines 2504-2541 |
| qty | float | Line 2547 |
| subprice | float | Line 2553 |
| price | float | Line 2560. Deprecated |
| vat_src_code | string | Line 2572 |
| tva_tx | float | Line 2578 |
| localtax1_tx / localtax2_tx | float | Lines 2584 and 2590 |
| localtax1_type / localtax2_type | string | Lines 2597 and 2604 |
| remise_percent | float | Line 2610 |
| fk_remise_except | int | Line 2616 |
| total_ht / total_tva / total_localtax1 / total_localtax2 / total_ttc | float | Lines 2622-2646 |
| revenuestamp | float | Line 2651 |
| buy_price_ht / pa_ht / marge_tx / marque_tx | float | Lines 2666-2685 |
| info_bits | int | Line 2693. Default 0 |
| special_code | int | Line 2703 |
| situation_percent | float | Line 2725. Default 100 |

Used by: Line net total from quantity, unit price, line discount and situation progress, HT vs TTC price base: deriving HT, VAT and TTC totals, NPR VAT (non perçue récupérable) excluded from TTC but still reported, Local tax applicability and base by local tax type, Local tax enablement and rate source, Multicurrency amounts recomputed in the foreign currency

## FactureLigne (customer invoice line, table llx_facturedet)
Source: `legacy/dolibarr/htdocs/compta/facture/class/factureligne.class.php:56`

| Field | Type | Note |
|---|---|---|
| fk_facture | int | Line 77 |
| fk_parent_line | int | Line 81 |
| desc | string | Line 86 |
| localtax1_type / localtax2_type | string | Lines 95 and 99 |
| fk_remise_except | int | Line 103 |
| tva_npr | int | Line 128 |
| remise_percent | float | Line 133 |
| fk_prev_id | int | Line 177. Previous situation line |
| skip_update_total | int | Line 172 |
| DB qty | real | llx_facturedet.sql:39 |
| DB subprice / subprice_ttc | double(24,8) | llx_facturedet.sql:44-45 |
| DB tva_tx / localtax1_tx / localtax2_tx | double(7,4) | llx_facturedet.sql:34-37 |
| DB total_ht / total_tva / total_localtax1 / total_localtax2 / total_ttc | double(24,8) | llx_facturedet.sql:47-51 |
| DB info_bits | integer | llx_facturedet.sql:55. Commented as 'VAT NPR or not (for france only)' |
| DB situation_percent | real DEFAULT 100 | llx_facturedet.sql:71 |
| DB multicurrency_code | varchar(3) | llx_facturedet.sql:78 |
| DB multicurrency_subprice / _subprice_ttc / _total_ht / _total_tva / _total_ttc | double(24,8) | llx_facturedet.sql:79-83 |

Used by: Line net total from quantity, unit price, line discount and situation progress, HT vs TTC price base: deriving HT, VAT and TTC totals, NPR VAT (non perçue récupérable) excluded from TTC but still reported, Local tax applicability and base by local tax type, Multicurrency amounts recomputed in the foreign currency, External module override of computed line totals

## CommonObject document header totals (Facture, Propal, Commande...)
Source: `legacy/dolibarr/htdocs/core/class/commonobject.class.php:617`

| Field | Type | Note |
|---|---|---|
| fk_multicurrency | int | Line 617 |
| multicurrency_code | string | Line 623 |
| multicurrency_tx | float | Line 629. Passed to calcul_price_total (facture.class.php:4625, 4909) |
| multicurrency_total_ht / _tva / _ttc | float | Lines 634, 639 and 654 |
| total_ht | float | Line 705 |
| total_tva | float | Line 711 |
| total_localtax1 / total_localtax2 | float | Lines 717 and 723 |
| total_ttc | float | Line 729 |
| lines | CommonObjectLine[] | Line 735 |

Used by: Multicurrency amounts recomputed in the foreign currency, HT vs TTC price base: deriving HT, VAT and TTC totals, Non-decimal total rounding rule (e.g. nearest 0.05)

## Conf->global rounding/precision constants
Source: `legacy/dolibarr/htdocs/core/class/conf.class.php:34`

| Field | Type | Note |
|---|---|---|
| MAIN_MAX_DECIMALS_UNIT | int | Defaults to 5 (conf.class.php:1105-1106) |
| MAIN_MAX_DECIMALS_TOT | int | Defaults to 2 (conf.class.php:1108-1109) |
| MAIN_MAX_DECIMALS_SHOWN | string int, optional '...' suffix | Defaults to 8 (conf.class.php:1111-1112) |
| MAIN_MAX_DECIMALS_STOCK | int | Defaults to 5 inside price2num |
| MAIN_MAX_DECIMALS_CURRENCY_UNIT / _TOT / _RATE[_code] | int |  |
| MAIN_ROUNDING_RULE_TOT[_code] | float | Rounding step, for example 0.05 |
| MAIN_APPLY_DISCOUNT_ON_UNIT_PRICE_THEN_ROUND_BEFORE_MULTIPLICATION_BY_QTY | string/int | 'MU' or a number of decimals |
| MULTICURRENCY_USE_LIMIT_BY_CURRENCY | string |  |
| currency | string ISO | conf.class.php:95. Used when the currency code is 'auto' in price() |

Used by: Optional discount-on-unit-price rounding mode (e-invoice compatible), Non-decimal total rounding rule (e.g. nearest 0.05), Multicurrency amounts recomputed in the foreign currency, Displayed amount decimal precision (minimum, expand, cap, force), Amount rounding precision by rounding mode, Currency symbol placement

## price() formatting request
Source: `legacy/dolibarr/htdocs/core/lib/functions.lib.php:4573`

| Field | Type | Note |
|---|---|---|
| amount | int/float/string/null | Empty or non-numeric values become 0 (functions.lib.php:4578-4581) |
| form | int 0/1 | 1 = HTML output (&nbsp; and a small-span currency symbol) |
| outlangs | Translate/string/null | The value 'none' selects international separators |
| trunc | int | Caps output at MAIN_MAX_DECIMALS_SHOWN |
| rounding | int | Minimum number of decimals. -1 means min(UNIT, TOT) |
| forcerounding | ''/'MU'/'MT'/int | Maximum or forced number of decimals |
| currency_code | string | '' = no symbol, 'auto' = $conf->currency |
| return | string | The formatted amount |

Used by: Displayed amount decimal precision (minimum, expand, cap, force), Invalid or empty amount displays as zero, Currency symbol placement

## price2num() normalization/rounding request
Source: `legacy/dolibarr/htdocs/core/lib/functions.lib.php:4705`

| Field | Type | Note |
|---|---|---|
| amount | int/float/string/null | null becomes '' |
| rounding | ''/'MU'/'MT'/'MS'/'CU'/'CT'/'CR'/int | Unknown values return 'ErrorBadParameterProvidedToFunction' (functions.lib.php:4825) |
| option | int 0/1/2 | 1 = already in universal format, 2 = user input (a '.' thousands separator is detected) |
| return | string | Universal numeric string, for example '99.99' |

Used by: Normalize localized amount input to a universal number, Amount rounding precision by rounding mode, Line net total from quantity, unit price, line discount and situation progress, Optional discount-on-unit-price rounding mode (e-invoice compatible), Non-decimal total rounding rule (e.g. nearest 0.05)

## Translate (output language / separators / currency symbols)
Source: `legacy/dolibarr/htdocs/core/class/translate.class.php:32`

| Field | Type | Note |
|---|---|---|
| defaultlang | string | Line 42. 'nl_NL' forces the symbol before the amount |
| transnoentitiesnoconv('SeparatorDecimal'/'SeparatorThousand') | string | Line 784. 'None' and 'Space' are special values |
| getCurrencySymbol(currency_code) | string | Line 1137 |

Used by: Currency symbol placement, Normalize localized amount input to a universal number, Displayed amount decimal precision (minimum, expand, cap, force)

## HookManager (calcul_price_total hook payload)
Source: `legacy/dolibarr/htdocs/core/class/hookmanager.class.php:33`

| Field | Type | Note |
|---|---|---|
| parameters['result'] | array | The computed price vector passed to hooks (price.lib.php:463) |
| resArray['result'] | array | Line 78. Replaces the computed result when executeHooks returns > 0 and the value is non-empty (price.lib.php:468-470) |
| executeHooks return | int<-1,1> | Line 218 |

Used by: External module override of computed line totals
