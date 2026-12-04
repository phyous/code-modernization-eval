# PLAYBOOK: dolibarr PHP 7.2 → 8.5 uplift

Written 2026-10-14 at the end of Phase 1 (test harness and dual-run baseline); §5 added after the Phase 2 pilot slice. It is written for an engineer who has not
read the session that produced it. It records what was **proven by running**, not what was expected. Phase 2 (core spine) adds its
per-unit migration recipe below the harness section once its pilot slice (`core/lib/functions.lib.php`) has been migrated and approved.

## 0. Where things are

| What | Path |
|---|---|
| Legacy source (never modified, never built in) | `legacy/dolibarr` → `~/workspace/modernization-eval/src-dolibarr` |
| Uplift working copy (own git history; first commit = unmodified copy) | `modernized/dolibarr-uplifted/` |
| **Scratch copies for test runs** (hold `conf.php`, `documents/`, test config; disposable) | `~/workspace/modernization-eval/ws-dolibarr/scratch/legacy-php72`, `.../scratch/legacy-php85`, `.../scratch/legacy-php85-strict` |
| Seed DB dumps (throwaway demo data; contain generated keys, so they stay in scratch) | `~/workspace/modernization-eval/ws-dolibarr/scratch/db/seed-built-on-php{72,85}.sql` |
| PHPUnit used on every leg | `~/workspace/modernization-eval/ws-dolibarr/scratch/phpunit-8.5.phar` (PHPUnit 8.5.56, from `https://phar.phpunit.de/phpunit-8.5.phar`) |
| Harness scripts and Dockerfiles | `analysis/dolibarr/harness/` |
| Characterization tests and goldens | `modernized/dolibarr-uplifted/test/phpunit/characterization/` (README inside) |
| Baseline evidence | `analysis/dolibarr/BASELINE.md`, `analysis/dolibarr/baseline/` |
| Strict-lane report | `analysis/dolibarr/strict-lane/` |

All paths in scratch are mounted into containers **at the same absolute path**, so one generated `conf.php` works inside the container.

## 1. Environment facts discovered (not in any manifest)

1. **The two runtimes:** `php:7.2-cli` is PHP 7.2.34 on Debian 10 (buster). Its apt sources are dead: rewrite `deb.debian.org` and
   `security.debian.org` to `archive.debian.org` and drop `buster-updates`, or `apt-get` fails. `php:8.5-cli` is PHP 8.5.11 on Debian 13 (trixie).
2. **Neither base image has the extensions Dolibarr needs.** CI installs `curl mysql pgsql gd imap intl ldap xml mbstring zip tidy`
   (`.travis.yml:147`). The images add `mysqli pgsql gd intl ldap zip tidy bcmath calendar soap` (and `ftp` on 8.5; it is built in on 7.2).
   The resulting module lists are identical except `imap` (7.2 only) and the 8.x-only `random`, `lexbor`, `uri` and `Zend OPcache`.
3. **PECL imap cannot be built on Debian 13:** UW c-client (`libc-client2007e-dev`) is no longer packaged. So **the 8.5 leg has no ext/imap**
   (DELTA-042). The suite does not exercise the native IMAP path, so this did not change any result.
4. **PHPUnit 8.5.56 runs the suite unchanged on both 7.2 and 8.5** (Q7). The only harness change is `stopOnFailure="false"` in a copy
   of `test/phpunit/phpunittest.xml` (`harness/phpunit-harness.xml`). The original stops at the first failure, so it cannot produce a per-test table.
5. **The suite needs a web server at `http://127.0.0.1`.** 15 tests (REST API, SOAP webservices, PayPal and Stripe public pages)
   call it, and CI provides it with Apache. Without one, they fail with curl error 7 on both legs. The harness starts
   `php -S 127.0.0.1:80 -t htdocs` **with the leg's own PHP, inside the same container**. That way the server side of those tests also runs on the
   runtime under test. The built-in server is single-worker on 7.2 (`PHP_CLI_SERVER_WORKERS` is 7.4+), and that was enough.
6. **The test DB is built exactly like CI:** load `dev/initdemo/mysqldump_dolibarr_4.0.0.sql`, then run `upgrade.php`, `upgrade2.php` and `step5.php` for
   every hop from 4.0.0 to 25.0.0, then `upgrade2.php 0.0.0 0.0.0 MAIN_MODULE_…` to enable the extra modules (`.travis.yml:509-603`).
   This takes about 20 s, and the dump is about 1.6 MB.
7. **The DB upgrade itself differs between runtimes:** a DB built on 7.2 stores `''` where one built on 8.5 stores `'0'` for module
   constants declared as int 0 (DELTA-039). To isolate runtime from data, **both legs restore the same seed** (`seed-built-on-php85.sql`), each into its own
   database (`t_<leg>`) on one MariaDB container, so the legs can run in parallel.
8. **`AllTests.php` aborts** unless the default language is en_US, module `member` is enabled and `debugbar`/`ldap` are disabled. The seed satisfies this.
9. **`PHPUNIT_DISABLE_SOURCE_SCAN=1` (the CI default)** drops `LangTest`, `CodingSqlTest` and `CodingPhpTest`. Run them separately (11 tests, about 2 min).
10. **The default error mask** (`htdocs/filefunc.inc.php:236-249`) hides `E_NOTICE` and `E_DEPRECATED` unless `$dolibarr_strict_mode` is set. The
    `fail_on_*` ini lines in `phpunittest.xml` are not real directives. The strict lane sets `$dolibarr_strict_mode=1` in the generated `conf.php` only.
11. **Strict lane:** the web server must **log** errors, not display them. Vendored nusoap prints compile-time deprecations
    (`nusoap.php:7294,7300`) into every SOAP response otherwise, and 5 SOAP tests error (DELTA-041).
12. **The test output contains live API tokens** generated for the throwaway DB (REST tests print `api_key`/`DOLAPIKEY`). Mask before
    storing any log as an artifact (done in `baseline/` and `strict-lane/`: `****MASKED****`).
13. Runtimes: the full AllTests run takes about 70 s on 7.2 and about 35 s on 8.5 here. The characterization suite (104k cases) takes about 1–2 min per leg.
14. The repository's `.travis.yml` DB root password literal is reused for the throwaway container. It is a public CI literal, not a secret, and the
    container is reachable only on the private docker network `doli-net` (no published port).

## 2. The harness recipe (exact commands)

```bash
WS=~/workspace/modernization-eval/ws-dolibarr
H=$WS/analysis/dolibarr/harness

# 2.1 Images (once)
docker build -t doli-test:php72 -f $H/Dockerfile.php72 $H
docker build -t doli-test:php85 -f $H/Dockerfile.php85 $H

# 2.2 Scratch copies (never build inside legacy/), PHPUnit
rsync -a --exclude .git $WS/legacy/dolibarr/ $WS/scratch/legacy-php72/
rsync -a --exclude .git $WS/legacy/dolibarr/ $WS/scratch/legacy-php85/
curl -sSL -o $WS/scratch/phpunit-8.5.phar https://phar.phpunit.de/phpunit-8.5.phar

# 2.3 Throwaway DB (private network only)
docker network create doli-net
docker run -d --name doli-mariadb --network doli-net -e MARIADB_ROOT_PASSWORD=password -e MARIADB_DATABASE=travis \
  mariadb:11 --character-set-server=utf8mb4

# 2.4 Seed DB, built the CI way on PHP 8.5 (writes conf.php for DB "travis" first)
$H/setup_leg.sh $WS/scratch/legacy-php85 nostrict travis
mkdir -p $WS/scratch/db
$H/build_db.sh 85 $WS/scratch/legacy-php85 $WS/scratch/db/seed-built-on-php85.sql

# 2.5 One leg = restore seed into t_<leg>, write conf.php, start php -S, run AllTests, keep JUnit + log
$H/run_suite.sh 72 $WS/scratch/legacy-php72 legacy-php72            # legacy@7.2
$H/run_suite.sh 85 $WS/scratch/legacy-php85 legacy-php85            # legacy@8.5 (oracle)
$H/run_suite.sh 85 $WS/scratch/legacy-php85-strict legacy-php85-strict strict   # strict lane (CI-only)
python3 $H/strict_lane_gate.py $WS/scratch/legacy-php85-strict \
   $WS/analysis/dolibarr/baseline/legacy-php85-strict.log $WS/scratch/legacy-php85-strict/webserver-errors.log \
   $WS/analysis/dolibarr/strict-lane/STRICT_LANE_REPORT.md $H/strict_allowlist_phase1.txt   # exit 1 = NEW first-party deprecation (Q8)

# 2.6 Characterization suite on a leg (copy tests into the scratch copy first)
rsync -a --delete $WS/modernized/dolibarr-uplifted/test/phpunit/characterization/ $WS/scratch/legacy-php85/test/phpunit/characterization/
$H/restore_db.sh t_legacy_php85
$H/run.sh 85 $WS/scratch/legacy-php85 php $WS/scratch/phpunit-8.5.phar -c test/phpunit/phpunit-harness.xml \
   --log-junit $WS/analysis/dolibarr/baseline/char-legacy-php85.junit.xml test/phpunit/characterization/CharacterizationSuite.php
#   record goldens instead: prefix the php command with  bash -c "CHAR_RECORD=1 php ..."
python3 $WS/modernized/dolibarr-uplifted/test/phpunit/characterization/diff_golden.py   # lists every 7.2-vs-8.5 difference

# 2.7 Per-test table of a run, and the comparison against BASELINE.md
python3 $H/junit_table.py <file.junit.xml>
python3 ~/workspace/modernization-eval/claude-plugins-official/plugins/code-modernization/scripts/baseline_diff.py \
   $WS/analysis/dolibarr/BASELINE.md --junit <fresh AllTests junit> --junit <fresh char junit> --junit <fresh scan junits...>

# 2.8 Teardown
docker rm -f doli-mariadb && docker network rm doli-net
```

**Done criterion for a leg:** `tests executed: 831` for AllTests (see the reconciliation in `BASELINE.md`), the per-test outcomes equal
the `Result` column of `BASELINE.md` (`baseline_diff.py` exits 0), and the characterization suite has 30/30 green against the leg's own goldens.

**For the uplifted code (Phase 2 onward):** make a scratch copy of `modernized/dolibarr-uplifted` (for example `scratch/uplifted-php85`), run 2.5 and 2.6 on
it with PHP 8.5 **with `OUT_DIR` set outside `analysis/dolibarr/baseline/`** (for example `OUT_DIR=$WS/analysis/dolibarr/runs/uplifted-php85`;
`baseline_diff.py` reads every result file under `baseline/` as legacy evidence, so a fresh run must never land there), and compare with `baseline_diff.py`. The characterization goldens it must match are `golden/php8.5` (the oracle). A
deliberate 7.2-parity restoration at a site makes that site match `golden/php7.2` instead, and it must be recorded in `BASELINE.md`
under a heading containing "Approved", with the approver.

## 3. Errors hit and their fixes

| Symptom | Cause | Fix |
|---|---|---|
| `apt-get update` fails in `php:7.2-cli` | Debian buster moved to archive | Rewrite sources to `archive.debian.org` (Dockerfile.php72) |
| `apt-get install` exit 100 in `php:8.5-cli` | `libc-client2007e-dev` is not in Debian 13 | Drop imap from the 8.5 image (DELTA-042) |
| 15 REST/SOAP/payment tests fail, curl error 7 (both legs) | No web server at `127.0.0.1` | Run `php -S 127.0.0.1:80 -t htdocs` in the leg container (run_suite.sh) |
| 5 SOAP tests error in the strict lane only | nusoap deprecations displayed into the SOAP body | Strict-lane server: `display_errors=Off`, `log_errors=On` (DELTA-041) |
| Suite stops at the first failure | `stopOnFailure="true"` in `phpunittest.xml` | Harness copy with `false` |
| Characterization tests order-dependent (fixed by the test author) | global `$langs` leaking between classes; missing `files.lib.php` include | `CharTestCase` resets `$langs` per test |
| `baseline_diff.py` would sum log counts across files | several raw logs in `baseline/` | Raw logs gzip'd (`*.log.gz`); JUnit XML is the evidence |
| `GetUrlLibTest::testResolveDNS` fails on every leg | live public DNS (IPv6 AAAA) not reachable from containers | Environmental; recorded as FAIL in the baseline on both legs |

## 4. Known gaps (playbook gap list)

- **DELTA-009 not end to end:** the sales-journal CSV is a statement-by-statement replay, not an HTTP export of `sellsjournal.php?action=exportcsv`.
  The Phase 3 pilot slice (`accountancy/journal`) must add the real export (logged-in session, bound invoices) and byte-compare it.
- **PostgreSQL leg not built** (Q10: Phase 5). The `.travis.yml` recipe needs `pgloader` from the MariaDB seed.
- **No native-IMAP test** exists, and the 8.5 leg has no ext/imap. Phase 4 needs the `.eml` corpus and a c-client host decision (DELTA-042).
- **The strict lane is defined in this harness, not yet in the repository's CI YAML.** Wiring it into `.github/workflows/travis-emulated.yml`
  (an `$dolibarr_strict_mode=1` line in the generated `conf.php` plus `strict_lane_gate.py`) belongs with the CI edits of DELTA-001/011.
- **Raw `round()` property test** at `price.lib.php:393-401` (RULE-008) and the other raw `round()` sites: suggested by DELTA-022's result, not yet written.
- The seed DB comes from the CI demo dump: realistic-size data and multi-entity setups are not covered.

---

## 5. Phase 2 per-unit migration recipe (proven on the pilot `core/lib/functions.lib.php`, 2026-10-14)

Written after the pilot was migrated and proven, **before** approval of any fan-out. Every step below was run; every number is measured.
The pilot is the recipe. A fan-out agent should follow it as written and should not add steps from general PHP-8 knowledge.

### 5.1 What the pilot changed (the whole diff: 1 file, +13 −14, 2 commits)

| Commit | Delta | Edit | Behavior on 8.5 | Behavior on 7.2 |
|---|---|---|---|---|
| `4410ab4` | DELTA-013 | `dolSetCookie()`: dropped the `PHP_VERSION_ID < 70300` branch and kept the options-array `setcookie()` call verbatim (re-indented) | identical (8.5 already took that branch) | **changed**: the options-array form is not accepted on 7.2 (measured: `setcookie(...)` returns `NULL`, no cookie set). This is the scheduled floor break (Q9); see 5.5 |
| `306bd1f` | DELTA-026 | `isModEnabled()`: `if ($module === null) { $module = ''; }` before the array lookups | identical (a null offset reads the `''` key; measured on both runtimes). Removes the 8.5 "null as array offset" deprecation at the three old sites `:532,551,554` | identical |

**Deliberately not changed in this unit.** Each item below was reviewed by `architecture-critic`, which agreed with leaving it alone:

- **DELTA-008** (`price()` / `price2num()` `number_format`): the Phase 1 premise was refuted, so Q2 needs no action.
- **DELTA-022** (`round()` in `price2num`): 0 of 100,088 inputs differ.
- **DELTA-018** (`FILTER_SANITIZE_STRING`, `'san_alpha'` at `:1444`): output is identical on both legs. Only an `E_DEPRECATED` is raised, and the suite never reaches it. An exact emulation would not be byte-identical.
- **DELTA-021** (the polyfills at `:56-125`): they are inert on 8.x and must stay under Override 3.
- **DELTA-027** (`libxml_disable_entity_loader`): dormant.
- **DELTA-009** (`html_entity_decode($line)` in `dol_nboflines_bis`): matches the 8.5 oracle and goes on the Q3 sign-off list.
- **DELTA-003** at `:11341` (dynamic property `module` on `ProductCombination2ValuePair`): the fix belongs on that class, not in this file.

### 5.2 The ordered edits for one unit

1. **List the unit's catalogued sites.** Run
   `grep -noE '<unit file>:[0-9,\-]+' analysis/dolibarr/DELTA_CATALOG.md | sort -u`, then add every
   `first-party` row for the unit from the **remapped** strict-lane report (5.4).
   The catalog cites **legacy** line numbers. Shift them by the working copy's diff, or grep for the code.
2. **Decide, for each site, whether to edit.** Edit only these:
   - a dead PHP-version branch (DELTA-013);
   - a deprecation that a no-op-equivalent edit removes (DELTA-014/015/016/025/026);
   - an item the brief's Phase 2 exit criteria name explicitly.

   Everything Judgment-class stays as it is unless §7 of the brief decided to change that site. Those deltas are 002, 005, 007, 008, 009, 018, 019, 021, 022, 039 and 040.
   If you are unsure, do not edit. Record the site in UPLIFT_NOTES "residual" instead.
3. **Make the smallest edit.** Keep the names and the layout. Collapse a version branch by keeping the live branch's statements verbatim.
   Never add a type, a declared property or a parameter. Normalize a value **inside** a function only when PHP already
   gives that value exactly the same meaning (as with null and `''` as an array offset). Prove the equivalence with a 5-line probe on both images (5.3).
4. **Commit one delta per commit.** Start each message with `Phase 2 <unit>: DELTA-NNN …` and end it with the attribution line.
   This lets the approver drop a single delta.
5. **Run the proof (5.3).** The unit is done only when all four gates are green.

### 5.3 The exact commands that prove a unit done

```bash
WS=~/workspace/modernization-eval/ws-dolibarr; H=$WS/analysis/dolibarr/harness; OUT=$WS/analysis/dolibarr/runs/uplifted-php85
# 0. syntax on both runtimes (7.2 is informational only; the target is 8.5)
docker run --rm -v $WS/modernized/dolibarr-uplifted:/w doli-test:php85 php -l /w/htdocs/<unit file>
# 1. fresh scratch copies of the WHOLE working copy (never run inside modernized/)
for d in uplifted-php85 uplifted-php85-strict; do rsync -a --delete --exclude .git $WS/modernized/dolibarr-uplifted/ $WS/scratch/$d/; done
# 2. full suite + strict lane (DB: doli-mariadb on doli-net, see 2.3). About 30 s each
OUT_DIR=$OUT $H/run_suite.sh 85 $WS/scratch/uplifted-php85 uplifted-php85
OUT_DIR=$OUT $H/run_suite.sh 85 $WS/scratch/uplifted-php85-strict uplifted-php85-strict strict
# 3. characterization (verifies against golden/php8.5) + source scan (run per file; AllTests skips them)
$H/restore_db.sh t_uplifted_php85
$H/run.sh 85 $WS/scratch/uplifted-php85 php -d memory_limit=-1 $WS/scratch/phpunit-8.5.phar -c test/phpunit/phpunit-harness.xml \
  --log-junit $OUT/char-uplifted-php85.junit.xml test/phpunit/characterization/CharacterizationSuite.php > $OUT/char-uplifted-php85.log 2>&1
for t in LangTest CodingSqlTest CodingPhpTest; do $H/run.sh 85 $WS/scratch/uplifted-php85 php -d memory_limit=-1 $WS/scratch/phpunit-8.5.phar \
  -c test/phpunit/phpunit-harness.xml --log-junit $OUT/scan-uplifted-php85.$t.junit.xml test/phpunit/$t.php >> $OUT/scan-uplifted-php85.log 2>&1; done
# 4. gate A: baseline diff (must print "OK: nothing regressed and 869 test(s) executed", exit 0)
python3 ~/workspace/modernization-eval/claude-plugins-official/plugins/code-modernization/scripts/baseline_diff.py $WS/analysis/dolibarr/BASELINE.md \
  --junit $OUT/uplifted-php85.junit.xml --junit $OUT/char-uplifted-php85.junit.xml \
  --junit $OUT/scan-uplifted-php85.LangTest.junit.xml --junit $OUT/scan-uplifted-php85.CodingSqlTest.junit.xml --junit $OUT/scan-uplifted-php85.CodingPhpTest.junit.xml
# 5. gate B: strict lane against the REMAPPED allowlist (exit 0 = no new first-party deprecation, Q8)
python3 $H/remap_allowlist.py $WS/modernized/dolibarr-uplifted e1d7e7c $H/strict_allowlist_phase1.txt > $OUT/strict-lane/allowlist-remapped.txt
python3 $H/strict_lane_gate.py $WS/scratch/uplifted-php85-strict $OUT/uplifted-php85-strict.log $WS/scratch/uplifted-php85-strict/webserver-errors.log \
  $OUT/strict-lane/STRICT_LANE_REPORT.md $OUT/strict-lane/allowlist-remapped.txt
# 6. gate C: public signature diff of the unit is empty
diff <(grep -E '^\s*(final\s+|abstract\s+)?(public\s+|protected\s+|private\s+)?(static\s+)?function\s+\w+\s*\(' $WS/legacy/dolibarr/htdocs/<unit file>) \
     <(grep -E '^\s*(final\s+|abstract\s+)?(public\s+|protected\s+|private\s+)?(static\s+)?function\s+\w+\s*\(' $WS/modernized/dolibarr-uplifted/htdocs/<unit file>)
# 7. gate D: frozen paths untouched (prints nothing)
git -C $WS/modernized/dolibarr-uplifted diff --stat e1d7e7c..HEAD -- htdocs/includes htdocs/install/mysql htdocs/install/pgsql
# 8. mask live API tokens before keeping logs (env fact 12), then gzip the logs
for f in $OUT/*.log $OUT/*.junit.xml; do perl -pi -e 's/("token": "|api_key[:=] ?|DOLAPIKEY[:=] ?)([0-9a-f]{4})[0-9a-f]{12,}/$1$2****MASKED****/g' $f; done; gzip -f $OUT/*.log
```

**Pilot result (measured):**

| Gate | Result |
|---|---|
| AllTests | `tests executed: 831`: 827 pass, 1 fail (`GetUrlLibTest#testResolveDNS`, environmental, as in the baseline), 3 skip |
| Characterization | 30/30 green, **104,204 equivalence cases** against `golden/php8.5` |
| Source scan | 11/11, with assertion counts identical to the baseline (36,715 / 9,006 / 90,661) |
| `baseline_diff.py` | 869 executed, 0 regressions, 0 new failures, 0 now-passing, exit 0 |
| Strict lane | 831 executed, same outcomes. First-party sites went from 47 to 44 and events from 9,244 to 9,241 (exactly the 3 `isModEnabled` sites removed); 0 new sites; vendored unchanged at 4,200 |
| Signature diff | empty (187 functions) |
| Frozen paths | untouched |
| `architecture-critic` | no gratuitous divergence; no missed delta in the unit |

### 5.4 Errors hit in the pilot and their fixes

| Symptom | Cause | Fix |
|---|---|---|
| `strict_lane_gate.py` exits 1 with "new vs allowlist: 1" after a behavior-neutral edit | The allowlist is keyed `path:line` against the **legacy** tree. The pilot's net −1 line edit moved the existing `functions.lib.php:11342` deprecation to `:11341` | New `harness/remap_allowlist.py`: it maps every allowlisted legacy line through `git diff -U0 e1d7e7c` and drops lines inside edited hunks. **Always gate against the remapped allowlist**. Never hand-edit `strict_allowlist_phase1.txt` |
| The `zsh` one-liner `echo =====` fails ("not found") | zsh `=word` expansion | Use `echo "-- label"` in shell snippets |
| The source-scan command was not written down in Phase 1 | Playbook gap | Now in 5.3 step 3 (run each file directly; only `AllTests.php` checks `PHPUNIT_DISABLE_SOURCE_SCAN`) |
| The JUnit XML (not only the raw log) contains live API tokens | REST tests print `api_key=` into `system-out` | Step 8 masks `*.junit.xml` too. `baseline_diff.py` still reads them after masking (verified) |

### 5.5 Environment facts discovered in the pilot

1. **An uplifted unit on PHP 7.2 is not a supported combination**, but the installer still allows 7.2 until Phase 5 (DELTA-012). Measured:
   collapsing DELTA-013 in `dolSetCookie()` makes cookie writes fail silently on 7.2 (`setcookie(array)` returns NULL). So the working copy
   is *8.5-only in fact* from the first DELTA-013 commit on, while `check.php` still says ≥ 7.1. This is reported to the brief (5.6).
2. **The suite never reaches `GETPOST(...,'san_alpha')`**, so DELTA-018 has no runtime evidence in the strict lane. Only `CharSanAlphaTest` covers it.
3. **The `isModEnabled(null)` caller is unknown.** The strict log records the callee line, not the stack. It is a tracked item, not a fix in this unit.
4. One full proof cycle (5.3) takes about **3 minutes** wall-clock here: 2 × 30 s for the suite, about 90 s for characterization, and about 20 s for the scan.

### 5.6 Gap list (open after the pilot)

- **`main.inc.php:132`** carries the same `< 70300` cookie branch (DELTA-013) and belongs to its own unit. Apply the same edit there.
- **`ProductCombination2ValuePair`** (`htdocs/variants/class/ProductCombination2ValuePair.class.php:42`, no parent class) needs `#[\AllowDynamicProperties]`
  under DELTA-003. It is triggered from `functions.lib.php:11341` (`fetchObjectByElement`). It belongs to the `core/class` + variants unit, with the CommonObject cut.
- **The `isModEnabled(null)` caller**: find it with a temporary `debug_backtrace` in a **scratch** copy only, then record it in the catalog.
- **`dol_nboflines_bis` at `functions.lib.php:6885`** (DELTA-009): this site affects PDF line counts and has been added to the Q3 sign-off list. No characterization test exists yet.
- **No PHPStan/Phan run** per unit (DELTA-011, Phase 5). Gate C is a grep proxy for a real signature diff, and it reads single-line declarations only.
- **Order inside Phase 2.** If the approver keeps DELTA-013 collapses in Phase 2, raise the installer floor with them, or move
  DELTA-013 to Phase 5. See the proposed revision in the brief.
