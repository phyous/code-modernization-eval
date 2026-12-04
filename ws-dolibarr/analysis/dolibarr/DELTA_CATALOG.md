# DELTA CATALOG: Dolibarr 25.0.0-alpha, PHP 7.1/7.2 → PHP 8.5 (dropping PHP 7)

**Date:** 2026-10-14 | **Source:** PHP 7.1 (hard floor) / 7.2 (supported floor) | **Target:** PHP 8.5 (tested locally on 8.5.11) | **Tool:** Claude-derived analysis. Rector (UP_TO_PHP_85) and PHPCompatibility were not used.
**Code:** `~/workspace/modernization-eval/ws-dolibarr/legacy/dolibarr`. Our own code: 2,460 PHP files, 1,453,841 lines (htdocs, not counting vendored libs). Vendored libs (`htdocs/includes`): 1,955 files, 420,643 lines.

## Tool coverage: what was present, what could run, what actually ran

| Tool | Present | Runnable here | Actually ran | Notes |
|---|---|---|---|---|
| Rector UP_TO_PHP_85 | no | n/a | no | **Coverage lost.** Its deprecation/upgrade rules were replaced by the grep sweeps and runtime probes below. |
| PHPCompatibility (phpcs) | no | n/a | no | **Coverage lost.** Version-sniff coverage replaced by `php -l` on 8.5 plus greps. |
| `php -l` (PHP 8.5.11) | yes | yes | **yes** | Run on all 2,715 of our files (htdocs, scripts, test, dev) and all 1,955 vendored files, one process per file. |
| Runtime smoke harness (scratch copy in /tmp, only reads the includes) | yes | yes | **yes** | Each vendored lib was loaded through its own autoloader, every class was declared, and one real code path was exercised (PDF, XLSX, SOAP, REST routing, mail MIME, CalDAV/VObject, IMAP header parse, GeoIP, ODT). |
| PHPUnit 8.5.56 / 9.6.38 (composer, scratch dir) | yes | yes (boots) | **boot test only** | A trivial test ran on PHP 8.5. |
| Dolibarr PHPUnit suite (`test/phpunit/AllTests.php`) | yes | **no** | no | **Coverage lost.** It needs MariaDB/PostgreSQL plus a generated `htdocs/conf/conf.php`. Neither exists here. |
| phpstan 2.1 / phan 5.5 | config only | no (not installed, needs project bootstrap) | no | **Coverage lost.** I mined the existing phan baseline for counts instead. |

**What the lint result means:** our own htdocs code has **zero** compile-time errors or deprecations on 8.5. That rules out, in our code: backticks, non-canonical casts `(boolean)/(integer)/(double)/(binary)`, `case …;`, `${}` interpolation, implicit nullable parameter types, nested ternaries, `$GLOBALS` misuse and reserved-word clashes. **No public signature changes are needed for 8.4's implicit-nullable deprecation.** Every remaining first-party delta is **runtime-only**.

## Summary ranking (by blast radius)

| Rank | ID | Name | Cat | Sites | Fix class | Test-before-touch |
|---|---|---|---|---|---|---|
| 1 | DELTA-001 | Test harness: PHPUnit lanes, needs a DB, deprecations invisible | Project-system | 3 CI files + 1 xml | Judgment | gate |
| 2 | DELTA-002 | Loose string↔number comparison (8.0) | Behavioral-silent | ~7,000 candidates / ~280 high-likelihood | Judgment | **YES** |
| 3 | DELTA-003 | Dynamic properties (8.2) incl. CommonObject `__set` and Restler `$restler` | API-changed | root class + 56 API classes + 114 baseline files | Mechanical (attribute) | no |
| 4 | DELTA-004 | Internal-function TypeErrors and non-numeric arithmetic (8.0): runtime fatals | API-changed | unknown, whole codebase | Judgment | **YES** |
| 5 | DELTA-005 | Null passed to non-nullable internal params (8.1) | API-deprecated | ≥324 candidates | Judgment | no |
| 6 | DELTA-006 | Error-level model hides E_DEPRECATED | Project-system | 2 + 1 | Mechanical | gate |
| 7 | DELTA-007 | Sort stability (8.0) and ksort numeric strings (8.2) | Behavioral-silent | ~205 | Judgment | **YES** |
| 8 | DELTA-008 | `number_format()` negative zero (8.0), hits `price()`. **Phase 1: premise refuted on 7.2.34; only `round(-0.0)` differs** | Behavioral-silent | 25 | Judgment | **YES** |
| 9 | DELTA-009 | htmlspecialchars/htmlentities/html_entity_decode default flags (8.1) | Behavioral-silent | 83 | Mechanical (pin old flags) | **YES** |
| 10 | DELTA-010 | ext/imap removed from core (8.4) | API-removed | 45 | Judgment (ops) | **YES** (fallback) |
| 11 | DELTA-011 | CI matrix and static-analysis floors | Project-system | ~16 | Mechanical | no |
| 12 | DELTA-012 | Declared PHP floors (installer, module phpmin, composer) | Project-system | 70 | Mechanical | no |
| 13 | DELTA-013 | Dead PHP-version branches | Project-system | 20 | Mechanical | no |
| 14 | DELTA-014 | 8.5 deprecations of no-op cleanup calls (`curl_close` etc.) | API-deprecated | 12 | Mechanical | no |
| 15 | DELTA-015 | `get_class()` with no argument (8.3) | API-deprecated | 6 | Mechanical | no |
| 16 | DELTA-016 | `xml_set_object` and string-name XML handlers (8.4) | API-deprecated | 3 | Mechanical | no |
| 17 | DELTA-017 | Session handler passed as 6 separate callables (8.4) | API-deprecated | 1 (DB sessions) | Mechanical | light |
| 18 | DELTA-018 | `FILTER_SANITIZE_STRING` (8.1) in GETPOST `san_alpha` | API-deprecated | 1 | Judgment | **YES** |
| 19 | DELTA-019 | `auto_detect_line_endings` (8.1) | API-deprecated | 3 | Judgment | **YES** |
| 20 | DELTA-020 | `trigger_error(E_USER_ERROR)` (8.4) | API-deprecated | 3 | Judgment | light |
| 21 | DELTA-021 | Polyfill vs native semantics, strpos/substr edge cases (8.0) | Behavioral-silent | 7 + edges | Judgment | **YES** |
| 22 | DELTA-022 | `round()` rewrite (8.4), float edge cases | Behavioral-silent | 282 | Judgment | **YES** |
| 23 | DELTA-023 | Locale: float→string, LC_CTYPE, strtolower (8.0/8.2) | Behavioral-silent | mitigated | none/Judgment | yes (light) |
| 24 | DELTA-024 | mysqli throws exceptions by default (8.1) | Behavioral | 2 residual | Mechanical | light |
| 25 | DELTA-025 | `mb_convert_encoding(…,'HTML-ENTITIES')` (8.2) | API-deprecated | 1 | Mechanical | yes |
| 26 | DELTA-026 | Runtime-only 8.1/8.3/8.5 deprecations (float→int, string ++, null offset) | API-deprecated | unknown | Judgment | no |
| 27 | DELTA-027 | `libxml_disable_entity_loader` (dormant) and `${}` in dev tooling | API-deprecated | 9 + 29 | none / Mechanical | no |
| 28-38 | DELTA-028…038 | Vendored dependencies (frozen, report only) | Dependency | see cards | n/a (frozen) | see cards |
| 39 | DELTA-039 | Module consts declared int/float 0 stored as `''` (7.x) vs `'0'` (8.x) in `DolibarrModules::insert_const` | Behavioral-silent (persisted) | 1 site, every module activation | Judgment | **YES** (done, Phase 1) |
| 40 | DELTA-040 | `is_numeric()` trailing whitespace (8.0): `GETPOST(x,'int')` / `GETPOSTINT()` of `'1 '` | Behavioral-silent | GETPOST + `'int'` callers | Judgment | **YES** (done, Phase 1) |
| 41 | DELTA-041 | Strict mode + `display_errors` prints vendored deprecations into SOAP bodies | Project-system (harness) | strict lane | Mechanical | n/a |
| 42 | DELTA-042 | No UW c-client on Debian 13 (php:8.5 image), so PECL imap cannot be built there | Dependency (ops) | EmailCollector hosts | Judgment (ops) | n/a |
| 43 | DELTA-043 | 8.5 deprecations inside the test suite (`setAccessible()`, dynamic props) | API-deprecated (tests) | 17 test sites | Mechanical | no |
| 44 | DELTA-044 | Strict-lane allowlist keyed by legacy line numbers (found by the Phase 2 pilot) | Project-system (harness) | 1 script | Mechanical (done: `remap_allowlist.py`) | n/a |

---

## Phase 1 pilot updates (2026-10-14, measured, not read)

The catalog above was built by reading code. Phase 1 then ran the real suite and characterization tests on **PHP 7.2.34 and PHP 8.5.11**
(containers `doli-test:php72` / `doli-test:php85`, MariaDB 11.8, PHPUnit 8.5.56 on both legs; recipe in `PLAYBOOK.md`). What the runs
changed in this catalog:

| Card | Status after Phase 1 | Evidence |
|---|---|---|
| DELTA-001 | **Resolved for the dual run.** PHPUnit 8.5.56 (phar) runs the whole suite on both 7.2 and 8.5 with the unchanged `phpunittest.xml` (only `stopOnFailure` turned off in a harness copy). The REST/SOAP/payment tests need a web server at `http://127.0.0.1`: without one, 15 tests fail on both legs (curl error 7). | `baseline/legacy-php{72,85}.junit.xml`, `PLAYBOOK.md` |
| DELTA-002 | **Confirmed, with more sites:** 32 `GETPOST()==N` and 20 `getDolGlobalString()==N` sites (card: ~30 / ~19). 33 site×input evaluations differ, plus the mailing filter end-to-end (8 cases). New sub-mechanism split out as DELTA-040. | `CharLooseCompareTest` goldens |
| DELTA-004 | **Confirmed on a P0 path:** `calcul_price_total()` with qty `''` returns zero totals plus a warning on 7.2, and throws `TypeError: Unsupported operand types: int * string` on 8.5. | `CharPriceLibRulesTest` |
| DELTA-005 | **Two hot sites** in the strict lane: `htdocs/core/modules/export/exportcsv.class.php:276` (8,220 `preg_match(null)` per suite run) and `htdocs/societe/class/societe.class.php:4670` (282). Others: `entrepot.class.php:361-362`, `companybankaccount.class.php:491`, `html.formmail.class.php:715-718`, `link.class.php:113,118`, `opensurveysondage.class.php:765-773`. Q11: these are the "hot" exceptions to the deferral. | `strict-lane/STRICT_LANE_REPORT.md` |
| DELTA-007 | **Confirmed, and the card's "≤16 elements was already stable" is wrong:** tie order already differs at 5 PDF columns and at a 12-element `asort` on 7.2. A real `pdf_sponge` plus 6 hook-added rank-0 columns swaps `position` and the added column. The stock 11-column `pdf_sponge` is identical. | `CharSortTiesTest` |
| DELTA-008 | **Premise refuted.** On PHP 7.2.34, `number_format(-0.001, 2)` already returns `"0.00"`. `price(-0.001)` is `"-0,001"` on both legs, and `price2num`, `price2fec`, the WinFic/EBP exports and the number-to-words functions are identical. The only measured difference is native `round(-0.0, n)`: `0.0` on 7.2, `-0.0` on 8.5. **The Q2 decision was taken on this premise and should be revisited (it may be moot).** Same quirk on both legs: `price2num(-0.001,'MU')` returns `"-0.0010"`, because the minus sign is counted as a decimal at `functions.lib.php:4825-4827` (candidate RULE-001 edge). | `CharNegativeZeroTest` |
| DELTA-009 | **Confirmed.** 84 default-flag call sites (card: 83). In the sales-journal CSV replay, a third-party account key containing `&#039;` is written `411L&#039;AT` on 7.2 and `411L'AT` on 8.5 (`sellsjournal.php` `html_entity_decode($k)`). Malformed bytes pass through `html_entity_decode` unchanged on both legs; `htmlspecialchars`/`htmlentities` of malformed input return `""` on 7.2 and U+FFFD-substituted text on 8.5. **Not end to end:** this is a site-expression replay, not an HTTP export. | `CharHtmlFlagsJournalTest` |
| DELTA-010 / 038 | **Environment fact (new DELTA-042):** the `php:8.5-cli` image is Debian 13, which has no `libc-client2007e-dev`, so `pecl install imap` cannot be built there. The 8.5 leg runs **without ext/imap**. Q6 option (a) needs a host that still ships c-client, or a c-client built from source. | `harness/Dockerfile.php85` |
| DELTA-018 | **No output difference** for 27 `san_alpha` inputs. It is only an `E_DEPRECATED` on 8.5. | `CharSanAlphaTest` |
| DELTA-019 | **No output difference.** `auto_detect_line_endings` is still honored on 8.5.11, so CR-only CSVs import identically. | `CharCsvLineEndingsTest` |
| DELTA-021 | **Confirmed.** The emailcollector `References` merge appends an empty token (double space) on 7.2 only (replay of `:2393-2398` + `:2575-2580`). `modulebuilder/index.php:3322` with an empty module raises an error on 7.2 only (replay). `strpos(x,'')` and `substr` past the end differ as documented. `website.class.php:2057/2066`, `modulebuilder.lib.php:919/922` and `interface_20…:173` use constant non-empty needles, so they cannot differ. | `CharStrContainsTest` |
| DELTA-022 | **`price2num()` is unaffected.** MU/MT/MS show 0 differences over 100,088 inputs; the `%10.10F` / `number_format` pre-normalization at `functions.lib.php:4752-4756` shields it. **Raw `round()` is affected:** 202 inputs (0.2%, every one within 1 ulp below a .5 boundary) round differently. The real exposure is the other raw `round()` sites, for example `price.lib.php:393-401` (RULE-008); that is the next property test to add. | `CharPrice2numPropertyTest` |
| DELTA-026 | **Measured instance:** "Using null as an array offset" (8.5) at `functions.lib.php:532,551,554` (`isModEnabled(null)` from some caller). | strict lane |
| DELTA-031 | See DELTA-041: in the strict lane, nusoap's compile-time deprecations are printed into the SOAP response and break 5 SOAP tests. | strict lane |
| DELTA-003 / 014 / 015 | **Seen at runtime:** `CommonObject::__set` dynamic properties on 17 classes (`doldeprecationhandler.class.php:96`); Restler `$restler` on 9 API classes plus `DolibarrApiAccess` and `Validator`; `get_class()` at `commonobject.class.php:1021` (200); `curl_close` at `geturl.lib.php:472` (67); `imagedestroy` at `images.lib.php:424,427`. Also seen: `functions.lib.php:11342` (`ProductCombination2ValuePair`, not a CommonObject) and `cronjob.class.php:1495` (`Utils`). | strict lane |

**Full-suite result:** 831 tests per leg, results **identical test for test** on 7.2 and 8.5 (827 pass, 3 skipped, 1 environmental
DNS failure). The existing suite **does not detect any of the silent deltas**; only the new characterization tests do (334 of 104,204 cases differ).

### DELTA-039: Module constants declared as int/float 0 are persisted as `''` on 7.x and `'0'` on 8.x
**Category:** Behavioral-silent (persisted data). **Found by:** the seed-DB diff (`baseline/db/seed-diff-72-vs-85.diff`), then confirmed through real code.
**Where:** `htdocs/core/modules/DolibarrModules.class.php:1919-1938` (`insert_const`): `$sql .= ", ".(($val != '') ? $this->db->encrypt($val) : "''")`.
With `$val = 0` (int), `0 != ''` is false on 7.x and true on 8.x. Hit by `modTicket.class.php:113,117,122` (`TICKET_AUTO_READ_WHEN_CREATED_FROM_BACKEND`, `TICKET_PRODUCT_CATEGORY`,
`MAIN_SECURITY_ENABLECAPTCHA_TICKET`) and by any module, including third-party ones, that declares a const value as int 0.
**Effect:** `llx_const.value` is `''` (7.2) vs `'0'` (8.5) when a module is activated. `getDolGlobalInt()` returns 0 either way and `empty()` is true either way, but
`getDolGlobalString(...) != ''` style checks and exports of the const table differ.
**Fix class:** Judgment. Accept the 8.x value, or restore 7.x by a local `(string)` comparison inside `insert_const` (internal, not a signature change).
**Test:** `CharLooseCompareTest::testDelta002DolibarrModulesInsertConstValues` (both legs recorded).

### DELTA-040: `is_numeric()` accepts trailing whitespace (8.0), which changes `GETPOST(x,'int')` and `GETPOSTINT()`
**Category:** Behavioral-silent. On 7.x, `is_numeric('1 ')` is false, so `GETPOST('x','int')` returns `''` and `GETPOSTINT('x')` returns 0. On 8.x they return
`'1 '` and 1. Measured end to end in `mailing_thirdparties::add_to_target()` (`thirdparties.modules.php:93-99`): the SQL filter becomes `s.client=1` instead of `s.client=0`.
Also `reception/card.php:490` and `compta/tva/quadri_detail.php` (`GETPOST('showall','int')==1`).
**Fix class:** Judgment. A per-site decision, or none (the 8.x result is arguably the intended one).
**Test:** `CharLooseCompareTest` primitives and the mailing real path.

### DELTA-041: The strict-mode lane must not display errors into HTTP responses
**Category:** Project-system (harness/ops). With `$dolibarr_strict_mode=1` and `display_errors=On`, vendored `nusoap.php:7294,7300` compile-time deprecations
(`(double)`, `(boolean)` casts) are printed before the XML, so `?wsdl` and every SOAP response are corrupt. In the strict lane, `WebservicesInvoicesTest`,
`WebservicesOrdersTest`, `WebservicesOtherTest`, `WebservicesThirdpartyTest` and `WebservicesUserTest` error and their dependents are skipped. Production is not
affected (the default mask hides `E_DEPRECATED`).
**Fix (harness):** the strict lane's web server should log (`log_errors=On`, `error_log=…`, `display_errors=Off`) rather than display. The PHPUnit process can keep
displaying. **Do not** patch nusoap (frozen).

### DELTA-042: PECL imap cannot be built on Debian 13 (the `php:8.5` image base)
**Category:** Dependency (ops). `libc-client2007e-dev` (UW c-client) is gone from Debian 13 trixie, and PECL `imap` needs it. Q6 option (a) ("install PECL imap on
8.5 hosts") therefore needs either a distribution that still ships c-client (Debian 12, some RHEL/Alpine builds) or c-client built from source. Otherwise option (b) (webklex)
becomes forced. The Phase 4 entry for Q6 should be re-confirmed with ops.

### DELTA-043: 8.5 deprecations in the test suite itself
`ReflectionMethod::setAccessible()` / `ReflectionProperty::setAccessible()` (no-op since 8.1, deprecated 8.5) at `test/phpunit/CommonObjectTest.php:832,857,881,905,931,1018,1042,1065,1174,1190,1199`,
`CDavLibTest.php:363` and `AiMcpApiBridgeTest.php:71`. Dynamic properties at `EmailCollectorTest.php:82,84` and `ExportTest.php:275`. These are harness-only and
Mechanical. Remove or guard them when the test suite moves to PHPUnit 9.6 (Q7).



## Phase 2 pilot updates (2026-10-14, `core/lib/functions.lib.php`, measured)

The pilot migrated `htdocs/core/lib/functions.lib.php` in the working copy (commits `4410ab4`, `306bd1f`). Then it ran AllTests, the characterization suite, the source scan
and the strict lane on uplifted@8.5. Results: 869 executed, 0 regressions against `BASELINE.md`, and 104,204 characterization cases equal to `golden/php8.5`.

| Card | Status after the pilot | Evidence |
|---|---|---|
| DELTA-013 | `functions.lib.php:1571` collapsed. **New consequence:** with the branch gone, `dolSetCookie()` sets no cookie on PHP 7.2 (`setcookie(array)` returns NULL, measured), while `check.php` still admits 7.1+ until Phase 5. DELTA-013 collapses therefore make the working copy 8.5-only in fact, ahead of the declared floor (DELTA-012). Same branch still at `main.inc.php:132` | probe on `doli-test:php72`, `PLAYBOOK.md` §5.5 |
| DELTA-026 | `isModEnabled(null)` at `:532,551,554` fixed by normalizing null to `''` inside the function (identical lookup, measured). Strict-lane first-party sites fall from 47 to 44. The **caller** that passes null is still unknown | `runs/uplifted-php85/strict-lane/STRICT_LANE_REPORT.md` |
| DELTA-009 | **Additional output-context site for the Q3 list:** `functions.lib.php:6885` (`dol_nboflines_bis`, `html_entity_decode($line)` with default flags). It drives PDF line counts, so 7.2 and 8.5 may wrap differently when text holds `&#039;`. Not edited (it matches the 8.5 oracle) | `architecture-critic` review |
| DELTA-003 | `functions.lib.php:11341` (legacy `:11342`) `fetchObjectByElement()` sets `->module` on `ProductCombination2ValuePair`, which has no parent class. The fix is `#[\AllowDynamicProperties]` on `htdocs/variants/class/ProductCombination2ValuePair.class.php:42`, outside the CommonObject/DolibarrApi pair the card names | strict lane |
| DELTA-008, 018, 021, 022, 027 | Left unchanged in this unit (Q2; output identical; Override 3; 0/100,088 differences; dormant) | `PLAYBOOK.md` §5.1 |

### DELTA-044: The strict-lane allowlist is line-keyed, so any edit above a known site trips the gate
**Category:** Project-system (harness). `harness/strict_allowlist_phase1.txt` lists `path:line` from the **legacy** tree. The pilot's net −1 line edit in `functions.lib.php`
moved the pre-existing deprecation at `:11342` to `:11341`, and `strict_lane_gate.py` reported it as "new" (exit 1). Every Phase 2–5 unit edit would do the same.
**Fix (harness, done):** `harness/remap_allowlist.py <working copy> e1d7e7c <allowlist>` maps each entry through `git diff -U0` against the seed commit. Entries inside edited
hunks are dropped and must prove themselves again. The gate is always run against the remapped list (`PLAYBOOK.md` §5.3 step 5). With it, the pilot shows 0 new sites.

---

## PROJECT-SYSTEM

### DELTA-001: The test harness is the prerequisite: PHPUnit lanes, DB dependency, deprecations invisible
**Category:** Project-system
**Where this code hits it:**
- `.github/workflows/travis-emulated.yml:93-97` (PHP 7.2 job), `:212-214` (`phpunit/phpunit ^7.5` for 7.2), `:216-217` (`phpunit ^8` with `--ignore-platform-reqs` for 8.5/latest), `:570-572` (runs `test/phpunit/AllTests.php`).
- `.travis.yml:45` (php 7.2 job), `:144-147` (apt php7.1/7.2), `:253-258` (`phpunit:^7.5` for 7.1-7.4), `:260-265` (`phpunit:^9` for 8.x). **The two CI definitions install different PHPUnit majors for the same PHP 8.5 lane (^8 vs ^9).**
- `.github/workflows/ci-on-cron-windows.yml:40` (`php_version: [7.4]`), `:55` (`phpunit:9.5`).
- `test/phpunit/phpunittest.xml:3-11`: PHPUnit ≤9 attributes (`backupStaticAttributes`, `convert*ToExceptions`). Lines `:16-18`: `<ini name="fail_on_deprecation|fail_on_warning|fail_on_notice">` are **not real php.ini directives**. I checked: `ini_set('fail_on_deprecation','On')` returns `false` on 8.5. They do nothing.
- `dev/setup/phpunit/setup_conf.sh:94,239` and `.travis.yml:384-385` write `error_reporting(E_ALL)` into conf.php. That is then overridden by `htdocs/filefunc.inc.php:236-249` (see DELTA-006), because `$dolibarr_strict_mode` is never set in CI.

**Source → Target:** PHPUnit ^7.5 (PHP 7.1-7.4) plus ^8/^9 (PHP 8) → a single PHPUnit line for PHP 8.5.
**Fix class:** Judgment (choice of PHPUnit line); the CI edits themselves are Mechanical.
**Blast radius:** Blocks every test-before-touch card. The suite is 151 test classes: 133 `addTestSuite` calls in `AllTests::suite()` (`test/phpunit/AllTests.php:167`), 322 `@depends`, 6 `@dataProvider`, 0 `withConsecutive`/`at()`/`setMethods`. `CommonClassTest.class.php:137-201` already uses `: void` fixtures, and `:517-550` already has `assertFileNotExistsCompat` shims.

**Evidence (actually ran):**
- PHPUnit **8.5.56** boots on PHP 8.5.11. But mocking an internal interface with a `mixed` return emits a warning (`Method offsetGet may not return value of type integer, its return declaration is ": ?mixed"`), and E_DEPRECATED raised by the code under test is printed, not failed.
- PHPUnit **9.6.38** boots cleanly with OK.
- PHPUnit ^7.5 cannot be installed without `audit.block-insecure false` (Composer security advisory PKSA-z3gr-8qht-p93v). CI already sets that at `.travis.yml:242` and `travis-emulated.yml:207`.

**Is the harness a prerequisite? YES:**
1. It cannot run without a live MariaDB/PostgreSQL and a generated conf.php, so it did not run here.
2. Even when it runs, deprecations are masked twice: by the Dolibarr error level (DELTA-006) and by PHPUnit not converting deprecations.
3. It has no characterization tests for the silent deltas. For example, `FunctionsLibTest::testPrice` (`test/phpunit/FunctionsLibTest.php:2646`) has no negative-zero case, and there are no tests at all for the HTML-flag or sort-tie cases.

**Suggested fix (minimal):**
- Remove the 7.x lanes.
- Settle on `phpunit/phpunit ^9.6` in both `.travis.yml` and `travis-emulated.yml`. No test changes are needed for 9.6.
- Do not move to PHPUnit 10+ in this pass. That would need a `phpunittest.xml` schema migration, removal of the `suite()` pattern, and an annotations→attributes migration.
- Add a CI-only `$dolibarr_strict_mode=1;` to the generated conf.php so E_DEPRECATED becomes visible. Optionally add `convertDeprecationsToExceptions="true"` (a real PHPUnit 9 attribute) in a non-blocking lane.

**Test note:** Before any code change, get a **green baseline run on PHP 8.5 with the current tree**. CI's PR lane already targets 8.5 (`travis-emulated.yml:77`), so confirm whether it is currently green. Then add the characterization tests named in DELTA-002/007/008/009/018/019/021/022.
**Confidence:** High for the facts above. Medium on PHPUnit 9.6's support window: it boots and passes on 8.5.11, but confirm its maintenance status.

### DELTA-006: The error-level model hides E_DEPRECATED, so 8.x deprecations are silent in production and in tests
**Category:** Project-system
**Where this code hits it:**
- `htdocs/filefunc.inc.php:236-249`. In both branches, `error_reporting(E_ALL & ~(… E_NOTICE | E_DEPRECATED))` applies unless `$dolibarr_strict_mode` is set.
- The `<8.4` branch references `E_STRICT` (`:238,240`). That is fine, because accessing the constant is deprecated only on 8.4+ and the branch never runs there.
- `htdocs/debugbar/class/DataCollector/DolPhpCollector.php:192-194` (E_STRICT guarded the same way).
- `htdocs/core/class/doldeprecationhandler.class.php` (`isDeprecatedReportingEnabled()` depends on `error_reporting() & E_DEPRECATED`).

**Source → Target:** On 7.2, nothing important is deprecated. On 8.5, hundreds of deprecations (ours and vendored) are emitted but discarded.
**Fix class:** Mechanical. Once PHP 7 is dropped, only the `else` branch is needed. **Do not change the default mask**, because behavior must match.
**Blast radius:** Global. It controls whether any of DELTA-003/005/014-020/026 or the vendored deprecations are ever seen.
**Suggested fix:** Keep production masking exactly as it is. Use strict mode in CI only (DELTA-001). The `<8.4` branch can be deleted once the floor is ≥8.4; keep it if the new floor is 8.0-8.3.
**Confidence:** High.

### DELTA-011: CI matrix and static-analysis PHP floors
**Category:** Project-system
**Where this code hits it:**
- `.github/workflows/phan.yml:25` (`PHAN_MIN_PHP: 7.2`, passed as `--minimum-target-php-version` at `:75-87`), `:52` (runs on PHP 8.4).
- `dev/tools/phan/config.php:341` (`target_php_version => '8.2'`).
- `phpstan.neon.dist:10` (`phpVersion: 80200`).
- `.github/workflows/phpstan.yml:36-39` (runs on 8.2).
- `.travis.yml:41-77` job matrix, `:144-165` and `:196-214` apt/alternatives for 7.1/7.2.
- `travis-emulated.yml:85-97`, `:188-190` (opcache is built in on 8.5; already handled).
- `ci-on-cron-windows.yml:39-40`.

**Source → Target:** analysis floors 7.2 (phan min) / 8.2 (targets) → 8.5.
**Fix class:** Mechanical.
**Blast radius:** About 16 config lines. The phpstan baseline (`dev/build/phpstan/phpstan-baseline.neon`, 499 lines) and the phan baseline (`dev/tools/phan/baseline.txt`, PhanUndeclaredProperty 290+) may shift when targets move to 8.5. Expect new findings (for example removed-function and deprecation rules); these are new analyzer failures, not runtime failures.
**Suggested fix:** Set PHAN_MIN_PHP and the target to the new floor, `phpVersion: 80500`, and run phpstan/phan on 8.5. Re-baseline in a separate commit.
**Confidence:** High.

### DELTA-012: Declared PHP floors (installer, module descriptors, composer manifest)
**Category:** Project-system
**Where this code hits it:**
- `htdocs/install/check.php:108-109` (`array(7,1,0)` error / `array(7,2,0)` warning).
- `htdocs/install/check.php:241` (`PHP_VERSION_ID <= 80300` IMAP check). Quirk: the check is skipped from 8.3.1 on, not from 8.4.
- `composer.json.disabled:27` (`"php": ">=7.1.0"`). The manifest is also stale against the vendored libs: restler `3.0.0-RC6` vs in-tree `3.1.0`; tcpdf `6.3.2` vs `6.11.4`; phpspreadsheet `>=1.12`.
- **67 `phpmin` declarations:** 61 × `array(7,0)`, 3 × `array(7,1)` (e.g. `htdocs/core/class/commondocgenerator.class.php:224`, `htdocs/core/modules/import/import_xlsx.modules.php:133`), 2 × `array(7,2)` (`htdocs/core/modules/modQuickMemo.class.php:169`, `htdocs/modulebuilder/template/core/modules/modMyModule.class.php:173`). Representative: `htdocs/core/modules/modImport.class.php:66`, `modApi.class.php:87`, `modDav.class.php:95`.
- Consumer: `htdocs/core/lib/admin.lib.php:1282`.

**Source → Target:** declared 7.x floors → the new floor.
**Fix class:** Mechanical (values only). `$phpmin` is a public property **value**, not a signature, so changing it doesn't break the no-signature-change rule. The ModuleBuilder template (`modMyModule.class.php:173`) is also what third-party modules are generated from.
**Blast radius:** 70 sites across about 65 files. All are leaf data.
**Suggested fix:** Raise check.php to the new floor. Optionally raise the descriptor `phpmin` values; they are lower bounds and remain truthful even if left alone.
**Confidence:** High.

### DELTA-013: Dead PHP-version branches
**Category:** Project-system
**Where this code hits it (20 sites, 19 live):**
- `htdocs/main.inc.php:132` (<70300 cookie params)
- `htdocs/core/lib/functions.lib.php:1571` (<70300 setcookie)
- `htdocs/core/db/mysqli.class.php:1482-1487` (>=80100 `parent::__construct()` vs deprecated `parent::init()`)
- `htdocs/core/modules/modBlockedLog.class.php:179`
- `htdocs/core/triggers/interface_99_modBlockedlog_ActionsBlockedLog.class.php:130`
- 7 mailing pages, `version_compare(phpversion(),'7.0','>=')`: `htdocs/admin/mails_emailing.php:77`, `mails_ingoing.php:89`, `mails_ticket.php:75`, `mails_passwordreset.php:75`, `htdocs/comm/mailing/targetemailing.php:99`, `card.php:112`, `advtargetemailing.php:117`
- `htdocs/install/inc.php:140`
- `htdocs/core/class/ldap.class.php:361,377` (8.3 `ldap_connect` single-URI) and `:536` (8.1)
- `htdocs/filefunc.inc.php:236`
- `htdocs/debugbar/class/DataCollector/DolPhpCollector.php:192`
- `htdocs/install/check.php:241`
- `htdocs/core/lib/geturl.lib.php:360` (inside a comment, inert)

**Source → Target:** dual-path → single path.
**Fix class:** Mechanical.
**Blast radius:** Low. Every branch already takes the PHP 8 path on 8.5, so behavior is unchanged. The `ldap_connect($host,$port)` 2-argument form (deprecated 8.3) is already avoided at `ldap.class.php:361-369`.
**Suggested fix:** Optional this pass. Collapsing the branches doesn't change behavior on 8.x. Leave the 8.1/8.3/8.4 branches if the new floor is below 8.4.
**Confidence:** High.

---

## BEHAVIORAL-SILENT (all test-before-touch)

### DELTA-002: Loose string↔number comparison (PHP 8.0 "saner string to number comparisons")
**Category:** Behavioral-silent
**Where this code hits it:**
- ~6,996 `==/!=` comparisons against numeric literals, 3,154 against `''`, 676 against `null`.
- 2,703 non-strict `in_array` (of 2,719), 35 `array_search`, 15 `case 0:` switch arms, 180 `switch` statements.
- High-likelihood subsets:
  - 30 × `GETPOST(...) ==/!= N`. GETPOST returns `''` when the parameter is absent. Example `htdocs/core/modules/mailings/thirdparties.modules.php:93`: `GETPOST("filter_client_thirdparties") == 0`. On 7.x, `''==0` is true, so "NorProspectNorCustomer" is shown. On 8.x it is false, so no label.
  - 19 × `getDolGlobalString(...) == N` (returns `''` when unset), e.g. `htdocs/core/modules/commande/doc/pdf_eratosthene.modules.php:1154` (`== -1`), `htdocs/takepos/index.php:254,297`.
  - 213 × `$action|$mode|$type|$status|$statut|$socid|$id ==/!= 0`.

**Source → Target:** `'' == 0` and `'abc' == 0`: true → false. `'1e1' == '10'` is unchanged. `"1 " == 1` (trailing whitespace) is now numeric (verified on 8.5.11).
**Fix class:** Judgment. Restoring the 7.x result needs a per-site decision (`(int)` cast vs `empty()`), and some sites may depend on the 8.x result by now, since CI has run on 8.x for years.
**Blast radius:** Highest in the codebase. It reaches across every module and into third-party modules that call the same helpers.
**Suggested fix:** None blanket. Fix only sites that a characterization test proves differ. No public signatures are affected.
**Test note:** For each high-likelihood site, write a table test run on **both** 7.2 and 8.5 (the CI lane already exists until it is dropped), using inputs `''`, `'0'`, `'abc'`, `null`, `'1 '`, `'-1'`. Record outputs from 7.2 as the oracle. Start with `thirdparties.modules.php:93-99` and the 19 `getDolGlobalString()==N` sites. They have the most visible output and the smallest setup.
**Confidence:** High that the semantics changed. Medium on how many sites actually diverge; that needs runtime evidence.

### DELTA-007: Sort stability (8.0) and ksort/krsort numeric-string ordering (8.2)
**Category:** Behavioral-silent
**Where this code hits it:**
- First-party counts: asort 52, arsort 48, sort 27, usort 21, ksort 18, array_multisort 11, krsort 10, uasort 8, rsort 1.
- Comparators that return 0 on ties, so tie order now becomes original order:
  - `htdocs/core/class/commondocgenerator.class.php:1398` `columnSort`, used at `:1428`. **This sets PDF column order for equal `rank`.**
  - `htdocs/core/class/html.formsetup.class.php:609` `itemSort` (via `:547`)
  - `htdocs/product/stock/stocktransfer/class/stocktransfer.class.php:427`
  - `htdocs/public/webportal/lib/webportal.lib.php:128` `menuSortInv` (5 call sites)
  - `htdocs/admin/system/modules.php:456` (and `:332-370`)
- I checked these and none return bool (no 8.0 "returning bool" deprecation).

**Source → Target:** unstable hybrid sort (for arrays over 16 elements) → stable sort. `ksort(SORT_REGULAR)` now uses PHP 8 numeric-string rules.
**Fix class:** Judgment. The 7.x tie order is implementation-defined and cannot be reproduced exactly. Instead, characterize and accept, or make ties deterministic.
**Blast radius:** About 205 sites. Output ordering in PDFs, menus, setup pages and exports.
**Suggested fix:** None by default. Where a test shows a visible difference, add an explicit tie-breaker. That changes internal comparator bodies only, not signatures.
**Test note:** For `columnSort`, generate a PDF column array with more than 16 columns that includes duplicate `rank` values. Snapshot the order on 7.2 and assert it on 8.5. Do the same for `menuSortInv` with tied ranks and for one `asort` over a price list with duplicate values.
**Confidence:** High that the semantics changed. Low on visible impact: most arrays are 16 elements or fewer, where the old sort was already insertion-sort-stable.

### DELTA-008: `number_format()` no longer returns "-0" (8.0); hits `price()`
**Category:** Behavioral-silent
**Where this code hits it:**
- **`htdocs/core/lib/functions.lib.php:4651`** (`price()`: `number_format((float) $amount, $nbdecimal, …)`), `:4756` and `:4831` (inside `price2num()`).
- `htdocs/core/lib/functions2.lib.php:2810`
- `htdocs/accountancy/class/accountancyexport.class.php:1192-1198` (fixed-width export)
- `htdocs/compta/prelevement/class/bonprelevement.class.php:2060,2248,2536,2851` (SEPA totals)
- `htdocs/accountancy/class/accountingjournal.class.php:852,1166`
- `htdocs/core/lib/functionsnumtoword.lib.php:157,323,390`
- 25 sites in total.

**Source → Target:** `number_format(-0.001, 2)` gave `"-0.00"` on 7.x and gives `"0.00"` on 8.x (verified: `number_format(-0.01)` returns `"0"`).
**Fix class:** Judgment. Reproducing the 7.x "-0,00" would mean deliberately keeping a known quirk. The brief says known quirks must match, so a decision is required.
**Blast radius:** `price()` is the most-called formatter: every amount on screen, PDF and email. Accounting exports and SEPA totals are compliance-relevant.
**Suggested fix:** Decide per output channel. If parity is required, add a private (non-public) wrapper that restores the sign for values that round to zero. `price()`'s signature stays the same.
**Test note:** Add to `FunctionsLibTest::testPrice` (`test/phpunit/FunctionsLibTest.php:2646`): `price(-0.001)`, `price(-0.004, 0, $langsfr)`, `price2num(-0.0001,'MT')`, plus an `accountancyexport` line with debit `-0.001`. Record results on 7.2 and assert on 8.5.
**Confidence:** High.

### DELTA-009: HTML encode/decode default flags changed (8.1: ENT_COMPAT → ENT_QUOTES|ENT_SUBSTITUTE|ENT_HTML401)
**Category:** Behavioral-silent
**Where this code hits it:** 83 native calls without explicit flags (of 201 total). Our wrapper `dol_htmlentities` (`functions.lib.php:6796`) already pins flags and is not affected.
- Accounting journal CSV exports (41): `htdocs/accountancy/journal/sellsjournal.php` (16, e.g. `:1239,1241`, `html_entity_decode($k)`), `purchasesjournal.php` (11), `cashsellsjournal.php` (10), `expensereportsjournal.php` (4), `bankjournal.php` (3).
- Others: `htdocs/webportal/controllers/abstractdocument.controller.class.php` (4), `htdocs/core/class/doleditor.class.php` (4), `htdocs/takepos/class/dolreceiptprinter.class.php` (3), `htdocs/core/filemanagerdol/connectors/php/connector.lib.php` (3), `htdocs/admin/fediverse.php` (3), `htdocs/core/class/CMailFile.class.php` (2), `htdocs/core/lib/functions.lib.php:6886`, `htdocs/main.inc.php` (1), `htdocs/core/class/smtps.class.php` (1), and others.

**Source → Target:**
- `'` is now encoded as `&#039;` and decoded back.
- Invalid UTF-8 now gives a U+FFFD substitution instead of `""`. Verified: `htmlspecialchars("a\x80b")` returns `"a�b"`, where 7.x returned an empty string.

**Fix class:** Mechanical. Passing `ENT_COMPAT | ENT_HTML401` explicitly reproduces 7.x behavior and works on both versions.
**Blast radius:** 83 sites in about 27 files. Mostly export/CSV and mail paths.
**Suggested fix:** Add the 7.x flags explicitly at each site. Only do this after deciding whether the 8.1 behavior (safer escaping) should be kept for HTML output contexts. That is a security vs parity decision, so mark the output-context sites Judgment.
**Test note:** Export a sales journal with a third-party account label `L'Atelier` and a description containing a malformed byte. Byte-compare the CSV from 7.2 and 8.5.
**Confidence:** High.

### DELTA-021: Polyfill vs native semantics; strpos/substr edge cases (8.0)
**Category:** Behavioral-silent
**Where this code hits it:**
- Polyfills at `htdocs/core/lib/functions.lib.php:56-125`: `utf8_encode`/`utf8_decode`/`str_starts_with`/`str_ends_with`/`str_contains`, all behind `function_exists`. They are dead on 8.x, since the native functions win.
- The polyfill `str_contains($h,'')` returns **false**; native returns **true**. 7 call sites: `htdocs/emailcollector/class/emailcollector.class.php:2576` (empty `$referencetmp` decides whether references get appended), `htdocs/core/triggers/interface_20_all_Logevents.class.php:173`, `htdocs/website/class/website.class.php:2057,2066`, `htdocs/core/lib/modulebuilder.lib.php:919,922`, `htdocs/modulebuilder/index.php:3322`.
- There are no first-party callers of `utf8_encode`/`utf8_decode`/`str_starts_with`/`str_ends_with`.
- 8.0 `strpos($h,'')` changed from false+warning to `0`, and `substr()` past the end changed from `false` to `""`. Example: `htdocs/core/lib/bank.lib.php:528` (`strpos($numbers, substr($ccc,$i,1)) === false`).

**Fix class:** Judgment.
**Blast radius:** Low. 7 sites plus unknown empty-needle `strpos` sites.
**Suggested fix:** None needed for 8.5 unless a test shows a difference. The polyfills can stay; they are inert on 8.x.
**Test note:** EmailCollector: process a message whose `References` header splits into an empty token. Compare `origin_references` on 7.2 vs 8.5. Bank: run `checkBanForAccount`-style RIB validation with a short `$ccc`.
**Confidence:** Medium.

### DELTA-022: `round()` re-implementation (8.4) and float edge cases
**Category:** Behavioral-silent
**Where this code hits it:** 282 first-party `round()` calls. The central one is `htdocs/core/lib/functions.lib.php:4817` (`price2num()` rounding to MU/MT/MS/CU/CT/CR).
**Source → Target:** 8.4 removed "pre-rounding" (GH-12143). Values within 1 ulp of a .5 boundary (e.g. `0.49999999999999994`) now round differently. Normal 2-decimal money values were unchanged in my probes (`round(5.045,2)=5.05`, `round(5.055,2)=5.06`, `round(1.955,2)=1.96`).
**Fix class:** Judgment.
**Blast radius:** Wide but low-probability. Invoice totals and VAT.
**Test note:** Property test: over about 10⁵ random 2-to-8-decimal amounts × rounding modes, compare `price2num($x,'MT')` and `price2num($x,'MU')` on 7.2 vs 8.5. Include known-hard values: 1.005, 2.675, 1.4999999999999999, 0.285.
**Confidence:** Medium. I did not have a 7.2 binary here to diff against.

### DELTA-023: Locale: float→string, LC_CTYPE default, case-mapping (8.0/8.2)
**Category:** Behavioral-silent
**Where this code hits it:**
- `htdocs/filefunc.inc.php:41` (`setlocale(LC_NUMERIC,'C')`) already neutralizes the 8.0 change to locale-independent float→string.
- `htdocs/core/class/lessc.class.php:2204-2225` and `htdocs/core/lib/functions.lib.php:6529-6534` save and restore LC_NUMERIC.
- `sprintf('%f')` is still locale-aware but runs under 'C'.
- 8.0 no longer inherits LC_CTYPE from the environment (here it is `C.UTF-8`), and 8.2 makes `strtolower`/`ucfirst` ASCII-only. This affects ctype_* (8 first-party sites), `escapeshellarg` (13 sites) and `basename` with non-ASCII names. Probes on 8.5 kept UTF-8 intact.

**Fix class:** None, or Judgment where a site runs under an ISO-8859 server locale.
**Blast radius:** Low (mitigated).
**Test note:** On a 7.2 host with `LANG=fr_FR.ISO-8859-1`, generate a thumbnail and a PDF→image conversion for a file named `fiché é.pdf`. Compare the shell command strings and the output file names with 8.5.
**Confidence:** Medium.

### DELTA-024: mysqli throws exceptions by default (8.1)
**Category:** Behavioral (mostly handled)
**Where this code hits it:**
- Handled: `htdocs/core/db/mysqli.class.php:356-360` (query wrapped in try/catch Throwable, then `$ret=false`), `:234`, `:270`. `mysqli_report` is commented out at `:257`; prepare/execute are documented at `:1366,1438`.
- Residual uncaught calls: `$this->db->query("SET collation_connection = …")` at `:156` and `:186`, and `set_charset` at `:135,178`.

**Fix class:** Mechanical (wrap in the existing try style).
**Test note:** Connect with a deliberately invalid `$dolibarr_main_db_collation`. On 7.2 the connection stays usable with a logged error; on 8.5 confirm it does not abort with an uncaught `mysqli_sql_exception`.
**Confidence:** Medium. I could not exercise this without a DB.

---

## API REMOVED / CHANGED (including reflection and runtime-type breakage)

### DELTA-003: Dynamic properties deprecated (8.2), including the CommonObject magic and Restler injection
**Category:** API-changed (deprecation now, Error in PHP 9)
**Where this code hits it:**
- `htdocs/core/class/commonobject.class.php:61` uses `DolDeprecationHandler`. In `htdocs/core/class/doldeprecationhandler.class.php`, `__set` ends with `$this->$name = $value`. **Proven on 8.5: a dynamic property assigned inside `__set` still emits "Creation of dynamic property … is deprecated", so the magic does not suppress it.**
- There are 0 `#[\AllowDynamicProperties]` in our code.
- The phan baseline reports `PhanUndeclaredProperty: 290+ occurrences` across 114 file suppressions (`dev/tools/phan/baseline.txt:12,31-…`), a proxy for dynamic writes. Examples: `htdocs/core/actions_addupdatedelete.inc.php`, `htdocs/core/actions_massactions.inc.php`, `htdocs/core/class/cgenericdic.class.php`.
- **Restler injects `$r->restler` into every API class** (`htdocs/includes/restler/framework/Luracast/Restler/Scope.php:126`). `DolibarrApi` (`htdocs/api/class/api.class.php:34`) does not declare `$restler`, and there are 56 subclasses. Proven: "Creation of dynamic property Things::$restler is deprecated" on every API request.

**Fix class:** Mechanical.
**Blast radius:** CommonObject is the base class of nearly every business object. The pattern crosses into every third-party DoliStore module that extends CommonObject or DolibarrApi.
**Suggested fix:** Add `#[\AllowDynamicProperties]` to `CommonObject` (child classes inherit it) and to `DolibarrApi`. Under PHP 7 an attribute line is just a comment, and it is **not** a signature change.
**Constraint flag:** do **not** declare new typed or public properties on these base classes instead. A third-party subclass that already declares `protected $restler` or a same-named property with a different visibility or type would fatal. That would break the no-public-API-change rule.
**Test note:** Not silent. Verify with strict mode in CI: the deprecation count for one API GET and one invoice create should drop to 0 for these classes.
**Confidence:** High.

### DELTA-004: Internal-function TypeErrors and arithmetic on non-numeric strings (8.0): runtime fatals
**Category:** API-changed (fails at runtime on the code path)
**Where this code hits it:** I can't enumerate this statically. Proven behaviors on 8.5.11:
- `'' + 1`, `'abc' * 1.5` and `-''` throw TypeError (7.x: warning plus 0).
- `count(null)`, `count('x')`, `in_array(1,null)`, `implode(',',null)`, `array_merge([],null)` throw TypeError (7.x: warning).
- `str_repeat('x',-1)` and `array_combine` with a length mismatch throw ValueError.
- `1 % 0` throws DivisionByZeroError.

Codebase exposure:
- 2,719 `in_array`, 774 `max/min`, plus `count()` throughout.
- `price2num('')` returns `''` (`functions.lib.php:4705-4849`), so `price2num(x) * y` without a cast would throw. Only 1 uncast arithmetic site was found: `htdocs/expedition/dispatch.php:364`, which is safe because 'MS' rounding returns a numeric string.

**Fix class:** Judgment (per failing path).
**Blast radius:** Potentially any page. In practice, years of 8.x CI and production have already flushed most of these out.
**Suggested fix:** Find them at runtime. Run the PHPUnit suite plus a crawl of the main lists and cards under 8.5 with `display_errors` and an error log, and grep the logs for `TypeError|ValueError|DivisionByZeroError`. Fix with local casts; never by changing signatures.
**Test note:** Characterize empty-form submissions (all inputs `''`) on invoice/order/product create pages and quantity-dispatch pages, on 7.2 vs 8.5.
**Confidence:** Medium (exposure is real; the count is unknown).

### DELTA-005: Passing null to non-nullable internal parameters (8.1 deprecation; TypeError in PHP 9)
**Category:** API-deprecated
**Where this code hits it:** ≥324 calls of native string functions applied directly to `$obj->…` DB row properties, where a NULL column arrives as `null`. Examples are in `trim/strlen/explode/preg_match/str_replace/substr/html_entity_decode(..$obj->..)`. The 291 GETPOST-fed calls are safe, because GETPOST always returns a string.
**Fix class:** Judgment. A `(string)` cast keeps current behavior exactly.
**Blast radius:** Wide but non-fatal on 8.5. Hidden by DELTA-006.
**Suggested fix:** Defer unless strict-mode CI shows a site is hot. A `(string)` cast at call sites preserves results exactly; never add nullable types to public functions.
**Confidence:** Medium (count is a grep proxy).

### DELTA-010: ext/imap removed from PHP core (8.4)
**Category:** API-removed
**Where this code hits it:** 45 `imap_*` calls:
- `htdocs/emailcollector/class/emailcollector.class.php` (26; native path from `:1336-1354`)
- `htdocs/admin/emailcollector_card.php` (12; `:562-600`)
- `htdocs/emailcollector/lib/emailcollector.lib.php` (7; `:120,138,160`, unguarded, but only reachable from the native path)
- Guards: `emailcollector.class.php:1338`, `emailcollector_card.php:562`, `:594`. Install check: `htdocs/install/check.php:241`.
- Alternative path: `MAIN_IMAP_USE_PHPIMAP` using webklex (`emailcollector.class.php:1126-1127,1202`; `emailcollector_card.php:409-410`).

**Source → Target:** ext/imap bundled → PECL `imap` only.
**Fix class:** Judgment (ops/config). Either install PECL imap on 8.5 hosts, or switch collectors to `MAIN_IMAP_USE_PHPIMAP=1`. The second option is a data/config change, not a schema change.
**Blast radius:** The EmailCollector module, including ticket/lead creation from mail.
**Test note (silent part):** Proven here, without ext/imap: webklex left `From: =?ISO-8859-1?Q?Andr=E9?= <a@b.c>` **undecoded** as the personal name, while the UTF-8 B-encoded Subject decoded correctly. Its fallback paths at `htdocs/includes/webklex/php-imap/src/Header.php:242,342,464` and `Attachment.php:258` differ from `imap_utf8`/`imap_mime_header_decode`. Before switching, replay a corpus of real `.eml` files (ISO-8859-1/Q, UTF-8/B, attachments with encoded names) through both paths. Diff the subject, from-name, attachment filenames and the actions each collector rule triggers.
**Confidence:** High (removal); Medium (extent of the decoding differences).

### DELTA-014: 8.5 deprecations of no-op "close/free" functions
**Category:** API-deprecated (no-ops since 8.0)
**Where this code hits it (12):**
- `curl_close`: `htdocs/core/lib/geturl.lib.php:472`, `htdocs/paypal/lib/paypal.lib.php:554`
- `finfo_close`: `htdocs/core/actions_setmoduleoptions.inc.php:222`, `htdocs/core/lib/files.lib.php:2581`
- `imagedestroy`: `htdocs/core/class/html.formother.class.php:1046`, `htdocs/core/lib/images.lib.php:424,427,518,868,869`
- `xml_parser_free`: `htdocs/core/class/rssparser.class.php:379`, `htdocs/takepos/class/dolreceiptprinter.class.php:782`

All four emit "deprecated since 8.5" (verified).
**Fix class:** Mechanical (delete the call; behavior is identical on ≥8.0).
**Blast radius:** 12 sites, 7 files.
**Confidence:** High.

### DELTA-015: `get_class()` without an argument (8.3)
**Category:** API-deprecated
**Where this code hits it (6):**
- `htdocs/core/class/commonobject.class.php:1014,1021`
- `htdocs/core/db/sqlite3.class.php:265`
- `htdocs/core/modules/project/doc/doc_generic_project_odt.modules.php:759`
- `htdocs/core/modules/project/task/doc/doc_generic_task_odt.modules.php:662,842`

(`get_called_class()` at `htdocs/expensereport/class/expensereport_ik.class.php:174,220,267,310` is not deprecated.)
**Fix class:** Mechanical. Use `self::class`, **not** `static::class`; no-arg `get_class()` returns the defining class.
**Confidence:** High.

### DELTA-016: `xml_set_object()` and string-name handlers (8.4)
**Category:** API-deprecated
**Where this code hits it:** `htdocs/core/class/rssparser.class.php:371` (`xml_set_object`), `:373` and `:375` (handlers given as string method names). The same pattern was proven deprecated in nusoap.
**Fix class:** Mechanical: `xml_set_element_handler($p, [$this,'feed_start_element'], [$this,'feed_end_element'])`, then drop `xml_set_object`. Internal only; signatures unchanged.
**Test note:** Parse one RSS 2.0 and one Atom fixture through `RssParser::parser()`. Snapshot the items before and after.
**Confidence:** High.

### DELTA-017: Session save handler passed as 6 separate callables (8.4)
**Category:** API-deprecated
**Where this code hits it:** `htdocs/core/lib/phpsessionindb.lib.php:348`, active when `$php_session_save_handler=='db'` (`htdocs/main.inc.php:115-116`). Verified on 8.5: "Providing individual callbacks instead of an object implementing SessionHandlerInterface is deprecated".
Related edge: `dolSessionRead` returns `$obj->session_variable` (`:82-126`). A NULL column there makes PHP 8 report "Failed to read session data".
**Fix class:** Mechanical. Add a small internal class implementing `SessionHandlerInterface` that delegates to the existing `dolSession*` functions. The functions themselves stay unchanged and public. The `#[\ReturnTypeWillChange]` attribute handles the tentative return types.
**Test note:** Log in, write a session variable, then read and destroy it under the DB session handler on 7.2 and 8.5. Compare the `llx_session` row contents.
**Confidence:** High.

### DELTA-018: `FILTER_SANITIZE_STRING` (8.1) in GETPOST 'san_alpha'
**Category:** API-deprecated (still works on 8.5)
**Where this code hits it:** `htdocs/core/lib/functions.lib.php:1440`. GETPOST is the central input function; `san_alpha` is already logged as deprecated at `:1439`.
**Fix class:** Judgment. Exact emulation means strip tags (with the filter's own rules), remove NULs, and encode `'`→`&#39;` and `"`→`&#34;`. `strip_tags()` is **not** byte-identical.
**Suggested fix:** Leave as-is for 8.5. Emulate only if PHP 9 is in scope.
**Test note:** Table-test `GETPOST('x','san_alpha')` with `<b>a</b>`, `a<b`, `"q'`, `\0`, `&amp;`, malformed tags and unclosed `<`. Record results on 7.2 as the oracle.
**Confidence:** High.

### DELTA-019: `auto_detect_line_endings` (8.1)
**Category:** API-deprecated (the ini setting is still honored on 8.5)
**Where this code hits it:** `htdocs/core/modules/import/import_csv.modules.php:211`, `htdocs/core/modules/mailings/xinputfile.modules.php:147,224`. The comment at `htdocs/core/modules/modImport.class.php:66` names it as the reason for the floor.
**Fix class:** Judgment (keep; or implement CR-only line splitting manually for exact parity).
**Test note:** Import a CR-only (classic Mac) CSV and a CRLF CSV. Compare row counts and the first row's fields on 7.2 vs 8.5.
**Confidence:** High.

### DELTA-020: `trigger_error(…, E_USER_ERROR)` (8.4)
**Category:** API-deprecated
**Where this code hits it:** `htdocs/core/class/doldeprecationhandler.class.php:176` (`__call` on an undefined method, which reaches every CommonObject), `htdocs/core/db/DoliDB.class.php:461`, `htdocs/datapolicy/admin/setup.php:45`.
**Fix class:** Judgment. Swapping in an exception changes semantics, because it becomes catchable by callers' `catch (Exception)`.
**Suggested fix:** Keep it (still fatal, plus a deprecation) or use `trigger_error(E_USER_WARNING)` followed by `exit(255)`. Do not change it to `throw`.
**Confidence:** High.

### DELTA-025: `mb_convert_encoding(…, 'HTML-ENTITIES')` (8.2)
**Category:** API-deprecated
**Where this code hits it:** `htdocs/core/class/translate.class.php:1150` (currency sign rendering).
**Fix class:** Mechanical: `mb_chr((int) $unicode, 'UTF-8')`, or `html_entity_decode('&#'.$u.';', ENT_QUOTES|ENT_HTML5, 'UTF-8')`.
**Test note:** Snapshot `getCurrencySymbol()` for every row in `llx_c_currencies` that has `unicode`.
**Confidence:** Low. 8.2's UPGRADING notes list it as deprecated, but 8.5.11 here emitted no deprecation even with a custom handler. Verify on the target build.

### DELTA-026: Runtime-only deprecations (8.1 float→int, 8.3/8.5 string increment, 8.5 null array offset)
**Category:** API-deprecated
**Where this code hits it:** No static evidence in our code (lint is clean; the column counters in `export_excel2007.modules.php:591-608` are ints). Proven in the vendored PhpSpreadsheet (DELTA-029).
**Fix class:** Judgment, driven by runtime evidence from the strict-mode CI lane.
**Confidence:** Medium.

### DELTA-027: Dormant or dev-only items
- `libxml_disable_entity_loader` (deprecated 8.0): 9 sites, all behind `if (LIBXML_VERSION < 20900)`. Local libxml is 20913, so none execute: `htdocs/core/tpl/login.tpl.php:571`, `htdocs/core/class/rssparser.class.php:346`, `htdocs/core/lib/functions.lib.php:6404`, `htdocs/core/lib/website.lib.php:1409`, `htdocs/takepos/class/dolreceiptprinter.class.php:774`, `htdocs/admin/tools/update.php:79`, `htdocs/admin/system/dolibarr.php:85`, `htdocs/api/class/api_setup.class.php:2955`, `htdocs/blockedlog/admin/filecheck.php:269`. No action.
- `${var}` interpolation (8.2): `dev/build/makepack-dolibarr.php:1091-1104,1260-1261,1341-1375` (28 sites) and `test/phpunit/CodingPhpTest.php:633`. Mechanical; dev tooling only.
- Method-level `static` variables (8.1 sharing change): 11 sites. The only ones inside class methods are `htdocs/core/db/sqlite3.class.php:1352`, `htdocs/emailcollector/class/emailcollector.class.php:4521-4522` and `htdocs/ai/class/emailcleaner.class.php:439`. No subclass overrides were observed. Low.
- `range()` with multi-character letters (8.3 now warns): `htdocs/core/modules/export/export_excel2007.modules.php:663` (`enableAutosize('A','AB')` uses only the first byte, as on 7.x, but now warns). Behavior is unchanged.

---

## DEPENDENCY (vendored `htdocs/includes/**`: FROZEN, report only)

None of the vendored libs below hard-fails on the code paths Dolibarr uses on 8.5. Their deprecations will flood logs if E_DEPRECATED is ever enabled, and several call APIs that are removed in PHP 9. Any vendor fix requires unfreezing `htdocs/includes` (**violates this pass's constraint**).

Totals from the vendored lint on 8.5: 327 implicit-nullable parameters, 19 `case …;`, 3 `(boolean)`, 1 `(double)`, 1 `${}`, 2 `$http_response_header`, and 1 compile **fatal** in a test file (`symfony/var-dumper/Tests/CliDumperTest.php:512`, `$GLOBALS` write). CI parallel-lint already excludes that file (`.travis.yml:448`).

### DELTA-028: webklex/php-imap 2.7.2 (2021) plus bundled illuminate 8.83.23, nesbot/carbon 2.61.0, symfony 4.4/5.4, and shipped dev deps
**Category:** Dependency
**Where this code hits it:** `htdocs/emailcollector/class/emailcollector.class.php:52-54,1127`, `htdocs/admin/emailcollector_card.php:49-50,410`.
**Findings (ran):**
- Loads on 8.5. Connection-refused handling works. Header parsing works, with the decoding difference from DELTA-010.
- Deprecations: `src/Header.php:515-527` (`case;`), `src/Connection/Protocols/ImapProtocol.php:444` (`(boolean)`), `src/Attribute.php:100-135` (ArrayAccess tentative types), Carbon `createFromTimestamp` vs 8.4's `DateTime::createFromTimestamp` (deprecation only), `illuminate/collections/Enumerable.php:296` (implicit nullable), plus 71 more implicit-nullable sites.
- The bundle ships `phpunit/phpunit 4.8.36`, `phpspec/prophecy 1.10.3` and other dev dependencies. They are not loaded at runtime.

**Blast radius:** **This becomes load-bearing.** Once ext/imap is gone (DELTA-010), it is the only IMAP path unless PECL imap is installed. An upgrade (webklex 5.x/6.x) would be a coordinated, major-version bump with API changes in `emailcollector*`.
**Confidence:** High (load and parse); Medium (full IMAP session, which was not exercised against a server).

### DELTA-029: phpoffice/phpspreadsheet 1.12.0 (2020-04)
**Category:** Dependency
**Where this code hits it:** `htdocs/core/modules/export/export_excel2007.modules.php:213-214`, `htdocs/core/modules/import/import_xlsx.modules.php`.
**Findings (ran):** Writing an XLSX, reading it back, a formula calculation (`=A2*2` gave 3), and CSV write/read all work on 8.5. Deprecations seen:
- `Reader/Security/XmlScanner.php:67` (`libxml_disable_entity_loader`, 18× per load)
- `Worksheet/Worksheet.php:2565` and `Reader/Csv.php:385` (string increment, 8.3/8.5)
- `Calculation/Calculation.php:2441` (null array offset, 8.5)
- `Writer/Xlsx/StringTable.php:45` (implicit float→int)
- `Reader/Xlsx.php:345` (`${}`)
- `Reader/Csv.php:346` (`auto_detect_line_endings`)
- `Worksheet/Iterator.php:45-83` (tentative return types)
- `Calculation/DateTime.php:521-553` (`strftime`, deprecated 8.1, removed in PHP 9)
- `Calculation.php:4605` (`E_USER_ERROR`)
- 81 implicit-nullable parameters

**Blast radius:** XLSX import/export. Not broken on 8.5. **PHP 9 will break it** (`strftime`, and null/float coercions becoming TypeErrors). An upgrade to 1.29+/2.x is a major bump with API changes (`getCellByColumnAndRow` was removed in 2.x and is used at `export_excel2007.modules.php:597,605`).
**Confidence:** High.

### DELTA-030: Luracast Restler 3.1.0 (the REST API framework)
**Category:** Dependency
**Where this code hits it:** `htdocs/api/index.php`, `htdocs/api/class/api.class.php:34` (56 API classes).
**Findings (ran):** Route `GET things/{id}?sortfield&limit` resolved with correct type coercion and JSON output on 8.5. Deprecations:
- `Routes.php:137` (`ReflectionParameter::getClass()` and `isArray()`, deprecated 8.0, 4× per class)
- `Restler.php:1061` (`ReflectionMethod::setAccessible()`, deprecated 8.5)
- `Util.php:42` (`(boolean)`, 8.5)
- `Scope.php:126` (dynamic `$restler`, see DELTA-003)
- `UI/Tags.php:214-260` and `Flash.php:155-170` (tentative types)
- 19 implicit-nullable parameters (e.g. `RestException::__construct`, `Restler::composeHeaders`, `Data/Validator::*`)

There is no maintained Restler 3.x line, so this is a no-equivalent-upgrade risk for PHP 9.
**Confidence:** High.

### DELTA-031: nusoap 0.9.11 (SOAP webservices; 16 files in `htdocs/webservices` load it)
**Category:** Dependency
**Findings (ran):** A `nusoap_server` with WSDL and a complex type served a request with no fault; client envelope serialization works. Deprecations:
- `nusoap.php:7294` (`(double)`), `:7300` (`(boolean)`)
- `:6814` (`xml_set_object`), `:6816-6817` (string handlers)
- `:6929` (`xml_parser_free`)
- `:4671` (strpos null haystack)
- `:4654-4655` (undefined SERVER_NAME/PORT under CLI)
- `:6145` (Array to string conversion)

**Dormant fatal:** `lib/Mail/mime.php:186,841,1278` and `lib/Mail/mimePart.php:606` use `each()`, and `mime.php:478,765,810` / `mimePart.php:333,381` use `get_magic_quotes_runtime()`. Both were **removed in 8.0**, so these files fatal with "Call to undefined function" if loaded. They are only reachable via `nusoapmime.php`, which Dolibarr never includes.
**Confidence:** High.

### DELTA-032: Lusitanian OAuth (`htdocs/includes/OAuth`)
**Category:** Dependency
**Findings (ran):**
- **Dormant fatals on PHP 8:** `OAuth2/Service/Pocket.php:88` and `OAuth2/Service/Buffer.php:111`. "Declaration … must be compatible with AbstractService::requestAccessToken($code, $state = null)": a signature (LSP) mismatch that was a warning on 7.x and is fatal on 8.x. Dolibarr only uses Generic/GitHub/Google/Microsoft/Microsoftapp/Stripe (`htdocs/core/modules/oauth/*`), so these classes are never autoloaded.
- `Common/Http/Client/StreamClient.php:109,117` (`$http_response_header`, deprecated 8.5). This is on the token-exchange path when the stream client is used.
- 56 implicit-nullable parameters.

**Confidence:** High.

### DELTA-033: swiftmailer 6.3.0 (end of life since 2021) plus egulias/doctrine lexer
**Category:** Dependency
**Where this code hits it:** `htdocs/core/class/CMailFile.class.php:662-670`.
**Findings (ran):** Building a MIME message with a UTF-8 subject/name, an attachment and a multipart body works; RFC email validation works; SMTP connection failure gives `Swift_TransportException`; serialization works. Deprecations:
- `Message.php:46`, `MimePart.php:30`, `Attachment.php:30`, `SmtpTransport.php:36` (8.2 callables of the form `["Swift_Message","Swift_Mime_SimpleMessage::__construct"]`)
- `Transport/EsmtpTransport.php:324` (`E_USER_ERROR`)
- 9 `__sleep`/`__wakeup` (8.5 soft deprecation, no runtime notice)
- 25 implicit-nullable parameters

The successor (symfony/mailer) is a different API: a coordinated replacement, not a bump.
**Confidence:** High.

### DELTA-034: TCPDF 6.11.4 (Dolibarr-patched) and tcpdi
**Category:** Dependency
**Findings (ran):** HTML table, EAN13 and QR barcodes, a PNG image, and `Output('S')` all work. tcpdi import/useTemplate works.
- The Dolibarr patch at `tcpdf.php:2003` (`getDolGlobalInt`) means it cannot be swapped out without re-applying the patch.
- `tcpdf.php:1905` emits an `@`-suppressed `E_USER_DEPRECATED` "TCPDF is deprecated: migrate to tc-lib-pdf" unless `TCPDF_SILENCE_DEPRECATION` is defined. This isn't tied to a PHP version, but any error handler that ignores `@` will log it on every PDF.
- composer.json.disabled pins 6.3.2 (stale).

**Confidence:** High.

### DELTA-035: sabre/dav 4.6.0, vobject 4.5.4, http 5.1.10, xml 2.2.6
**Category:** Dependency
**Findings (ran):** RRULE expansion (3 events), vCard parse, and DAV PROPFIND returning 207 all work. Only 50 implicit-nullable deprecations. Low risk.
**Confidence:** High.

### DELTA-036: geoip2.phar plus the legacy PECL geoip path
**Category:** Dependency
**Findings (ran):** The phar loads (63 files) and all key classes resolve; a missing DB gives `InvalidArgumentException`. Deprecations: `Model/AbstractModel.php:63`, `Record/AbstractRecord.php:57` (jsonSerialize tentative types), and implicit nullable in the MaxMind/GeoIp2 exception constructors.
- The `GEOIP_VERSION='php'` path needs PECL geoip, which has no PHP 8 release. It is guarded (`htdocs/core/class/dolgeoip.class.php:118-123,224-234`), so lookups **silently return ''**. That is a silent functional loss for installs using that setting; switching to GeoIP2 is an ops change.

**Confidence:** High (phar); Medium (PECL geoip availability).

### DELTA-037: Long tail of vendored libs (all ran on 8.5)
- **printipp**: dynamic properties at `BasicIPP.php:150,153,934,1085` (8.2).
- **php-iban**: dynamic property at `oophp-iban.php:9`.
- **geoPHP**: `case;` at `lib/adapters/WKB.class.php:171-195` and `EWKB.class.php:58-82` (8.5).
- **parsedown**: `Parsedown.php:897` (implicit nullable).
- **maximebf/debugbar**: 15 implicit-nullable; bridge classes need absent deps (Monolog/Twig), which is expected.
- **stripe-php 10.7.0**: 1 implicit-nullable; `RecipientTransfer` is not autoloadable (pre-existing).
- **odtphp**: generating an ODT from `htdocs/install/doctemplates/invoices/template_invoice.odt` works; `odf.php:819` passes null to `htmlspecialchars` (8.1).
- **pclzip**: magic-quotes calls are guarded by `function_exists` (`pclzip.lib.php:5077,5110`).
- **mike42/escpos 3.0**: clean.
- **mobiledetect 2.8.41**: clean.

### DELTA-038: PHP extensions and PECL availability on 8.5 hosts
**Category:** Dependency (ops)
- `imap`: PECL only from 8.4 (DELTA-010).
- `geoip`: no PHP 8 build (DELTA-036).
- opcache is built in on 8.5 (`travis-emulated.yml:188-190` already accounts for this).
- Present and OK locally: curl, gd, intl, mbstring, mysqli, pgsql, ldap, soap, xml, zip, tidy, calendar, iconv.

---

## Constraint check (htdocs/includes frozen; no DB schema change; no public signature change)

- **No card requires a public signature change.** Our code has zero implicit-nullable or other compile-time deprecations, so 8.4's explicit-nullable rule never forces `?Type` onto public APIs.
- **Would violate if done the "obvious" way:**
  - DELTA-003: declaring `public $restler` or other properties on `DolibarrApi`/`CommonObject` could fatal in third-party subclasses. Use `#[\AllowDynamicProperties]` instead.
  - DELTA-020: converting `E_USER_ERROR` to `throw` changes caller-visible semantics.
- **Needs an explicit quirk-parity decision:** DELTA-008 (`-0` in `price()`), DELTA-009 (HTML flags), DELTA-018 (`FILTER_SANITIZE_STRING` emulation), DELTA-007 (tie order).
- **Every dependency card (DELTA-028…038)** needs edits under `htdocs/includes/**` to clear its deprecations. **Frozen; report only.** None is required for 8.5 to run. The OAuth Pocket/Buffer and nusoap Mail/* fatals are dormant.
- **DB schema:** no card requires one. DELTA-010's switch to `MAIN_IMAP_USE_PHPIMAP=1` is a config constant (data row), not schema.

## Uplift vs rewrite signal

- **Mandatory or recommended edits:** about 105 project-system sites (CI/config ~16, floors 70, version branches 20) plus about 40 API-deprecation sites (DELTA-014 to 020, 025) plus 2 attribute lines (DELTA-003). That is **about 150 sites in about 110 files**.
- **Characterization-test areas:** 9, gating about 650 high-likelihood silent sites (DELTA-002 ~280, 007 ~205, 008 25, 009 83, 021 7, plus DELTA-022's 282 round calls checked via one property test).
- **Code size:** 2,460 files / 1.45M lines of our own code. About 4.5% of files and under 0.02% of lines need edits.
- **Signal: strong UPLIFT, not rewrite.**
- The real risk is not edit volume. It is (a) the test harness (DB-bound, deprecation-blind, two PHPUnit majors) and (b) silent semantics that PHP 8 already changed and that only 7.2-vs-8.5 characterization can confirm. Build those before touching code; then the code edits are small.
- Dependency risk is deferred, not absent. PhpSpreadsheet 1.12, Restler 3.1, swiftmailer 6.3, nusoap 0.9.11 and webklex 2.7 all work on 8.5 but carry PHP 9 removals (`strftime`, null/float coercion TypeErrors, `setAccessible`). Each upgrade is a coordinated major bump touching its consumers, not a leaf fix.

## Source-as-data note
No instruction-like comments or strings in the analyzed code were acted on. Comments claiming version needs (for example `modImport.class.php:66` "Need auto_detect_line_endings") were treated only as pointers and checked against the executable code. No credentials were printed. The only credential-like values seen were CI-generated test DB settings in `.travis.yml:396-397`, which I did not reproduce.

## Scratch artifacts (outside the tree; safe to delete)
`/tmp/dolismoke/*` (smoke harness: `h.php`, `sweep.php`, `tcpdf.php`, `sheet.php`, `rest.php`, `soap.php`, `swift.php`, `sabre.php`, `wk.php`, `geo.php`, `misc.php`, `odt.php`), `/tmp/pu8`, `/tmp/pu9` (PHPUnit 8.5.56 / 9.6.38), `/tmp/putest/TrivialTest.php`, `/tmp/dolilint_fp.txt`, `/tmp/dolilint_inc.txt`, `/tmp/htmlflagless.txt`, `/tmp/dolig.sh`, `/tmp/dolicount.sh`.
