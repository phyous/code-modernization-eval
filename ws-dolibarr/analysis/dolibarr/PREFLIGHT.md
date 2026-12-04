# Preflight — dolibarr → PHP 8.5

Date: 2026-10-14 (refreshed the same day with the person's answers) · Code: `legacy/dolibarr` →
`~/workspace/modernization-eval/src-dolibarr` · Intent: `INTENT.md` (uplift, PHP 7.1/7.2 → 8.5, drop PHP 7)

## Answers

1. **Scope**: Is this code the whole system or one part of a larger codebase? If it is a part, what outside depends on it, and is breaking that acceptable?
   > 'Whole system, standalone repo. But third-party modules (DoliStore) and htdocs/custom code call our public functions and classes, so no public signature may break in this pass.'
2. **Build & test locally**: Can this environment restore, build and run the tests? How long does full CI take?
   > 'Docker 29 is running here. Use containers: php:7.2-cli for the old side, php 8.5 (installed locally, or php:8.5-cli) for the new side, and a mariadb or postgres container for the database, following the before_script recipe in .travis.yml. Put any conf.php and test config in a scratch copy, never in the source tree. Full CI takes about 40 minutes.'
3. **Bespoke build infrastructure**: Is there organization-specific build or dependency machinery?
   > 'Only what you found: vendored libraries in htdocs/includes, and CI installs phpunit into htdocs/includes.'
4. **Prior attempts**: Has anyone tried to modernize this before? What went wrong?
   > 'We have made the code PHP 8 compatible step by step since v14 and raised the PHPStan level, but nobody has tried to drop PHP 7 support.'
5. **Off limits**: Is anything not allowed to change in this pass (another team's component, vendored code, generated code)?
   > 'The vendored libraries in htdocs/includes (they get upgraded separately), the database schema, and any public function or class signature used by external modules.'

### What the answers mean for later commands

- **Frozen in this pass:** `htdocs/includes/**` (all 1,955 vendored PHP files), the database schema (`htdocs/install/*/tables`,
  migrations), and every public function or class signature. That rules out adding scalar, return or nullable types to
  public APIs, renaming, reordering or removing parameters, and changing visibility. `brief` must treat each of these
  as a hard constraint, and `uplift` must not touch them.
- **Vendored deprecations stay put.** Implicit-nullable parameters in Restler, MaxMind and similar libraries remain
  as-is. If any of them breaks under 8.5 at runtime, it goes to the separate library-upgrade track instead of being
  patched here.
- **Test harness:** the PHPUnit runs need a scratch copy, outside both `legacy/` and the source tree, holding `conf.php`,
  the test config, and the CI-style composer install of PHPUnit into `htdocs/includes`. The copy is needed because CI writes
  into `htdocs/includes`, which is both frozen and protected here.
- **Prior work lowers the risk:** PHP 8 compatibility has been built up since v14, and the 0 parse errors under 8.5
  confirm it. The new work is *removing* PHP 7 paths and raising the floors, not making the code run on 8.x.

## Check 6 — Scope boundary

**Standalone repository** (git top-level is the source root, and no manifest reaches outside). Outbound: none.
**Inbound, confirmed by the person:** third-party DoliStore modules and `htdocs/custom/` code call Dolibarr's public
functions and classes. That makes the whole public PHP API a shared node. The decision is already made: **no public
signature may break in this pass**, so every shared node stays as-is and remains callable by existing modules. `brief`
records this as the transition decision for all public APIs.

## Results

| # | Check | Status | Found | Fix |
|---|---|---|---|---|
| 0 | Human answers | ✅ | All five answered (above) | — |
| 1 | Stack | ✅ | PHP web app (Dolibarr ERP/CRM). PHP 1.24M LOC in 4,331 files (2,715 first-party, 1,955 vendored under `htdocs/includes`), JS 182k, SQL 93k (773 MySQL table files, plus pgsql), CSS/LESS/Sass. No Composer manifest in use (`composer.json.disabled`, `"php": ">=7.1.0"`) | — |
| 2 | Analysis tooling | ✅ | `scc` 4.1.0, `python3` 3.14.7. `lizard` and `cloc` missing (only portfolio mode needs them) | `pip3 install lizard` (optional) |
| 3a | Build definition | ✅ | No compile step. CI is `.travis.yml` emulated by `.github/workflows/travis-emulated.yml`, with a PHP matrix of 7.2 / 8.5 / latest on MySQL and PostgreSQL. It pins Composer 2.2.18 + PHPUnit ^7.5 for 7.2 and Composer 2.4.4 + PHPUnit ^8 elsewhere, installed into `htdocs/includes`. PHPStan `phpVersion: 80200` (`phpstan.neon.dist:10`), Phan `PHAN_MIN_PHP: 7.2` (`phan.yml:25`). The person confirmed the vendored dependencies and the CI PHPUnit install into `htdocs/includes` are the only bespoke parts. Full CI takes about 40 minutes | Remove the 7.2 CI job and raise the Phan/PHPStan minimum as part of the uplift |
| 3b-L1 | Syntax on legacy code under PHP 8.5.11 | ✅ | `php -l` on all 2,715 first-party and 1,955 vendored files: **0 parse errors**. Deprecations only in tooling (`${var}` in `dev/build/makepack-dolibarr.php` and `test/phpunit/CodingPhpTest.php`; implicit-nullable parameters in `dev/tools/phan` stubs) | — |
| 3b-L2 | Build and run tests | ⚠️ | Not yet run. The recipe is agreed: `php:7.2-cli` (old side) and local PHP 8.5.11 or `php:8.5-cli` (new side), plus a MariaDB or PostgreSQL container, following `.travis.yml` `before_script`, with `conf.php` and test config in a scratch copy only. Docker 29.1.5 is running. Only `postgres:18-alpine` is present locally; `php:7.2-cli`, `php:8.5-cli` and `mariadb` are not pulled yet. PHPUnit: 171 files in `test/phpunit`, config `phpunittest.xml` | `docker pull php:7.2-cli mariadb` (plus `php:8.5-cli` if the containerized new side is preferred), then build the scratch copy. `uplift` does this when it sets up the side-by-side run |
| 3c | Target PHP 8.5 proven | ✅ | Throwaway project: PHP 8.5.11 + Composer + PHPUnit 13.4.2, one passing test using the 8.5 `\|>` operator. Deleted afterwards | — |
| 4 | Source completeness | ✅ | Include paths resolve. Data definitions present (`htdocs/install/mysql/tables`, migrations, pgsql). Binary-only: `htdocs/includes/geoip2/geoip2.phar` (vendored, frozen), `dev/build/exe/doliwamp/UsedPort.exe` (Windows packaging) | — |
| 5 | Optional context | ⚠️ | No telemetry or APM connected. Git is **shallow: 1 commit**, so there is no change-frequency signal | Optional: `git fetch --unshallow` in the source repository |
| 6 | Scope boundary | ⚠️ | Standalone repository, but **inbound consumers confirmed** (DoliStore modules, `htdocs/custom`). The decision is recorded: no public signature changes this pass | `brief` carries the decision; `uplift` enforces it |
| 7 | Source protected | ✅ | `.claude/settings.json` denies `Edit(/legacy/**)` and `Edit(/~/workspace/modernization-eval/src-dolibarr/**)`, covering the link and its real target. The workspace link is now correct (`legacy/dolibarr` → source) | — |

These rules cover Claude's file tools and the shell commands it recognizes, not a script that opens files itself. The
hard guarantee is a read-only mount or a sandbox.

## Uplift-specific findings

- **Side-by-side run is planned, not set up.** The old side is `php:7.2-cli`, the new side is PHP 8.5. Once those images
  are pulled, equivalence can be proved by running both, rather than against recorded outputs. That suits
  "Behavior must match exactly, including known quirks".
- **No migration tool is installed.** Rector (`LevelSetList::UP_TO_PHP_85`) and PHPCompatibility are missing, so the delta
  catalog is derived by Claude only. If Rector is added, its rule sets must exclude `htdocs/includes` and any rule
  that changes public signatures (for example adding parameter or return types to public methods).
- **Missing extension on the target: `imap`** (moved to PECL in 8.4). It is used by
  `htdocs/emailcollector/class/emailcollector.class.php`, `htdocs/admin/emailcollector_card.php` and `install/check.php`.
  This needs a decision in `brief`: install `pecl imap` in the 8.5 image, or rely on the vendored `webklex` library.
  Either way the frozen vendored code is not modified.
- **20 PHP-version branches** collapse once PHP 7 is dropped (`main.inc.php:132` and `functions.lib.php:1571`
  `PHP_VERSION_ID < 70300`, seven mailing pages branching on `>= 7.0`, `modBlockedLog.class.php:179`,
  `interface_99_modBlockedlog_ActionsBlockedLog.class.php:130`, `filefunc.inc.php:236` `< 8.4`, and others). Removing
  the dead branches must keep behavior on 8.5 the same and must not change any public signature.
- **Inconsistent floors:** `check.php:108-109` (error below 7.1, warn below 7.2), `composer.json.disabled` `>=7.1.0`, CI 7.2,
  PHPStan 8.2, Phan 7.2. The uplift sets all of them to 8.5. `check.php:131` already warns above 8.5.0.

## Verdict per command

| Command | Verdict | Why |
|---|---|---|
| `assess`, `map`, `extract-rules` | **Ready** | Tooling green, source complete, link fixed |
| `brief` | **Ready-with-gaps** | Answers are in. It still needs the discovery artifacts and `DELTA_CATALOG.md`. It must record the public-API freeze, the vendored and schema freeze, and the imap decision |
| `harden` | **Ready-with-gaps** | No PHP static-analysis or security tool installed locally (PHPStan, Phan, Psalm). Findings in `htdocs/includes` can only be reported, not patched, in this pass |
| `uplift` | **Ready-with-gaps** | Target 8.5 proven. (a) The side-by-side recipe is agreed, but images and DB are not pulled and the scratch copy is not built. (b) Rector is missing, so the catalog is Claude-derived only. (c) Inbound consumers are confirmed, and the decision is recorded: no public signature changes |
| `transform`, `reimagine` | n/a | Not on this road |

**Most important fix:** nothing is red. The next practical step is pulling `php:7.2-cli` and `mariadb` so that `uplift`
can run the test suite on both sides.

Next: `/code-modernization:modernize-assess dolibarr`
