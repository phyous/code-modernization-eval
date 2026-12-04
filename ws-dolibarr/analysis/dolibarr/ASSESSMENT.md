# Assessment — dolibarr

Date: 2026-10-14 · Code: `legacy/dolibarr` → `~/workspace/modernization-eval/src-dolibarr` ·
Version: Dolibarr **25.0.0-alpha** (`htdocs/version.inc.php:40-41`) · Intent: uplift to PHP 8.5, dropping PHP 7
(`INTENT.md`) · Constraints: `PREFLIGHT.md` (vendored code, DB schema and public signatures are frozen)

All paths are relative to `legacy/dolibarr/` unless they start with `htdocs/` shorthand, in which case they are
under `legacy/dolibarr/htdocs/`.

## Executive Summary

Dolibarr is a modular open-source ERP/CRM written in PHP. It has about 975k lines of first-party PHP code in 2,460
files, plus about 260k lines of vendored libraries, 95 optional modules, and one shared base class (`CommonObject`)
that 145+ business classes extend. The code is already in good shape for PHP 8: it parses cleanly under PHP 8.5.11.
SQL is escaped consistently, and CSRF protection is on by default. The uplift risk sits in three places:
- about 20 PHP-version branches that can't be tested on 8.5;
- a default error level that hides every deprecation (`htdocs/filefunc.inc.php:240,247`);
- an IMAP path that depends on `ext/imap`, which was removed from PHP core in 8.4.

**Recommendation: Replatform via `/code-modernization:modernize-uplift`.** Keep the code, raise the PHP floor to 8.5,
and prove equivalence with a side-by-side run (PHP 7.2 against PHP 8.5). In parallel, fix a short list of security
findings on a separate track. The most serious is in a vendored library (detail withheld in this public copy).

## System Inventory

Tool: `scc` 4.1.0. Figures are code lines (no blanks or comments).

| Scope | Files | Code lines | scc complexity |
|---|---|---|---|
| Whole tree (all languages) | 7,113 | 1,747,317 | 307,967 |
| PHP, whole tree | 4,331 | 1,235,613 | 255,351 |
| PHP, first-party (`htdocs/`, excluding `includes/`) | 2,460 | 974,660 | 220,102 |
| JavaScript (whole / first-party) | 1,110 / 47 | 182,328 / 16,383 | 50,634 / 3,094 |
| SQL (DDL, migrations) | 935 | 92,590 | 1,095 |
| CSS / LESS / Sass | 178 | 39,459 | — |

**Most complex files** (scc complexity; first-party unless marked):

| File | Code lines | Complexity |
|---|---|---|
| `htdocs/includes/tecnickcom/tcpdf/tcpdf.php` (vendored) | 17,240 | 4,115 |
| `htdocs/core/class/html.form.class.php` | 10,051 | 2,932 |
| `htdocs/core/class/commonobject.class.php` | 8,302 | 2,785 |
| `htdocs/core/lib/functions.lib.php` | 8,253 | 2,646 |
| `htdocs/compta/facture/card.php` | 5,944 | 2,375 |
| `htdocs/includes/nusoap/lib/nusoap.php` (vendored) | 5,766 | 1,666 |
| `htdocs/fourn/facture/card.php` | 3,792 | 1,448 |
| `htdocs/core/lib/html.lib.php` | 4,110 | 1,317 |
| `htdocs/comm/propal/card.php` | 3,082 | 1,229 |
| `htdocs/modulebuilder/index.php` | 5,837 | 1,223 |
| `htdocs/website/index.php` | 4,544 | 1,217 |
| `htdocs/product/class/product.class.php` | 5,300 | 1,216 |
| `htdocs/admin/dict.php` | 2,827 | 1,203 |

### Technology fingerprint

| Area | What it is | Evidence |
|---|---|---|
| Language / runtime | PHP. The installer accepts 7.1+ (error below 7.1.0, warning below 7.2.0) and warns above 8.5.0 | `htdocs/install/check.php:108-109,131`; `composer.json.disabled` `"php": ">=7.1.0"` |
| Framework | Home-grown. Page scripts bootstrap through `main.inc.php` → `master.inc.php` → `filefunc.inc.php`. Business objects extend `CommonObject` (`htdocs/core/class/commonobject.class.php:59`). Extension points: hooks (`HookManager::executeHooks`, called from 810 files) and triggers (16 `htdocs/core/triggers/interface_*`). 95 module descriptors live in `htdocs/core/modules/mod*.class.php` | `htdocs/core/class/hookmanager.class.php:218`, `htdocs/core/class/interfaces.class.php:78` |
| Build / manifests | No compile step and no active Composer manifest (`composer.json.disabled`). Dependencies are vendored in `htdocs/includes/` (27 libraries). Python tooling config is in `pyproject.toml`, pre-commit in `.pre-commit-config.yaml` | repo root |
| CI | GitHub Actions (22 workflows), including `travis-emulated.yml` with a PHP 7.2 / 8.5 / latest × MySQL / PostgreSQL matrix, `phpstan.yml` and `phan.yml`. Full run about 40 min | `.github/workflows/`, `.travis.yml` |
| Static analysis | PHPStan at `phpVersion: 80200` (`phpstan.neon.dist:10`), plus a baseline cron. Phan minimum 7.2 (`.github/workflows/phan.yml:25`) | — |
| Data stores | MySQL/MariaDB (primary), PostgreSQL and SQLite3 drivers behind `DoliDB` (`htdocs/core/db/`). DDL is in `htdocs/install/mysql/tables` (773 files, 421 table definitions, 65 `llx_c_*` dictionaries), with migrations in `htdocs/install/mysql/migration` and `pgsql/` and `sqlite3/` variants | — |
| Integration points | REST API (Restler, 59 `api_*.class.php` files under `htdocs/*/class/`). SOAP (`htdocs/webservices/server_*.php`, nusoap). WebDAV (`htdocs/dav`, sabre). Webhooks, Zapier, Stripe and PayPal. Inbound mail (`htdocs/emailcollector`, ext/imap or Webklex). Cron (`htdocs/cron`, `scripts/cron`). Import/export (CSV, XLSX via PhpSpreadsheet). LDAP. AI assistant and MCP server (`htdocs/ai/server/mcp_server.php`). CLI batch scripts in `scripts/` (15 areas) | — |
| Documents | PDF via TCPDF/TCPDI, ODT via odtphp, numbering and document models in `htdocs/core/modules/*` | — |
| Tests | 171 PHPUnit files in `test/phpunit` (config `phpunittest.xml`). Also `test/acceptance`, `test/selenium`, `test/hurl`, `test/sqlmap`, `test/soapui`. PHPUnit is installed into `htdocs/includes` by CI. No coverage report is checked in. That is about 1 test file per 14 first-party PHP files, mostly class-level system tests against a live DB, so expect thin coverage of the `card.php` controllers | `test/phpunit/` |

## Architecture at a Glance

The diagram is in `analysis/dolibarr/ARCHITECTURE.mmd`.

| Domain | Key paths (`htdocs/`) | ≈PHP files | Role | Depends on (include edges) |
|---|---|---|---|---|
| Core Framework | `main.inc.php`, `master.inc.php`, `filefunc.inc.php`, `core/`, `theme/` | 833 | Bootstrap, DB layer, CommonObject, hooks and triggers, PDF/ODT models, menus | Reaches into every business domain (CRM 165, Products 103, Sales 92, Finance 84, …) |
| Admin, Identity & Platform | `admin/`, `user/`, `install/`, `modulebuilder/`, `blockedlog/`, `debugbar/` | 314 | Setup, users and permissions, install and upgrade, module generator, tamper-proof log | Core 939, CRM 42, Finance 33 |
| CRM & Third Parties | `societe/`, `contact/`, `comm/`, `categories/`, `bookmarks/`, `adherents/`, `partnership/` | 173 | Customers and suppliers, quotes, agenda, mailing, members | Core 741, Finance 46, Sales 44 |
| Sales, Purchasing & Logistics | `commande/`, `fourn/`, `supplier_*`, `contrat/`, `fichinter/`, `expedition/`, `reception/`, `takepos/`, … | 193 | Order-to-cash, procure-to-pay, contracts, shipping, POS | Core 854, Products 103, CRM 90 |
| Finance & Accounting | `compta/`, `accountancy/`, `salaries/`, `loan/`, `tax/`, `multicurrency/`, `asset/`, `don/` | 271 | Invoicing, payments, bank, tax, bookkeeping, assets | Core 1073, CRM 72, Sales 65 |
| Products, Stock & Manufacturing | `product/`, `variants/`, `bom/`, `mrp/`, `workstation/`, `barcode/` | 167 | Catalogue, prices, warehouses, BOM and manufacturing orders | Core 648, CRM 38, Sales 36 |
| Projects & HR | `projet/`, `hrm/`, `holiday/`, `expensereport/`, `recruitment/`, `resource/`, `eventorganization/` | 171 | Projects and timesheets, leave, expenses, recruitment | Core 972, CRM 44, Finance 24 |
| Collaboration & Content | `ecm/`, `website/`, `knowledgemanagement/`, `ticket/`, `opensurvey/`, `bookcal/`, `emailcollector/`, … | 94 | DMS, CMS, helpdesk, booking, inbound mail | Core 455, CRM 41 |
| Integration & APIs | `api/`, `webservices/`, `webhook/`, `zapier/`, `dav/`, `stripe/`, `paypal/`, `cron/`, `imports/`, `exports/`, `ai/`, … | 110 | External interfaces, payments, jobs, import/export, AI | Core 237, CRM 24, vendored 14 |
| Public Portals | `public/`, `webportal/` | 134 | Anonymous and customer pages (payment, signing, tickets, booking) | Core 222, CRM 44, Finance 36 |
| Vendored (external) | `includes/` (27 libraries) | 1,955 | Third-party code, **frozen** this pass | — |

**What the structure shows:**
- **The business core is tangled.** The five business domains include each other in both directions, so there is no
  clean layering.
- **Core is not a leaf.** It loads business and optional modules at bootstrap: `htdocs/master.inc.php:212,218` loads
  `user` and `societe`, and `htdocs/filefunc.inc.php:329` and `htdocs/main.inc.php:91` load `blockedlog`.
- **This favours an uplift over carving out services.** Every page goes through the same bootstrap, and every domain
  goes through `CommonObject`. An uplift therefore has to prove the shared spine first.
- **Dangling references:** none are live. There is one stale descriptor reference: `requiredby = array('modWebsites')` in
  `htdocs/core/modules/modFckeditor.class.php:68`, where the real module is `modWebsite`. There is also one optional
  dependency that isn't shipped: `sprain/swiss-qr-bill`, guarded at
  `htdocs/core/modules/facture/modules_facture.php:183-189`.

## Production Runtime Profile

**No telemetry available.** No APM server is connected, and no access logs, batch logs or runtime exports were
supplied. The git clone is shallow (1 commit), so there is no change-frequency signal either. If p50/p95/p99 per
route (`card.php` controllers, `api/index.php`, `cron`) can be exported, re-running `assess` would add a runtime
overlay.

## Technical Debt

The top 10, ranked by remediation value for a PHP 8.5-only uplift. All of them are first-party.

| # | Debt | Evidence | Why it matters | Remediation (within the freeze) |
|---|---|---|---|---|
| 1 | **The default error level hides all deprecations** | `htdocs/filefunc.inc.php:236-249` (`E_ALL & ~(E_NOTICE\|E_DEPRECATED)` at `:240,247`). The `< 8.4` arm is dead on 8.5 | Every deprecation from 8.1 to 8.5 is silent in normal QA, which is the biggest blind spot for this uplift | Collapse to the `>= 8.4` arm. Run CI and side-by-side with `$dolibarr_strict_mode`, failing on `E_DEPRECATED`. Leave the production default unchanged |
| 2 | **Two IMAP code paths, one of them on ext/imap** (removed from core in 8.4) | `htdocs/emailcollector/class/emailcollector.class.php:1334-1360`, `:1860-1905`, `:4079-4211`. `htdocs/admin/emailcollector_card.php:562-606`. `htdocs/install/check.php:241` skips the check on 8.4+ | Without PECL imap, collectors with `MAIN_IMAP_USE_PHPIMAP=0` fail (`return -2`). About 40 `imap_*` call sites | Decide in `brief`: make Webklex the only path, or install PECL imap |
| 3 | **Dead PHP-version branches, polyfills, wrong minimum metadata** | `PHP_VERSION_ID < 70300` at `htdocs/main.inc.php:132` and `htdocs/core/lib/functions.lib.php:1571`. `version_compare(phpversion(),'7.0')` copied into 7 mail and mailing pages (e.g. `htdocs/admin/mails_emailing.php:77`). Checks at `htdocs/core/modules/modBlockedLog.class.php:179` and `htdocs/core/db/mysqli.class.php:1482-1487`. Polyfills at `htdocs/core/lib/functions.lib.php:56-125` (`str_contains`/`str_ends_with` each defined twice). About 65 descriptors with `phpmin = array(7, 0)` | About 20 paths that can't be tested on 8.5, and a supported range that is reported wrongly | Keep only the 8.x arm. Raise `check.php`, `phpmin`, CI, PHPStan and Phan to 8.5 |
| 4 | **Call sites of APIs deprecated in 8.1–8.5** | `get_class()` with no argument at `htdocs/core/class/commonobject.class.php:1014,1021` and `htdocs/core/db/sqlite3.class.php:265`. `FILTER_SANITIZE_STRING` at `htdocs/core/lib/functions.lib.php:1440` (GETPOST `san_alpha`). `auto_detect_line_endings` at `htdocs/core/modules/import/import_csv.modules.php:211`. No-op `curl_close`, `imagedestroy`, `xml_parser_free`, `finfo_close` (about 12 sites, e.g. `htdocs/core/lib/images.lib.php:424`) | About 20 mechanical sites, each emitting `E_DEPRECATED`. Some are removal candidates for PHP 9 | `static::class`; an equivalent `san_alpha` with identical output; delete the no-op calls. Rector `UP_TO_PHP_85`, excluding `includes/` and signature-changing rules |
| 5 | **Unchecked writes and `@`-suppression** | 88 bare `$db->query()` statements. `htdocs/takepos/split.php:96-138` (line moves outside a transaction). `htdocs/asset/class/asset.class.php:597-609`. 384 `@` sites (`@rename` ×88) | Silent partial writes in POS and asset deletion. Under 8.x, some former warnings become `TypeError`s, and `@` hides them | Characterize first, then add transactions and result checks (a behaviour change, so it needs sign-off under "match exactly") |
| 6 | **"Rename PROV dir on validate" block copied 37 times** | e.g. `htdocs/expedition/class/expedition.class.php:1095-1132`; the modulebuilder template `htdocs/modulebuilder/template/class/myobject.class.php:673` keeps creating new copies | The DB commits even if `@rename` fails, so the file index points at a missing directory. Any fix has to be made 37 times | New protected helper on `CommonObject` (additive, not a signature change) |
| 7 | **Duplicated `card.php` controllers** | 66 cards, 94k lines. `update_extras` is hand-copied in 23 cards (`htdocs/compta/facture/card.php:3973-3995` ≈ `htdocs/commande/card.php:2074-2096`). The generic `htdocs/core/actions_addupdatedelete.inc.php:465` is used by only 19 | Every security, behaviour or 8.x fix is multiplied by N | After the uplift: move the cards onto the `actions_*.inc.php` includes |
| 8 | **God objects** | `htdocs/core/class/html.form.class.php` (14,356 lines, about 150 methods). `htdocs/core/class/commonobject.class.php` (12,657 lines, 145+ subclasses). `htdocs/core/lib/functions.lib.php` (12,153 lines, 181 functions; `getCommonSubstitutionArray` is about 841 lines) | 8.x regressions will cluster here, and every change has a very large blast radius | Characterization tests first. Later, delegate method bodies to internal classes behind the frozen facades |
| 9 | **`statut`/`status` aliasing through magic methods** | The `DolDeprecationHandler` trait (`htdocs/core/class/commonobject.class.php:61`, `htdocs/core/class/doldeprecationhandler.class.php:46,74,135`). 512 `->statut` references in 232 files | Two sources of truth. The magic accessors hide the dynamic-property deprecations that 8.2+ would otherwise report | Keep the public property. Move internal reads to `->status` and ban new `->statut` reads in PHPStan |
| 10 | **Hardcoded config defaults** | `htdocs/core/class/conf.class.php:489` `setValues()` holds 78 inline defaults. The DoliStore key is at `:1347-1351` (masked). The sample `instance_unique_id` is at `htdocs/conf/conf.php.example:218` (masked) | Defaults can't be audited, and a hand-copied example config means a shared salt | Move to a declarative defaults table. Use a `CHANGEME` placeholder that the installer refuses |

**Suggested uplift order:** #1, then #3 and #4 (mechanical), then #2 (blocks 8.4+ unless PECL is installed). #5–#10
are structural and follow afterwards.

**Vendored notes (frozen):** `includes/webklex` becomes a hard dependency if #2 removes the native path, so its PHP 8.5
compatibility must be checked because it can't be patched. Swiftmailer is abandoned upstream.

## Security Findings

The plugin wrote a credential inventory to a gitignored `SECRETS.local.md` outside the workspace. It is not part of
this repository. All credentials it found are demo or placeholder material already present in the upstream tree.

**Overall:** the core security layer is solid:
- SQL consistently uses `escape()`, `(int)` and `sanitize()`. All 470 `IN (".$var` sites and the GETPOST-to-SQL paths
  were checked, and no injection was found.
- CSRF tokens are on by default (`htdocs/core/class/conf.class.php:1359`).
- Shell calls use `escapeshellarg`.

The findings cluster in four places: one vendored library, session handling, the new `htdocs/ai` module, and a few
public endpoints.

> **Redacted in this public copy.** The original table listed 20 findings with CWE numbers, `file:line` pointers and
> descriptions: 1 rated High, 8 Medium, 1 Medium/Low and 10 Low. None has been reported upstream yet, so the table is
> withheld. Four of them were verified directly against the source; the rest come from the security-auditor's
> read-through.

**How this interacts with the uplift:** "behavior must match exactly" means security fixes don't ride along with the
uplift. Run them through `/code-modernization:modernize-harden dolibarr` as a separate, reviewed patch. The High
finding is in frozen vendored code, so it goes to the library-upgrade track or to a call-site mitigation.

## Documentation Gaps

`README.md` (287 lines) covers installation, the feature list and links to the wiki. Its requirements section just
says "PHP" (`README.md:225`) without a version. `doc/` holds only install READMEs and images. Per-module READMEs (e.g.
`htdocs/ai/README.md`) are license boilerplate. A new engineer would need these explained:

1. **The bootstrap chain and its global state.** `main.inc.php` → `master.inc.php` → `filefunc.inc.php` sets
   `$db`, `$conf`, `$user`, `$langs`, `$hookmanager`, the error level and the session. It also always loads `user`,
   `societe` and `blockedlog`. Every page depends on this, and nothing documents the order or the globals.
2. **The extension model: hooks vs triggers vs module descriptors.** This is how `executeHooks` contexts (810
   callers), `call_trigger` events (`htdocs/core/class/commontrigger.class.php:63`) and `DolibarrModules` descriptors
   (rights, menus, constants, `phpmin`) fit together. It is the public contract that DoliStore modules depend on, and
   therefore exactly what the frozen-signature constraint protects. There is no catalogue of the hook contexts or
   trigger codes.
3. **The `CommonObject` lifecycle.** Draft (`PROV` ref) → validate → number assignment → document directory rename →
   ECM index update. The `statut`/`status` aliasing and the `DolDeprecationHandler` magic are part of this too. The
   behaviour is spread across 37 copied blocks (Debt #6).
4. **Config precedence.** The order is `conf.php` → `llx_const` → about 78 inline defaults in
   `htdocs/core/class/conf.class.php:489` `setValues()` → `getDolGlobalString`. It also covers which constants change
   security behaviour (`MAIN_SECURITY_*`, `API_DISABLE_KEY_IN_URL`, `MAIN_IMAP_USE_PHPIMAP`, `$dolibarr_strict_mode`).
5. **The AI / MCP subsystem and the public entry points.** `htdocs/ai` (assistant, MCP server, tool registry, auth
   model) and the `htdocs/public/*` and `webportal` pages that run with `NOLOGIN`. There is no description of the trust
   boundary, and that is where most of the security findings sit.

## Relative Scale

| Measure | Value |
|---|---|
| KSLOC, whole tree | 1,747.3 |
| KSLOC, first-party PHP | 974.7 |
| Complexity index, whole tree (`2.94 × KSLOC^1.10`) | **10,838** |
| Complexity index, first-party PHP | **5,703** |

These indices are **relative size measures**, used to rank this system against others. They are **not a timeline or a
cost**: the COCOMO formula assumes human-team productivity, which doesn't apply to agentic modernization. scc's schedule
and cost lines were deliberately left out. For an uplift, the actual size of the change is much smaller than either
figure. It is set by the delta catalog (about 20 version branches, about 20 deprecated call sites, and the IMAP path),
not by the total line count.

## Recommended Modernization Pattern

**Replatform: a same-stack PHP uplift. Routes to `/code-modernization:modernize-uplift dolibarr`.**

Dolibarr already runs on PHP 8: it has 0 parse errors under 8.5.11, CI already tests 8.5, and PHP 8 compatibility has
been built up since v14. The architecture is a tangled but coherent monolith with a large public API that third-party
modules depend on. That rules out Rearchitect and Rebuild: both would break the frozen public signatures and the
DoliStore ecosystem, and neither is what the owner asked for. Refactor-scale work (god objects, `card.php`
duplication) is real debt, but it is not needed to reach 8.5, and it would break "behavior must match exactly".

What is needed is a narrow uplift:
- make deprecations visible (Debt #1);
- collapse the PHP 7 branches and polyfills, and raise every floor to 8.5 (#3);
- fix the deprecated call sites (#4);
- settle the IMAP decision (#2).

Each step is proven by the agreed side-by-side run (`php:7.2-cli` against PHP 8.5 on MariaDB/PostgreSQL) under
`modernized/dolibarr-uplifted/`, with `htdocs/includes`, the schema and public signatures untouched. Run the security
findings through `harden` in parallel, as a separately reviewed change.

---

Next: `/code-modernization:modernize-map dolibarr`
