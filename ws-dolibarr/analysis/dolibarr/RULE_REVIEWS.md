# Rule Reviews — dolibarr

The verdicts below were typed in the request for this headless run; no pop-up was shown. All five rules are confirmed as accurate descriptions of today's behavior. Where a rule carries a suspected defect (RULE-001, 004, 005, 012), the decision is **preserve-quirk**: this uplift keeps the behavior identical, and the defect goes to a follow-up upstream bug. The other 10 rules have not been reviewed.

| Rule | Verdict | When | Title | Note |
|---|---|---|---|---|
| RULE-001 | confirmed | 2026-10-15T04:24:22Z | Amount rounding precision by rounding mode | Accurate description of today's behavior. price2num(x, 0) not rounding is a real bug versus the docblock, but this uplift must keep behavior identical: preserve-quirk, with a follow-up upstream bug. |
| RULE-004 | confirmed | 2026-10-15T04:24:22Z | Displayed amount decimal precision (minimum, expand, cap, force) | Accurate. price() not handling MS/CU/CT forcerounding: preserve-quirk, follow-up upstream bug. |
| RULE-005 | confirmed | 2026-10-15T04:24:22Z | Multicurrency amounts recomputed in the foreign currency | Accurate. Empty multicurrency decimals when MAIN_MAX_DECIMALS_*_<CODE> is unset: preserve-quirk, follow-up upstream bug. |
| RULE-007 | confirmed | 2026-10-15T04:24:22Z | NPR VAT (non perçue récupérable) excluded from TTC but still reported | NPR VAT not added to TTC is intended French tax behavior: correct. |
| RULE-012 | confirmed | 2026-10-15T04:24:22Z | Local tax enablement and rate source | Local tax enablement: keep current behavior. Multi-rate VAT first-value pick in the fallback: preserve-quirk, follow-up upstream bug. |
