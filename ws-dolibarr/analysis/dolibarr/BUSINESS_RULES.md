# Business Rules — dolibarr

At extraction: 15 confirmed rules (4 P0); later steps may add or correct rules below. Each citation was checked by a second agent that read the cited lines; 0 candidate rules were refuted and left out.

| ID | Name | Category | Priority | Source | Confidence |
|---|---|---|---|---|---|
| RULE-001 | Amount rounding precision by rounding mode | Calculation | P0 | `htdocs/core/lib/functions.lib.php:4795-4848` | Medium |
| RULE-002 | Line net total from quantity, unit price, line discount and situation progress | Calculation | P0 | `htdocs/core/lib/price.lib.php:200-211` | High |
| RULE-003 | HT vs TTC price base: deriving HT, VAT and TTC totals | Calculation | P0 | `htdocs/core/lib/price.lib.php:300-332` | High |
| RULE-004 | Displayed amount decimal precision (minimum, expand, cap, force) | Calculation | P1 | `htdocs/core/lib/functions.lib.php:4582-4651` | High |
| RULE-005 | Multicurrency amounts recomputed in the foreign currency | Calculation | P1 | `htdocs/core/lib/price.lib.php:178-198` | High |
| RULE-006 | Local tax applicability and base by local tax type | Calculation | P1 | `htdocs/core/lib/price.lib.php:243-297` | High |
| RULE-007 | NPR VAT (non perçue récupérable) excluded from TTC but still reported | Calculation | P1 | `htdocs/core/lib/price.lib.php:303-310` | Medium |
| RULE-008 | Non-decimal total rounding rule (e.g. nearest 0.05) | Calculation | P1 | `htdocs/core/lib/price.lib.php:390-405` | High |
| RULE-009 | Normalize localized amount input to a universal number | Validation | P0 | `htdocs/core/lib/functions.lib.php:4705-4792` | High |
| RULE-010 | Rejection of inconsistent price/currency inputs | Validation | P1 | `htdocs/core/lib/price.lib.php:179-198` | High |
| RULE-011 | Invalid or empty amount displays as zero | Validation | P2 | `htdocs/core/lib/functions.lib.php:4577-4581` | High |
| RULE-012 | Local tax enablement and rate source | Policy | P1 | `htdocs/core/lib/price.lib.php:103-176` | Medium |
| RULE-013 | Optional discount-on-unit-price rounding mode (e-invoice compatible) | Policy | P1 | `htdocs/core/lib/price.lib.php:201-206` | High |
| RULE-014 | Currency symbol placement | Policy | P2 | `htdocs/core/lib/functions.lib.php:4653-4674` | High |
| RULE-015 | External module override of computed line totals | Policy | P2 | `htdocs/core/lib/price.lib.php:462-470` | High |

## Calculation

### RULE-001: Amount rounding precision by rounding mode
**Category:** Calculation
**Priority:** P0
**Source:** `htdocs/core/lib/functions.lib.php:4795-4848`
**Plain English:** When rounding is requested, the amount is rounded to the precision of its type: unit price, total, stock quantity, foreign-currency unit or total, exchange rate, or an explicit number of digits. The result is returned as a universal-format string without trailing zeros.
**Specification:**
  Given MAIN_MAX_DECIMALS_UNIT=5, MAIN_MAX_DECIMALS_TOT=2, no MAIN_MAX_DECIMALS_STOCK set
  When  price2num('10,125', 'MT'); or price2num(1.123456789, 'MU'); or price2num('3.1234567', 'MS'); or price2num(19.66, 1); or price2num('abc', 'MT', 1)
  Then  '10.13' (PHP round, half away from zero); '1.12346'; '3.12346' (stock defaults to 5 decimals); '19.7'; '0' (an invalid number becomes 0 when rounding is requested)
**Parameters:** MU -> MAIN_MAX_DECIMALS_UNIT; MT -> MAIN_MAX_DECIMALS_TOT; MS -> MAIN_MAX_DECIMALS_STOCK (default 5); CU -> MAIN_MAX_DECIMALS_CURRENCY_UNIT (fallback UNIT); CT -> MAIN_MAX_DECIMALS_CURRENCY_TOT (fallback TOT); CR -> MAIN_MAX_DECIMALS_CURRENCY_RATE_<CODE> when MULTICURRENCY_USE_LIMIT_BY_CURRENCY is set, else MAIN_MAX_DECIMALS_CURRENCY_RATE (default 8); numeric -> that many digits
**Edge cases handled:** An unrecognized non-numeric rounding code returns the string 'ErrorBadParameterProvidedToFunction' instead of a number; A rounding of '' or 0 (or the string '0') means no rounding, because the falsy check at L4796 skips it; The output keeps min(actual significant decimals, rounding precision) decimals, so trailing zeros are dropped ('10.10' becomes '10.1'); CU and CT do not yet use the per-currency settings (TODO in the code)
**Suspected defect:** A numeric rounding of 0 (or '0') is treated as 'no rounding' by `if ($rounding)` (L4796). This contradicts the comment at L4818 that nbofdectoround can be 0, so price2num(19.6, 0) returns '19.6', not '20'. Also, an error message string is returned in place of a numeric amount, and it could be stored if callers do not check for it.
**Confidence:** Medium — price2num(x, 0) skips rounding because 0 is falsy, so callers can never round to whole units with a numeric 0. Is this intended? Also, should CU and CT use per-currency precision like CR does?

### RULE-002: Line net total from quantity, unit price, line discount and situation progress
**Category:** Calculation
**Priority:** P0
**Source:** `htdocs/core/lib/price.lib.php:200-211`
**Plain English:** A line's gross amount is unit price times quantity times the situation-invoice progress percentage. The line discount percentage is then taken off that amount to give the discounted total.
**Specification:**
  Given A line with qty 3, unit price 100.00, line discount 10%, progress 100% (default), and MAIN_APPLY_DISCOUNT_ON_UNIT_PRICE_THEN_ROUND_BEFORE_MULTIPLICATION_BY_QTY not set
  When  calcul_price_total computes the line
  Then  Total before discount = 100 x 3 x (100/100) = 300.00 (result[6] in HT mode). Total after discount = 300 x (1 - 10/100) = 270.00 (result[0] in HT mode). The same base is used whether the price is HT or TTC.
**Parameters:** progress defaults to 100 (percent); remise_percent_ligne is a percentage; result index 6 = total without discount, index 0 = total HT with discount
**Edge cases handled:** A situation invoice at 40% progress gives 300 x 0.4 = 120 before discount; An empty-string unit price is treated as 0 (line 187-189); If price_base_type is 'TTC', these totals are tax-inclusive amounts and are split into HT/VAT later
**Confidence:** High

### RULE-003: HT vs TTC price base: deriving HT, VAT and TTC totals
**Category:** Calculation
**Priority:** P0
**Source:** `htdocs/core/lib/price.lib.php:300-332`
**Plain English:** If the unit price excludes tax (HT), TTC is HT plus VAT plus local taxes. If the unit price includes VAT (TTC), HT is TTC divided by (1 + VAT rate). In both cases the VAT amount is the remainder: TTC minus (HT plus local taxes).
**Specification:**
  Given Case A: HT base, discounted total 270.00, VAT 20%, no local tax. Case B: TTC base, qty 1, unit price 120.00 TTC, VAT 20%
  When  Totals are computed
  Then  Case A: total_ht = 270.00, total_ttc = 324.00, total_vat = 324.00 - 270.00 = 54.00. Case B: total_ttc = 120.00, total_ht = 120/1.2 = 100.00, total_vat = 20.00. Unit HT/VAT/TTC (indexes 3/4/5) and the without-discount totals (6/7/8) follow the same formulas.
**Parameters:** Totals are rounded with price2num 'MT' (total precision, MAIN_MAX_DECIMALS_TOT). Unit prices use 'MU' (MAIN_MAX_DECIMALS_UNIT). VAT rate is a percentage.
**Edge cases handled:** Any price_base_type other than exactly 'TTC' (including empty) is treated as HT; VAT is a derived remainder after rounding, so HT + VAT + local taxes always equals TTC; An empty VAT rate is forced to 0 (line 100-102)
**Confidence:** High

### RULE-004: Displayed amount decimal precision (minimum, expand, cap, force)
**Category:** Calculation
**Priority:** P1
**Source:** `htdocs/core/lib/functions.lib.php:4582-4651`
**Plain English:** An amount is displayed with at least min(unit-price decimals, total decimals) decimals. More are shown if the value has more significant decimals, capped at the configured maximum shown (with an optional '...' marker). An explicit forced rounding overrides all of this, and the final digit is rounded half away from zero.
**Specification:**
  Given MAIN_MAX_DECIMALS_UNIT=5, MAIN_MAX_DECIMALS_TOT=2, MAIN_MAX_DECIMALS_SHOWN='8...', French separators (',' decimal, ' ' thousands)
  When  price(1234.5) is called; or price(1.23456789123); or price(1.23456789123, 0, '', 1, -1, 'MT')
  Then  '1 234,50' (minimum 2 decimals); '1,23456789...' (11 significant decimals capped to 8 with '...' appended); '1,23...' (forced to the MT precision of 2 decimals; the '...' marker set by the cap is still appended)
**Parameters:** MAIN_MAX_DECIMALS_UNIT (unit-price precision, usually 5); MAIN_MAX_DECIMALS_TOT (totals precision, usually 2 or 3); MAIN_MAX_DECIMALS_SHOWN (display cap, a trailing '...' turns on the truncation marker); $rounding default -1 = min(UNIT, TOT); $forcerounding: -1 or '' = no change, 'MU', 'MT' or an integer >= 0
**Edge cases handled:** Trailing zeros in the decimal part are ignored when counting significant decimals (L4620); Truncation to MAIN_MAX_DECIMALS_SHOWN only applies when $trunc=1 (the default); $trunc=0 shows all significant decimals; forcerounding is applied after the cap, so it can show more decimals than MAIN_MAX_DECIMALS_SHOWN, and the '...' marker stays even when forcerounding removes the truncation; The final rounding is done by number_format, which rounds half away from zero; The documented forcerounding value -2 ('keep non zero part') is not implemented: -2 is not >= 0, so nothing changes
**Suspected defect:** The docblock lists forcerounding values 'MS', 'CU' and 'CT', but only 'MU' and 'MT' are handled (L4641-4646). On PHP 8 a non-numeric string such as 'CT' compared with 0 is compared as a string, so 'CT' >= 0 is true and (int)'CT' = 0. The amount is then rounded to 0 decimals, which is likely wrong (for example 12.75 shows as '13'). Also, the '...' truncation marker is kept even after forcerounding changes the precision.
**Confidence:** High

### RULE-005: Multicurrency amounts recomputed in the foreign currency
**Category:** Calculation
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:178-198`
**Plain English:** If only a foreign-currency unit price is given, the base unit price is that price divided by the rate. If only the base price is given, the foreign price is base x rate. When the rate is not 1, the full line calculation is re-run on the foreign unit price, using currency-specific decimal and rounding settings if configured.
**Specification:**
  Given pu empty, pu_devise 110.00 USD, multicurrency_tx 1.10, multicurrency_code 'USD', qty 2, VAT 20%, HT base
  When  calcul_price_total runs
  Then  pu = 110/1.10 = 100.00 and base total_ht = 200.00. Re-running on 110.00 gives multicurrency_total_ht = 220.00, tva = 44.00 and ttc = 264.00 (indexes 16-26). If the rate is 1, indexes 16-26 copy indexes 0-10. The recalculation is at lines 407-458.
**Parameters:** Per-currency overrides MAIN_MAX_DECIMALS_UNIT_<CODE>, MAIN_MAX_DECIMALS_TOT_<CODE>, MAIN_ROUNDING_RULE_TOT_<CODE>
**Edge cases handled:** The currency overrides are used only if MAIN_ROUNDING_RULE_TOT_<CODE> is set; then all three are replaced (possibly with empty values) and restored afterwards; Foreign amounts are calculated on their own, not converted from base totals, so they can differ slightly from base x rate; The recursion is called with rate 1 to stop the loop
**Suspected defect:** When MAIN_ROUNDING_RULE_TOT_<CODE> is set but the matching MAIN_MAX_DECIMALS_*_<CODE> keys are not, decimals are set to empty strings for the foreign recalculation.
**Confidence:** High

### RULE-006: Local tax applicability and base by local tax type
**Category:** Calculation
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:243-297`
**Plain English:** Each of the two local taxes has a type code that decides whether it applies and what it is calculated on. Types 1, 3 and 5 are calculated on the amount without VAT. Types 2, 4 and 6 are calculated on the amount including VAT. Types 3 and 4 apply to products only, types 5 and 6 to services only, and type 0 means not applied. The tax is added to TTC.
**Specification:**
  Given HT base, discounted HT 270.00, VAT 20%, localtax1 rate 5%, the tax enabled, product line (type 0)
  When  Local tax 1 has type '1' or type '2'
  Then  Type 1: tax1 = 270 x 5% = 13.50 and TTC = 324.00 + 13.50 = 337.50. Type 2: tax1 = 324.00 x 5% = 16.20, TTC = 340.20, and VAT stays 54.00. Results go in index 9/10 (total), 14/15 (without discount) and 11/12 (unit).
**Parameters:** Type codes: 0 none; 1 all on HT; 2 all on HT+VAT; 3 products on HT; 4 products on HT+VAT; 5 services on HT; 6 services on HT+VAT. type param 0=product, 1=service. Tax amounts are rounded 'MT' (totals) / 'MU' (units). The second branch is at lines 334-388.
**Edge cases handled:** A type-4 tax on a service line (type 1) is not applied; The tax is skipped if uselocaltaxN_rate resolves to 0/empty, even when the type matches; Local tax 2 on a VAT-inclusive base does not include local tax 1 in its base; In TTC mode, the without-VAT base is TTC/(1+VAT) rounded 'MU'
**Confidence:** High

### RULE-007: NPR VAT (non perçue récupérable) excluded from TTC but still reported
**Category:** Calculation
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:303-310`
**Plain English:** When the line is flagged NPR (bit 1 of info_bits), VAT is not added to the amount the customer pays. The VAT amount is still calculated and reported as if normal VAT applied, so it can be recovered.
**Specification:**
  Given HT base, discounted total 270.00, VAT 20%, info_bits = 1 (NPR)
  When  Totals are computed
  Then  total_ht = 270.00, total_ttc = 270.00 (VAT not charged), total_vat = 54.00 (from the normal-VAT TTC of 324.00 minus HT). In TTC mode with NPR, HT = TTC (divisor 1) and VAT is TTC minus the normal-VAT HT.
**Parameters:** info_bits bit 0 (value 1) = NPR flag
**Edge cases handled:** The same logic applies to unit prices (indexes 3/4/5) and without-discount totals (6/7/8); With NPR, TTC does not equal HT + VAT
**Confidence:** Medium — For NPR lines, is it intended that total_vat is non-zero while total_ttc excludes it, so TTC does not equal HT + VAT? Should downstream reporting treat that VAT as recoverable-only?

### RULE-008: Non-decimal total rounding rule (e.g. nearest 0.05)
**Category:** Calculation
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:390-405`
**Plain English:** If a rounding step is configured, HT, VAT and both local taxes are rounded to the nearest multiple of that step in HT mode, and TTC is rebuilt as their sum. In TTC mode, TTC, VAT and the local taxes are rounded, and HT is the remainder.
**Specification:**
  Given MAIN_ROUNDING_RULE_TOT = 0.05, HT base, computed HT 270.03, VAT 54.01, no local tax
  When  Rounding is applied
  Then  HT = 270.05, VAT = 54.00, TTC = 324.05. In TTC mode, HT = rounded TTC - rounded VAT - rounded local taxes.
**Parameters:** Config MAIN_ROUNDING_RULE_TOT (step; standard round half away from zero on value/step)
**Edge cases handled:** Only total indexes 0,1,2,9,10 are re-rounded. Unit and without-discount values are not; For a foreign currency, MAIN_ROUNDING_RULE_TOT_<CODE> can override the step
**Confidence:** High

## Validation

### RULE-009: Normalize localized amount input to a universal number
**Category:** Validation
**Priority:** P0
**Source:** `htdocs/core/lib/functions.lib.php:4705-4792`
**Plain English:** An amount typed by a user is cleaned into a plain number with '.' as the decimal point and no thousands separator, using the user's locale separators, before any test or database insert.
**Specification:**
  Given French locale (decimal ',', thousands ' '); or German-style locale (decimal ',', thousands '.')
  When  price2num('1 234,56'); or price2num('1,234.56') in French; or price2num('1.123', '', 2) in German-style; or price2num('W9c')
  Then  '1234.56'; '1234.56' (when thousands is neither ',' nor '.', the last ',' or '.' is taken as the decimal point and other dots and commas are removed); '1123' (with option 2 and '.' as thousands, a trailing '.ddd' is a thousands group); '9' (letters and /\*()<>_ are removed)
**Parameters:** $option: 0 = unknown origin (default), 1 = already a universal number (no cleanup), 2 = user input (a trailing '.ddd' is read as thousands when thousands='.'); fallback separators when there is no language: '.' decimal and ',' thousands; built-in defaults: ',' decimal and ' ' thousands; 'None' and 'Space' are the keywords for the thousands separator
**Edge cases handled:** A null amount becomes '' and is returned as '' when there is no rounding; Numeric inputs are first re-formatted with the locale separators and up to 10 significant decimals, then parsed back; Any remaining character other than digits, '-' and '.' is removed (this covers UTF-8 spaces); With option 1, nothing is cleaned: 'W9c' is returned unchanged; The '-' character is kept anywhere in the string, so a malformed value such as '12-3' can result
**Confidence:** High

### RULE-010: Rejection of inconsistent price/currency inputs
**Category:** Validation
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:179-198`
**Plain English:** If a foreign-currency price is given without an exchange rate, or the price or rate is not numeric, the line is not calculated and an empty result comes back. A VAT rate that is not numeric or is 1000 or more is only logged as an error, and the calculation continues.
**Specification:**
  Given pu empty, pu_devise 50.00, multicurrency_tx 0
  When  calcul_price_total runs
  Then  An empty array is returned (no totals). By contrast, txtva = 1500 is only logged at LOG_ERR and the calculation proceeds.
**Parameters:** VAT sanity threshold 1000 (log only, lines 115-119)
**Edge cases handled:** A missing seller or localtaxes_array is only a warning; Non-numeric pu with a non-zero rate returns an empty array
**Confidence:** High

### RULE-011: Invalid or empty amount displays as zero
**Category:** Validation
**Priority:** P2
**Source:** `htdocs/core/lib/functions.lib.php:4577-4581`
**Plain English:** When price() is given an empty, null or non-numeric amount, it formats 0 and raises no error.
**Specification:**
  Given An amount value of '', null or 'o' (the letter typed instead of zero)
  When  price() formats it for output
  Then  The amount is treated as 0 and shown as '0,00' with 2 total decimals in French
**Parameters:** none
**Edge cases handled:** Numeric strings are accepted as-is; Data errors are silently hidden as 0 on screens and in PDFs
**Confidence:** High

## Policy

### RULE-012: Local tax enablement and rate source
**Category:** Policy
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:103-176`
**Plain English:** A local tax flag of -1 means 'use the seller's subject-to-local-tax setting'. If no seller is given, the company's own setup (mysoc) is the seller. Rates and types come from the caller-supplied array. If the array is missing, the code falls back to the first matching row in the VAT dictionary for the seller's country and VAT rate.
**Specification:**
  Given uselocaltax1_rate = -1, no seller passed, the company is subject to localtax1 (localtax1_assuj = 1), and localtaxes_array is empty
  When  calcul_price_total runs
  Then  The seller defaults to mysoc and uselocaltax1 becomes mysoc->localtax1_assuj (1). Rates/types are read from c_tva where taux = VAT rate and fk_pays = seller country. For multi-value rates such as '-19:-15:-9', only the first number is used.
**Parameters:** Dictionary table c_tva (taux, localtax1, localtax2, localtax1_type, localtax2_type), filtered by entity. Sentinel rate 1000 is used when nothing is found.
**Edge cases handled:** If no dictionary row is found, the types stay 0, so no local tax is applied even though the rate sentinel is 1000; The deprecated DB path can pick the wrong row when the country has several local tax values for one VAT rate (e.g. Spain)
**Suspected defect:** The fallback takes the first value of a multi-rate dictionary entry ((float) cast), which can silently apply the wrong local tax rate.
**Confidence:** Medium — When a customer-side local tax value differs from the seller's, should the first dictionary value still be used in the deprecated fallback, or must callers always supply localtaxes_array?

### RULE-013: Optional discount-on-unit-price rounding mode (e-invoice compatible)
**Category:** Policy
**Priority:** P1
**Source:** `htdocs/core/lib/price.lib.php:201-206`
**Plain English:** When the global option is set and the line has a discount, the discount is worked out on the unit price and rounded first. The rounded discounted unit price is then multiplied by quantity and progress. Without the option, the discount is applied to the whole line total.
**Specification:**
  Given MAIN_APPLY_DISCOUNT_ON_UNIT_PRICE_THEN_ROUND_BEFORE_MULTIPLICATION_BY_QTY = 'MU', unit price 9.99, discount 15%, qty 7, progress 100%
  When  The line total is computed
  Then  Unit discount = round(9.99 x 0.15) = 1.50 (at unit-price precision). Discounted unit price = 8.49. Line total = 8.49 x 7 = 59.43. In the default mode it would be 69.93 x 0.85 = 59.4405, rounded to 59.44 later.
**Parameters:** Config MAIN_APPLY_DISCOUNT_ON_UNIT_PRICE_THEN_ROUND_BEFORE_MULTIPLICATION_BY_QTY (value is passed to price2num as the rounding mode, e.g. 'MU' or a number of decimals such as 2)
**Edge cases handled:** Only used when the discount percentage is non-zero; The rounding precision comes from the config value itself, so a numeric value such as 2 means 2 decimals; Progress is applied after the unit-price rounding
**Confidence:** High

### RULE-014: Currency symbol placement
**Category:** Policy
**Priority:** P2
**Source:** `htdocs/core/lib/functions.lib.php:4653-4674`
**Plain English:** The currency symbol goes before the amount for a fixed list of currencies or when the output language is Dutch (nl_NL). Otherwise it goes after the amount, and a space is added when no symbol exists and the ISO code is used instead.
**Specification:**
  Given Output language en_US; or output language fr_FR
  When  price(10, 0, $langs, 1, -1, -1, 'USD'); or the same call with 'EUR'
  Then  The symbol goes before for USD ('$10.00'); for EUR it goes after ('10,00 €')
**Parameters:** Symbol-before currencies: AUD, CAD, CNY, COP, CLP, GBP, HKD, MXN, PEN, USD, CRC, ZAR; symbol-before languages: nl_NL; 'auto' resolves to the company default currency ($conf->currency)
**Edge cases handled:** No symbol is added when currency_code is empty or the output language is 'none' (not an object); In HTML mode, spaces become &nbsp; and a trailing symbol is wrapped in a small span
**Confidence:** High

### RULE-015: External module override of computed line totals
**Category:** Policy
**Priority:** P2
**Source:** `htdocs/core/lib/price.lib.php:462-470`
**Plain English:** After the calculation, the 'calcul_price_total' hook runs. If a module returns a positive result with a non-empty replacement array, that array replaces all computed totals.
**Specification:**
  Given A module hooks 'calcul_price_total' and returns 1 with resArray['result'] set
  When  The line totals are computed
  Then  The module's result array is returned instead of the computed one, without any consistency check
**Parameters:** Hook name 'calcul_price_total'
**Edge cases handled:** A hook returning 0, or an empty result, leaves the standard calculation unchanged
**Confidence:** High

## Rules requiring SME confirmation

- **RULE-001** (Medium): price2num(x, 0) skips rounding because 0 is falsy, so callers can never round to whole units with a numeric 0. Is this intended? Also, should CU and CT use per-currency precision like CR does?
- **RULE-007** (Medium): For NPR lines, is it intended that total_vat is non-zero while total_ttc excludes it, so TTC does not equal HT + VAT? Should downstream reporting treat that VAT as recoverable-only?
- **RULE-012** (Medium): When a customer-side local tax value differs from the seller's, should the first dictionary value still be used in the deprecated fallback, or must callers always supply localtaxes_array?
