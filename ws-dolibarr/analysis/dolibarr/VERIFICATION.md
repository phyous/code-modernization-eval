# Verification: dolibarr

Written by `scripts/proof_pack.py` on 2026-10-15 06:01 UTC. Each module's verdict is computed from the evidence files by the fixed rules at the end of this page. No model's opinion is part of it.

**Overall: NOT PROVEN** (1 not proven)


Legacy source: `legacy/dolibarr` (a link to `~/workspace/modernization-eval/src-dolibarr`). Could it run here: yes. The source was checked by modification time, and no version-control tool was run.

| Module | Track | Verdict | Tests executed | Failed | P0 rules tested | Same behavior | Fresh inputs |
|---|---|---|---|---|---|---|---|
| dolibarr-uplifted | uplift | **NOT PROVEN** | 869 | 1 | not applicable | pass | FAIL |

## dolibarr-uplifted: NOT PROVEN

Track: uplift. Folder: `modernized/dolibarr-uplifted`. Checked 2026-10-15 06:01 UTC.

**What is missing or wrong**

- Fresh inputs: 4 fresh comparison(s) differ and 0 are missing (of 28): F10-out: The outputs first differ at line 2, byte 21.; F11-out: The outputs first differ at line 2, byte 21.; F22-out: The outputs first differ at line 3, byte 34.; F23-out: The outputs first differ at line 2, byte 62.
- Deltas covered: 9 of 9 Behavioral-silent delta(s) have no test that names their site: DELTA-002 (no site is named in the catalog); DELTA-007 (no site is named in the catalog); DELTA-008 (no site is named in the catalog); DELTA-009 (no site is named in the catalog).

**What passed**

- Tests ran: 869 test(s) executed, 1 failed (failures are judged against the baseline below), 3 skipped. Note: Environmental: GetUrlLibTest#testResolveDNS needs live IPv6 DNS, unreachable from containers; it fails identically in the baseline. 3 skips are the test's own. Goldens are legacy@8.5 output (brief Q1 oracle), so this suite does not show 7.2-vs-8.5 differences; those are the 334 cases liste…
- Same behavior: No regression: 869 test(s) executed against 869 in the baseline (measured results).
- Canary: 1 canary run(s) shown by a result file or log; the first (price2num() rounding in htdocs/core/lib/functions.lib.php:4817 changed to PHP_ROUND_HALF_DOWN (scratch/canary-uplifted)) made 7 more test(s) fail than the clean run (analysis/dolibarr/equivalence/canary/dolibarr-uplifted).
- Source untouched: legacy/dolibarr is untouched: no file changed after the analysis started (15668 files compared). Checked by modification time, and no version-control tool was run.
- Baseline measured: The baseline is measured: 872 test(s) (869 executed, 1 failed) from result files, and BASELINE.md agrees with it.
- Tests kept: No legacy test file was removed and 0 of 288 (0%) changed; 77 test file(s) were added. The list is for a person to review.

| Check | Result | Detail |
|---|---|---|
| Tests ran | pass | 869 test(s) executed, 1 failed (failures are judged against the baseline below), 3 skipped. Note: Environmental: GetUrlLibTest#testResolveDNS needs live IPv6 DNS, unreachable from containers; it fails identically in the baseline. 3 skips are the test's own. Goldens are legacy@8.5 output (brief Q1 oracle), so this suite does not show 7.2-vs-8.5 differences; those are the 334 cases listed for sign-… |
| Rules traced | not applicable | An uplift keeps the code, so no business rule is traced. The baseline comparison stands in. |
| Same behavior | pass | No regression: 869 test(s) executed against 869 in the baseline (measured results). |
| Fresh inputs | FAIL | 4 fresh comparison(s) differ and 0 are missing (of 28): F10-out: The outputs first differ at line 2, byte 21.; F11-out: The outputs first differ at line 2, byte 21.; F22-out: The outputs first differ at line 3, byte 34.; F23-out: The outputs first differ at line 2, byte 62. |
| Canary | pass | 1 canary run(s) shown by a result file or log; the first (price2num() rounding in htdocs/core/lib/functions.lib.php:4817 changed to PHP_ROUND_HALF_DOWN (scratch/canary-uplifted)) made 7 more test(s) fail than the clean run (analysis/dolibarr/equivalence/canary/dolibarr-uplifted). |
| Source untouched | pass | legacy/dolibarr is untouched: no file changed after the analysis started (15668 files compared). Checked by modification time, and no version-control tool was run. |
| Baseline measured | pass | The baseline is measured: 872 test(s) (869 executed, 1 failed) from result files, and BASELINE.md agrees with it. |
| Tests kept | pass | No legacy test file was removed and 0 of 288 (0%) changed; 77 test file(s) were added. The list is for a person to review. |
| Deltas covered | not proven | 9 of 9 Behavioral-silent delta(s) have no test that names their site: DELTA-002 (no site is named in the catalog); DELTA-007 (no site is named in the catalog); DELTA-008 (no site is named in the catalog); DELTA-009 (no site is named in the catalog). |

tests executed: 869, failed 1, skipped 3

- AllTests (PHPUnit 8.5.56, PHP 8.5.11): `OUT_DIR=analysis/dolibarr/equivalence/uplifted-php85 analysis/dolibarr/harness/run_suite.sh 85 scratch/verify-uplifted-php85 uplifted-php85` (from result files): 828 executed, 1 failed, 3 skipped, 1 result files written 2026-10-15 05:56 UTC. Note: Environmental: GetUrlLibTest#testResolveDNS needs live IPv6 DNS, unreachable from containers; it fails identically in the baseline. 3 skips are the test's own.
- characterization suite (104,204 cases vs golden/php8.5): `analysis/dolibarr/harness/run.sh 85 scratch/verify-uplifted-php85 php -d memory_limit=-1 scratch/phpunit-8.5.phar -c test/phpunit/phpunit-harness.xml --log-junit analysis/dolibarr/equivalence/uplifted-php85/char-uplifted-php85.junit.xml test/phpunit/characterization/CharacterizationSuite.php` (from result files): 30 executed, 0 failed, 0 skipped, 1 result files written 2026-10-15 05:56 UTC. Note: Goldens are legacy@8.5 output (brief Q1 oracle), so this suite does not show 7.2-vs-8.5 differences; those are the 334 cases listed for sign-off in BASELINE.md.
- source scan (LangTest, CodingSqlTest, CodingPhpTest): `analysis/dolibarr/harness/run.sh 85 scratch/verify-uplifted-php85 php -d memory_limit=-1 scratch/phpunit-8.5.phar -c test/phpunit/phpunit-harness.xml --log-junit analysis/dolibarr/equivalence/uplifted-php85/scan-uplifted-php85.<T>.junit.xml test/phpunit/<T>.php` (from result files): 11 executed, 0 failed, 0 skipped, 3 result files written 2026-10-15 05:56 UTC

### Baseline comparison

0 regression(s), 0 new failure(s), 0 fixed, 0 missing, 0 renamed.

### Baseline evidence

Measured: result files.
- Looked at: char-legacy-php72.junit.xml, char-legacy-php85.junit.xml, legacy-php72-rerun.junit.xml, legacy-php72.junit.xml, legacy-php85-rerun.junit.xml, legacy-php85.junit.xml, scan-legacy-php72.CodingPhpTest.junit.xml, scan-legacy-php72.CodingSqlTest.junit.xml

### Test files changed during the uplift

288 test file(s) in the legacy tree, 365 in the working copy: 0 removed, 77 added, 0 changed (0% of the legacy test files). Weakened assertions cannot be detected, only that files changed.
- Added: `test/phpunit/characterization/CharCsvLineEndingsTest.php` (191 lines)
- Added: `test/phpunit/characterization/CharGolden.php` (444 lines)
- Added: `test/phpunit/characterization/CharHtmlFlagsJournalTest.php` (314 lines)
- Added: `test/phpunit/characterization/CharLocalizedInputTest.php` (122 lines)
- Added: `test/phpunit/characterization/CharLooseCompareTest.php` (402 lines)
- Added: `test/phpunit/characterization/CharNegativeZeroTest.php` (193 lines)
- Added: `test/phpunit/characterization/CharPrice2numPropertyTest.php` (180 lines)
- Added: `test/phpunit/characterization/CharPriceLibRulesTest.php` (228 lines)
- Added: `test/phpunit/characterization/CharPriceRoundingTest.php` (211 lines)
- Added: `test/phpunit/characterization/CharSanAlphaTest.php` (106 lines)
- Added: `test/phpunit/characterization/CharSortTiesTest.php` (201 lines)
- Added: `test/phpunit/characterization/CharStrContainsTest.php` (186 lines)
- Added: `test/phpunit/characterization/CharTestCase.php` (67 lines)
- Added: `test/phpunit/characterization/CharacterizationSuite.php` (87 lines)
- Added: `test/phpunit/characterization/diff_golden.py` (140 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharCsvLineEndingsTest.testDelta019ImportCsvLineEndings.json` (216 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharCsvLineEndingsTest.testDelta019XinputfileReadLoopReplay.json` (167 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharHtmlFlagsJournalTest.testDelta009DefaultFlagSiteInventory.json` (90 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharHtmlFlagsJournalTest.testDelta009NativeDefaultFlagsOnFixtures.json` (291 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharHtmlFlagsJournalTest.testDelta009SalesJournalCsvLinesReplay.json` (18 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLocalizedInputTest.testRule009LocalizedAmountInput.json` (2043 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLooseCompareTest.testDelta002ComparisonPrimitives.json` (277 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLooseCompareTest.testDelta002DolibarrModulesInsertConstValues.json` (61 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLooseCompareTest.testDelta002GetDolGlobalStringSiteInventory.json` (304 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLooseCompareTest.testDelta002GetpostSiteInventory.json` (484 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharLooseCompareTest.testDelta002MailingThirdpartiesRealPath.json` (187 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharNegativeZeroTest.testDelta008AccountancyExportWinficLine.json` (43 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharNegativeZeroTest.testDelta008NumberFormatSiblings.json` (243 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharNegativeZeroTest.testDelta008PriceAndPrice2num.json` (256 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPrice2numPropertyTest.testDelta022HardListReadable.json` (673 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPrice2numPropertyTest.testDelta022Price2numProperty100k.data.json.gz` (0 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPrice2numPropertyTest.testDelta022Price2numProperty100k.json` (14 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceLibRulesTest.testRule002Rule003LineTotalsHtTtc.json` (719 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceLibRulesTest.testRule005Rule008Rule010Rule013Options.json` (417 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceLibRulesTest.testRule007NprVat.json` (127 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceLibRulesTest.testRule012LocalTaxSourceAndRule006Types.json` (1026 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceRoundingTest.testRule001Price2numRoundingModesEnUS.json` (4035 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceRoundingTest.testRule001Price2numSpecExamplesAndCurrencyModes.json` (21 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharPriceRoundingTest.testRule004Rule011Rule014PriceDisplay.json` (1863 lines)
- Added: `test/phpunit/characterization/golden/php7.2/CharSanAlphaTest.testDelta018GetpostSanAlpha.json` (276 lines)
- ... and 37 more (see VERIFICATION.json).

### Version changes (deltas) and the tests that name them

34 delta(s) in DELTA_CATALOG.md; 9 are Behavioral-silent: 0 have a test naming their site, 9 do not; 0 more at a build or configuration file.
- Not named by any test: DELTA-002 Loose string↔number comparison (8.0) (no site is named in the catalog)
- Not named by any test: DELTA-007 Sort stability (8.0) and ksort numeric strings (8.2) (no site is named in the catalog)
- Not named by any test: DELTA-008 `number_format()` negative zero (8.0), hits `price()`. **Phase 1: premise refuted on 7.2.34; only `round(-0.0)` differs** (no site is named in the catalog)
- Not named by any test: DELTA-009 htmlspecialchars/htmlentities/html_entity_decode default flags (8.1) (no site is named in the catalog)
- Not named by any test: DELTA-021 Polyfill vs native semantics, strpos/substr edge cases (8.0) (no site is named in the catalog)
- Not named by any test: DELTA-022 `round()` rewrite (8.4), float edge cases (no site is named in the catalog)
- Not named by any test: DELTA-023 Locale: float→string, LC_CTYPE, strtolower (8.0/8.2) (no site is named in the catalog)
- Not named by any test: DELTA-039 Module consts declared int/float 0 stored as `''` (7.x) vs `'0'` (8.x) in `DolibarrModules::insert_const` (no site is named in the catalog)
- Not named by any test: DELTA-040 is_numeric()` trailing whitespace (8.0): `GETPOST(x,'int')` / `GETPOSTINT()` of `'1 ' (no site is named in the catalog)

Inputs left out of the fresh check: No input was refused by the legacy: all 28 ran on both sides.; PHP warnings/notices raised during a call were not compared (the driver swallows them as runtime text); only return values, exception classes and HTTP headers were.; F23 masks the cookie expiry clock time and the built-in dev server's HTTP/1.0 vs 1.1 status line; the expiry date format and every cookie attribute are still compared.; The uplifted code on PHP 7.2 (where the pilot's dolSetCookie edit sets no cookie, per UPLIFT_NOTES) was not run: the check compares old code on the old runtime with new code on the new one.; Supporting run, not in fresh-cases.json: the same 28 inputs on unmodified legacy on PHP 8.5 (fresh/legacy85-oracle) equal the uplifted outputs except the F23 expiry clock time.

### Fresh inputs

28 new input(s) counted from 28 comparison(s) executed: 24 same, 4 differ, 0 missing.

### Waiting for a person

Claude never ticks these. A person decides them.

- [ ] `#[\AllowDynamicProperties]` is on `CommonObject` and `DolibarrApi`. The strict-mode lane shows 0 "Creation of dynamic property" deprecations for one API GET and one invoice create [Phase 2 exit criterion]
- [ ] DELTA-006 (`< 8.4` branch), 013 (core branches), 014 (no-op close calls in core), 015 (`get_class()`), 016 (`rssparser` handlers), 017 (session handler adapter), 024 (residual mysqli calls) and 025 (`HTML-ENTITIES`) are applied in the working copy, each with a delta ID in its commit message [Phase 2 exit criterion]
- [ ] A diff of public function and method signatures (name, parameters, defaults, visibility, types) between `legacy/dolibarr/htdocs` and the working copy, excluding `htdocs/includes`, is empty [Phase 2 exit criterion]
- [ ] `git diff --stat` shows no change under `htdocs/includes/` or `htdocs/install/*/tables` or migrations [Phase 2 exit criterion]
- [ ] The full suite on uplifted@8.5 reproduces the legacy@8.5 leg of `BASELINE.md` test for test, and every difference from the legacy@7.2 leg matches a decision recorded in §7 [Phase 2 exit criterion]
- [ ] The Phase 1 characterization tests for RULE-001, 002, 003, 009 and DELTA-008, 018, 021, 022 pass on uplifted@8.5 with the outputs §7 decided [Phase 2 exit criterion]
- [ ] The `architecture-critic` review of the phase diff reports no gratuitous divergence (no change beyond a catalogued delta) [Phase 2 exit criterion]
- [ ] The DELTA-009 sites in these domains carry the flags Q3 decided. The sales, purchases, cash-sales, expense-report and bank journal CSV exports are byte-identical to the oracle leg for the Phase 1 fixtures [Phase 3 exit criterion]
- [ ] The DELTA-007 tie-break and DELTA-002 per-site decisions in these domains are applied exactly as §7 records, with no others [Phase 3 exit criterion]
- [ ] SEPA files from `compta/prelevement` (`bonprelevement.class.php` generation) for a fixture batch with a zero-rounding line are byte-identical to the oracle leg [Phase 3 exit criterion]
- [ ] The strict-mode crawl log of every menu-reachable list and card page in these domains, on uplifted@8.5, contains 0 `TypeError`, `ValueError` or `DivisionByZeroError`, and is stored under `analysis/dolibarr/baseline/` [Phase 3 exit criterion]
- [ ] The full suite on uplifted@8.5 reproduces `BASELINE.md` as defined in Phase 2's exit criteria [Phase 3 exit criterion]
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty [Phase 3 exit criterion]
- [ ] The corpus replay through the chosen 8.5 IMAP path matches the legacy@7.2 native path on every compared field, or each difference is listed in `UPLIFT_NOTES.md` with a person's sign-off [Phase 4 exit criterion]
- [ ] DELTA-014 in `paypal` and DELTA-021 at `emailcollector.class.php:2576` are applied as decided [Phase 4 exit criterion]
- [ ] One REST GET and one POST per API family exercised by the suite, one SOAP call, and one DAV PROPFIND return the same payloads on uplifted@8.5 as on the oracle leg [Phase 4 exit criterion]
- [ ] The full suite on uplifted@8.5 reproduces `BASELINE.md` as defined in Phase 2's exit criteria [Phase 4 exit criterion]
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty [Phase 4 exit criterion]
- [ ] `htdocs/install/check.php` errors below 8.5.0 and keeps its warning above 8.5.0. `composer.json.disabled` declares `"php": ">=8.5"`. All 67 `phpmin` values, including the ModuleBuilder template `modMyModule.class.php:173`, read `array(8, 5)` [Phase 5 exit criterion]
- [ ] The remaining DELTA-013 branches (7 mailing pages, `modBlockedLog`, `interface_99_modBlockedlog`, `install/inc.php`, `ldap.class.php`, `DolPhpCollector.php`) take only the 8.x path [Phase 5 exit criterion]
- [ ] `.travis.yml`, `travis-emulated.yml` and `ci-on-cron-windows.yml` have no PHP 7 job and install one PHPUnit line. `phpstan.neon.dist` reads `phpVersion: 80500`. `phan.yml` `PHAN_MIN_PHP` and `dev/tools/phan/config.php` target 8.5 [Phase 5 exit criterion]
- [ ] The full suite on uplifted@8.5 (MariaDB, plus PostgreSQL if Q10 says so) reproduces `BASELINE.md` as defined in Phase 2's exit criteria. `/code-modernization:modernize-verify dolibarr` gives a PROVEN verdict [Phase 5 exit criterion]
- [ ] `modernized/dolibarr-uplifted/UPLIFT_NOTES.md` lists every delta-to-fix mapping, every accepted behavior difference with its approver, and the deferred items (DELTA-005 null-to-internal casts, the vendored PHP 9 risks) [Phase 5 exit criterion]
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty [Phase 5 exit criterion]
- [ ] Review the test files that changed during the uplift (0 changed, 77 added, 0 removed; the list is in VERIFICATION.md). Weakened assertions cannot be detected, only that files changed.

### What this does not prove

- It does not prove behavior on inputs nobody tried: the equivalence cases and the fresh inputs are samples, not the whole input space.
- It does not cover speed, capacity, security, concurrency, or anything the tests and cases do not exercise.
- Weakened assertions cannot be detected: only that test files changed. A test file that was edited may check less than it did.
- A silent version change counts as covered when some test names its site's file, not when a test exercises the changed behavior.
- A test that names a rule shows the rule is mentioned, not that the test is a good one. The canary shows only that some test can fail.
- It does not replace the review and sign-off of the people who own the system.

## Sign-off

A person fills this in. Claude leaves it blank.

| | |
|---|---|
| Name | ________________ |
| Role | ________________ |
| Date | __________ |
| Decision | accept / accept with conditions / reject |

## How each verdict is computed

PROVEN needs every check to pass: the six below, and for an uplift three more (7 to 9). NOT PROVEN when any check fails. PARTLY PROVEN when nothing failed but a check could not pass.

1. Tests ran: at least one test executed in a fresh run, none failed, none was skipped without a reason, and every result file is newer than the code. The counts must be read by this script from result files or a saved raw runner log; counts only typed in cannot reach PROVEN.
2. Rules traced (rewrite and reimagine): every P0 rule the module answers for is backed by a test that ran and passed: its id is in the test or class name of a result this script parsed, or a test file names it on a line not marked skipped or pending and that file's class ran and passed. A rule named only by skipped, pending or failing tests is named, not run; one only the notes name is claimed. Neither is tested.
3. Same behavior: the development cases, judged again by compare.py, executed at least one case and none differs or is missing (a difference a person approved is allowed and listed); for an uplift, no regression, no new failure, no missing test and no drop in executed tests against BASELINE.md.
4. Fresh inputs: at least 10 new inputs, none with the same output as a development case, ran on the legacy and the new code with no difference. Needed whenever the legacy could run here; when it could not, the proof is trace-based and the best verdict is PARTLY PROVEN.
5. Canary: a deliberate one-line break whose own result file or saved runner log shows failing tests. A line in the notes is a claim.
6. Source untouched: no file under legacy/<system> is newer than the analysis (PREFLIGHT.md), by a plain file walk; no version-control tool is run.
7. Baseline measured (uplift): the old version's numbers in BASELINE.md come from per-test result files, a per-test results file or a raw runner log that this script parsed (in analysis/<system>/baseline/, or on a Recorded: or Machine-readable: line of BASELINE.md), and the typed table agrees with them. A table typed by hand, or sources that disagree, cannot reach PROVEN.
8. Tests kept (uplift): no test file of the untouched legacy tree is missing from the working copy, no more than 25% of them changed, and the legacy tree has test files to compare against (walked by file, no process is run). The list is for a person to review; weakened assertions cannot be detected, only that files changed.
9. Deltas covered (uplift): every Behavioral-silent delta in DELTA_CATALOG.md has its site's file named, as a whole word, by some test file of the working copy. A name is not proof that the test exercises the change.
Open questions, unticked criteria and the sign-off are for a person. They never change the verdict.
A folder that holds only test code and the files that build it is test tooling: it is listed, not judged, and not counted.
