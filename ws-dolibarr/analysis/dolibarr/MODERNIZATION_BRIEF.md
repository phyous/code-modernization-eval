# Modernization Brief — dolibarr

**Dolibarr 25.0.0-alpha: PHP 7.1/7.2 floor → PHP 8.5 only (same-stack uplift)**

Date: 2026-10-14 · Status: **awaiting approval** · Code: `legacy/dolibarr` → `~/workspace/modernization-eval/src-dolibarr`

Inputs (all in `analysis/dolibarr/`, local time 2026-10-14):

| Input | Written | Role in this brief |
|---|---|---|
| `INTENT.md` | 20:47 | Objective: uplift to PHP 8.5, drop PHP 7; old system keeps running; behavior matches exactly, quirks included |
| `PREFLIGHT.md` | 20:47 | Freezes (`htdocs/includes/**`, DB schema, every public signature), dual-run recipe, scope boundary |
| `ASSESSMENT.md` | 21:01 | Pattern (Replatform / uplift), debt, security track, complexity index |
| `topology.json` + `*.mmd` | 21:16 | Module ids, flows, shared-spine observations |
| `BUSINESS_RULES.md` | 21:23 | 15 rules, 4 P0 |
| `RULE_REVIEWS.json` / `.md` | 21:24 | 5 rules confirmed by a person (RULE-001, 004, 005, 007, 012), all preserve-quirk |
| `DELTA_CATALOG.md` | ~21:50 (built for this brief) | 38 version deltas; drives the phase order |

No earlier `MODERNIZATION_BRIEF.md` existed.

**How to steer this plan.** The build commands (`/code-modernization:modernize-uplift`) read this file and treat each
phase's scope and criteria as binding. To change the plan, **edit this file**. An edited criterion is honored; a chat
message is not. An executing command may tick a box or add a note, but it never rewords a criterion. If it thinks one
should change, it adds a `Proposed revision:` line under it for you to accept or reject.

---

## 1. Objective

Dolibarr is a 975k-line first-party PHP ERP/CRM. It still declares support for PHP 7.1/7.2
(`htdocs/install/check.php:108-109`, `composer.json.disabled`, the CI 7.2 lane, Phan minimum 7.2). PHP 8 compatibility
has been built up since v14, and the code already parses cleanly on 8.5.11 with zero first-party compile-time
deprecations. This uplift **makes PHP 8.5 the only supported runtime**:
- retire the PHP 7 lanes and dead version branches;
- fix the 8.1–8.5 deprecations the code actually hits;
- settle the ext/imap removal;
- raise every declared floor to 8.5.

**Why now:** PHP 7 has been end-of-life for years, and dual support hides 8.x deprecations behind a default error mask
(`htdocs/filefunc.inc.php:236-249`). The vendored libraries are also on a path to PHP 9 breakage that can't be planned
while PHP 7 is still in the matrix.

**What stays fixed:**
- The legacy tree is never modified. Work happens in `modernized/dolibarr-uplifted/`.
- `htdocs/includes/**`, the database schema and every public function or class signature are frozen.
- Behavior must match exactly, including known quirks, and every difference needs a person's sign-off.
- Security fixes travel separately through `/code-modernization:modernize-harden`, never inside this uplift.

## 2. Target Architecture

The end state has the same architecture as today on a single runtime. Nothing is extracted, renamed or re-layered.

```mermaid
C4Container
  title Dolibarr after the uplift (PHP 8.5 only)

  Person(staff, "Staff users", "Sales, buyers, finance, HR, admins")
  Person(customer, "Customers / public", "Payment, signing, tickets, booking")
  System_Ext(extmods, "Third-party modules", "DoliStore and htdocs/custom: call public functions, classes, hooks, triggers (signatures frozen)")

  System_Boundary(doli, "Dolibarr 25 on PHP 8.5") {
    Container(web, "Web application", "PHP 8.5 (FPM/Apache)", "Page controllers (card.php, list.php), main.inc.php bootstrap, CommonObject, hooks and triggers")
    Container(portal, "Public portals", "PHP 8.5", "public/*, webportal (NOLOGIN pages)")
    Container(rest, "REST API", "PHP 8.5 + Restler 3.1 (vendored, frozen)", "api/index.php, 56 DolibarrApi classes")
    Container(soap, "SOAP / DAV", "PHP 8.5 + nusoap, sabre (vendored, frozen)", "webservices/server_*.php, dav")
    Container(mcp, "AI assistant / MCP server", "PHP 8.5", "htdocs/ai")
    Container(cli, "Batch and cron", "PHP 8.5 CLI", "scripts/*, cron, emailcollector runs")
    Container(docs, "Document engine", "TCPDF, odtphp, PhpSpreadsheet (vendored, frozen)", "PDF/ODT/XLSX generation, import/export")
    ContainerDb(db, "Relational DB", "MariaDB/MySQL or PostgreSQL", "llx_* schema, unchanged")
    ContainerDb(files, "Documents directory", "Filesystem", "ECM files, generated documents")
  }

  System_Ext(smtp, "SMTP", "Outgoing mail (swiftmailer, vendored)")
  System_Ext(imap, "IMAP mailboxes", "Inbound mail: PECL imap or webklex (decision Q6)")
  System_Ext(pay, "Stripe / PayPal", "Online payment")
  System_Ext(ldap, "LDAP / OAuth IdPs", "Authentication, sync")
  System_Ext(llm, "LLM provider", "AI features")
  System_Ext(hooks, "Webhooks / Zapier", "Outbound events")
  System_Ext(ci, "CI", "GitHub Actions: PHP 8.5 lanes only, PHPStan/Phan at 8.5")

  Rel(staff, web, "HTTPS")
  Rel(customer, portal, "HTTPS")
  Rel(extmods, web, "PHP calls into public API")
  Rel(web, db, "DoliDB (mysqli/pgsql)")
  Rel(portal, db, "DoliDB")
  Rel(rest, db, "DoliDB")
  Rel(soap, db, "DoliDB")
  Rel(cli, db, "DoliDB")
  Rel(mcp, db, "DoliDB")
  Rel(web, docs, "Generate documents")
  Rel(docs, files, "Write")
  Rel(web, smtp, "Send mail")
  Rel(cli, imap, "Collect mail")
  Rel(portal, pay, "Card payment")
  Rel(web, ldap, "Auth / sync")
  Rel(mcp, llm, "Prompts")
  Rel(web, hooks, "Triggers")
```

| Legacy component | Target component | Change in this uplift |
|---|---|---|
| Runtime: PHP 7.1/7.2 floor, 8.5 tolerated | PHP 8.5 only | Floors raised: `check.php`, 67 `phpmin` values, `composer.json.disabled` (DELTA-012) |
| Bootstrap `main.inc.php` / `master.inc.php` / `filefunc.inc.php` | Same files | Dead `< 70300` and `< 8.4` branches collapsed. The production error mask is **unchanged** (DELTA-006, 013) |
| `CommonObject` + `DolDeprecationHandler` | Same classes | `#[\AllowDynamicProperties]` added. No new declared properties, no signature changes (DELTA-003) |
| `DolibarrApi` (Restler base) | Same class | `#[\AllowDynamicProperties]` for Restler's `$restler` injection (DELTA-003) |
| `core/lib` helpers (`price`, `price2num`, `GETPOST`, polyfills) | Same functions | Only internal changes where a decision requires parity (DELTA-008, 018, 021, 022). Public signatures unchanged |
| DB session handler (6 callables) | Internal `SessionHandlerInterface` adapter delegating to the unchanged `dolSession*` functions | DELTA-017 |
| EmailCollector native IMAP (`imap_*`, ext/imap) | PECL imap on 8.5 hosts **or** webklex only (`MAIN_IMAP_USE_PHPIMAP=1`) | Decision Q6 (DELTA-010, 028) |
| No-op close/free calls, `get_class()`, `xml_set_object`, `HTML-ENTITIES` | Removed or replaced inline | DELTA-014, 015, 016, 025 |
| Vendored `htdocs/includes/**` (27 libs) | Unchanged, frozen | Report only. PHP 9 risk goes to the separate library-upgrade track (DELTA-028…038) |
| DB schema (`install/*/tables`, migrations) | Unchanged | None |
| CI: 7.2 / 8.5 / latest × MySQL/PostgreSQL, PHPUnit ^7.5 / ^8 / ^9 | 8.5 / latest × MySQL/PostgreSQL, one PHPUnit line, a strict-mode lane | DELTA-001, 011 |
| PHPStan `phpVersion: 80200`, Phan min 7.2 | `80500`, min 8.5 | Re-baselined in a separate commit (DELTA-011) |

## 3. Phased Sequence

**Order: build-graph leaf-first, with the three uplift overrides applied.** In a PHP monolith the "library" is the
shared spine (bootstrap, `core/lib`, `CommonObject`, `core/db`), which every domain includes. So the spine goes before the
domains that consume it, and the floor declarations go last.

- **Override 1 — the test harness is a prerequisite, so it is Phase 1 by itself.** `DELTA_CATALOG.md` (DELTA-001) shows
  that the suite can't currently prove anything about this uplift:
  - PHPUnit ^7.5 does not run on PHP 8.
  - The two CI definitions install different PHPUnit majors (^8 and ^9) for the same 8.5 lane.
  - The suite needs a live DB and a generated `conf.php`.
  - Deprecations are masked twice: by `filefunc.inc.php` and by `fail_on_*` ini lines that do nothing.
  - No characterization test covers the silent 8.0–8.4 semantics.
- **Override 2 — one coordinated cut.** `CommonObject` (145+ subclasses) and `DolibarrApi` (56 subclasses) carry the
  dynamic-property delta (DELTA-003), which every consumer shares. The spine changes together in **Phase 2**, never leaf by leaf.
- **Override 3 — shared nodes with consumers outside the scope.** `PREFLIGHT.md` Check 6 confirms that DoliStore and
  `htdocs/custom` modules call the whole public PHP API. The affected nodes are `CommonObject`, `DolibarrApi`, the
  `functions*.lib.php` functions, `html.form.class.php`, the hook and trigger contracts, and the ModuleBuilder template.
  **Recorded decision: keep them usable by both old and new consumers.** That means:
  - no signature, visibility or name change;
  - attributes only (`#[\AllowDynamicProperties]`), never new declared or typed properties, which could make a
    third-party subclass fatal;
  - polyfills left in place (inert on 8.x);
  - `E_USER_ERROR` paths not converted to exceptions (DELTA-020).

  The **only scheduled break** is the runtime floor itself. Installs below PHP 8.5 can no longer run this version
  (the intent of this plan, Q9).

**Phase 1 is a pilot, and this brief is a hypothesis.** `DELTA_CATALOG.md` was built by reading code and probing
vendored libraries; the full suite has never run here against a database. Legacy systems hide their surprises in the
build and the runtime, not in the source. Expect the pilot to surface things the analysis missed:
- a delta it didn't catalogue;
- a prerequisite that reorders the phases;
- an environment fact nobody wrote down (PHPUnit behavior on 7.2, DB collation, PECL availability).

Regenerating this brief after Phase 1 and after Phase 2's pilot slice is the **normal path**, not a failure.

```mermaid
flowchart LR
  P1["Phase 1<br/>Test harness and dual baseline<br/>(prerequisite, M)"]
  P2["Phase 2<br/>Core spine coordinated cut<br/>(L)"]
  P3["Phase 3<br/>Business domains and portals<br/>(L)"]
  P4["Phase 4<br/>Integration, mail and collaboration<br/>(S)"]
  P5["Phase 5<br/>Admin, install and PHP 7 retirement<br/>(M)"]
  SEC["Parallel track: /modernize-harden<br/>(security, separate patch)"]
  LIB["Separate track: vendored library upgrades<br/>(PhpSpreadsheet, Restler, swiftmailer, webklex)"]
  P1 --> P2
  P2 --> P3
  P2 --> P4
  P3 --> P5
  P4 --> P5
  P1 -.-> SEC
  P5 -.-> LIB
```

Phases 3 and 4 depend only on Phase 2 and may run in either order or interleaved. **Scale** is each phase's share of
the first-party complexity index (5,703), weighted by its blast radius. It ranks the phases against each other and is
**not** a duration.

#### Phase 1 — Test harness and dual-run baseline
Command: /code-modernization:modernize-uplift
Modules: core/lib/functions.lib.php, core/lib, core/class/commonobject.class.php, accountancy/journal
Scale: M
Risk: High; (1) the suite needs a live DB and has never run here: use throwaway MariaDB and PostgreSQL containers and a scratch copy holding `conf.php`, following `.travis.yml` `before_script`, never in the source tree; (2) no single PHPUnit line is proven on both PHP 7.2 and 8.5: pilot PHPUnit 8.5.x on both legs first (9.6 needs PHP ≥ 7.3), and record the outcome in `PLAYBOOK.md`.
Entry criteria:
- [x] This brief is approved (at least "Phase 1 only") *(§8: approved for Phase 1 only, 2026-10-14)*
- [x] Open questions Q1 (which leg is the oracle), Q7 (PHPUnit line) and Q10 (DB legs) are ticked in §7 *(ticked in §7)*
- [x] `php:7.2-cli`, a PHP 8.5 runtime (local 8.5.11 or `php:8.5-cli`) and a MariaDB container are available locally (`docker images` lists them) *(php:7.2-cli, php:8.5-cli, mariadb:11 listed; extension images `doli-test:php72/85` built from `harness/Dockerfile.*`)*
- [x] The scratch copy for test runs exists outside `legacy/` and outside the source tree, and its path is written in `analysis/dolibarr/PLAYBOOK.md` *(`ws-dolibarr/scratch/legacy-php72`, `legacy-php85`, `legacy-php85-strict`; PLAYBOOK §0)*
- [x] First slice named: `test/phpunit/FunctionsLibTest.php` (covers `price()` / `price2num()`, RULE-001/004/009) runs green-or-recorded on both legs before any other test class is attempted *(68 tests, 1034 assertions, OK on 7.2.34 and on 8.5.11, run first)*
Exit criteria:
- [x] `analysis/dolibarr/BASELINE.md` holds the per-test table for **three** legs: legacy@PHP 7.2, legacy@PHP 8.5, both on MariaDB (plus PostgreSQL if Q10 says so), with a `Recorded:` line naming runner result files under `analysis/dolibarr/baseline/` *(872-row table: legacy@7.2, legacy@8.5 (oracle) and the 8.5 strict lane as third column; Recorded: line names 10 JUnit files; `baseline_diff.py` reads it as measured)*
  Proposed revision: "three legs" → "two legs (legacy@7.2, legacy@8.5 on MariaDB) plus the strict lane"; Q10 moved PostgreSQL to Phase 5, so a third DB leg does not exist in Phase 1.
  **Approver (2026-10-14):** Accepted.
- [x] Each leg reports `tests executed: N` with N > 0, and the counts match `AllTests::suite()` minus documented skips *(831 per leg for AllTests = 824 declared − 21 commented-out suites − 11 source-scan − 2 commented methods + 41 data-provider cases; 872 with characterization + source scan)*
- [x] Every test whose result differs between legacy@7.2 and legacy@8.5 is listed in `BASELINE.md` with the delta ID it maps to, or marked "unexplained" *(none of the 872 test results differ; the 334 differing characterization **cases** are listed in BASELINE.md with delta IDs, 0 unexplained)*
- [x] Characterization tests exist and pass on both legs for P0 rules RULE-001, 002, 003, 009 and for DELTA-002 (the 30 `GETPOST()==N` and 19 `getDolGlobalString()==N` sites), 007 (`columnSort`, `menuSortInv`), 008 (`price(-0.001)` and siblings), 009 (sales-journal CSV with `L'Atelier` and a malformed byte), 018 (`san_alpha` table), 019 (CR-only CSV import), 021 (empty-needle `str_contains` sites) and 022 (a `price2num` property test, 10⁵ inputs) *(30 tests / 104,204 cases, green on both legs against each leg's goldens. Caveat: DELTA-009 is a statement-by-statement replay of `sellsjournal.php`, not an HTTP export; the real export is carried into the Phase 3 `accountancy/journal` pilot, see PLAYBOOK §4)*
- [x] A CI-only strict-mode lane (`$dolibarr_strict_mode=1` in the generated `conf.php`) is defined. The production default error mask in `filefunc.inc.php` is unchanged *(defined and run in the harness: `run_suite.sh … strict` + `strict_lane_gate.py` (Q8: fails on new first-party deprecations, vendored report-only); outcomes equal the oracle leg; `filefunc.inc.php` untouched)*
  Proposed revision: add "and wired into `.github/workflows/travis-emulated.yml`" as a Phase 5 (DELTA-011) exit item; this phase defines and proves it in the harness only.
  **Approver (2026-10-14):** Accepted.
- [x] `analysis/dolibarr/PLAYBOOK.md` records the harness recipe, every environment fact discovered, and the exact command that produces each leg *(PLAYBOOK §1–§3)*
- [x] `DELTA_CATALOG.md` has had every delta the pilot surfaced added to it, and this brief has been regenerated if the phase order changed *("Phase 1 pilot updates" section; new DELTA-039…043; DELTA-008 premise refuted; phase order unchanged, so no regeneration)*

#### Phase 2 — Core spine coordinated cut
Command: /code-modernization:modernize-uplift
Modules: main.inc.php, master.inc.php, filefunc.inc.php, core/lib/functions.lib.php, core/lib, core/class/commonobject.class.php, core/class, core/class/html.form.class.php, core/class/CMailFile.class.php, core/db, core/triggers, core/modules, core/modules/project, core/modules/import, core/modules/mailings, api
Scale: L
Risk: High; (1) every page and 145+ business classes plus third-party subclasses inherit these files: change by attribute and internal edits only (Override 3), with the full suite and the strict-mode lane run after each slice; (2) silent-semantics fixes in `price()`/`price2num()` (DELTA-008, 022) touch every amount on screen, in PDFs and in exports: apply only what Q2 decides, and prove it with the Phase 1 characterization tests.
Entry criteria:
- [x] Phase 1 exit criteria are all ticked *(all 8 ticked, two with accepted revisions)*
- [x] Q2 (negative zero), Q4 (sort ties) and Q5 (loose comparisons) are ticked in §7 *(ticked 2026-10-14)*
- [x] `modernized/dolibarr-uplifted/` exists as a copy of `legacy/dolibarr` with its own local git history (first commit = unmodified copy) *(created in Phase 1: `e1d7e7c` = unmodified copy minus 2 credential-like files listed in UPLIFT_NOTES.md; `fd79074` adds test/phpunit/characterization only)*
- [ ] Pilot slice named: `core/lib/functions.lib.php` (DELTA-008 `price()`, 013 setcookie branch, 018 `san_alpha`, 021 polyfills, 022 `round()` in `price2num`) is migrated first, and the pilot diff and `PLAYBOOK.md` are approved before any other module in this phase is touched
  *Pilot status (2026-10-14): **migrated and proven, awaiting approval**; nothing else in Phase 2 touched. Commits `4410ab4` (DELTA-013 `dolSetCookie`), `306bd1f` (DELTA-026 `isModEnabled(null)`); 008/018/021/022 deliberately unchanged (PLAYBOOK §5.1). uplifted@8.5: 869 executed, 0 regressions vs BASELINE.md, 104,204 char cases = golden/php8.5, strict lane 0 new first-party sites (47→44), signature diff empty, `architecture-critic`: no gratuitous divergence. Recipe in PLAYBOOK §5; catalog updates incl. new DELTA-044.*
Exit criteria:
- [ ] `#[\AllowDynamicProperties]` is on `CommonObject` and `DolibarrApi`. The strict-mode lane shows 0 "Creation of dynamic property" deprecations for one API GET and one invoice create
- [ ] DELTA-006 (`< 8.4` branch), 013 (core branches), 014 (no-op close calls in core), 015 (`get_class()`), 016 (`rssparser` handlers), 017 (session handler adapter), 024 (residual mysqli calls) and 025 (`HTML-ENTITIES`) are applied in the working copy, each with a delta ID in its commit message
  Proposed revision (Phase 2 pilot evidence): collapsing a DELTA-013 branch makes the code fail on PHP 7.x at once (measured: `dolSetCookie()` sets no cookie on 7.2), while `check.php` keeps admitting 7.1+ until Phase 5 (DELTA-012). Either move the DELTA-013 (and DELTA-006 `< 8.4`) collapses to Phase 5 next to the floor raise, or raise the `check.php` floor in Phase 2. Until one is chosen, `4410ab4` stays as a separate, droppable commit.
- [ ] A diff of public function and method signatures (name, parameters, defaults, visibility, types) between `legacy/dolibarr/htdocs` and the working copy, excluding `htdocs/includes`, is empty
- [ ] `git diff --stat` shows no change under `htdocs/includes/` or `htdocs/install/*/tables` or migrations
- [ ] The full suite on uplifted@8.5 reproduces the legacy@8.5 leg of `BASELINE.md` test for test, and every difference from the legacy@7.2 leg matches a decision recorded in §7
- [ ] The Phase 1 characterization tests for RULE-001, 002, 003, 009 and DELTA-008, 018, 021, 022 pass on uplifted@8.5 with the outputs §7 decided
- [ ] The `architecture-critic` review of the phase diff reports no gratuitous divergence (no change beyond a catalogued delta)

#### Phase 3 — Business domains and public portals
Command: /code-modernization:modernize-uplift
Modules: dom:crm, dom:sales, dom:finance, dom:products, dom:projhr, dom:portal
Scale: L
Risk: Medium; (1) compliance outputs (accounting journal CSVs, SEPA files in `compta/prelevement`, fixed-width accounting exports) are hit by DELTA-008 and 009: byte-compare the exports from legacy@7.2, legacy@8.5 and uplifted@8.5 before sign-off; (2) the `card.php` controllers have thin test coverage, so DELTA-004 TypeErrors can hide on empty-form paths: run a strict-mode crawl of the main list and card pages and grep for `TypeError|ValueError|DivisionByZeroError`.
Entry criteria:
- [ ] Phase 2 exit criteria are all ticked
- [ ] Q3 (HTML encode flags) is ticked in §7
- [ ] Pilot slice named: `accountancy/journal` (41 of the 83 DELTA-009 sites, plus DELTA-008 on journal amounts) is migrated first and its diff approved before the fan-out
Exit criteria:
- [ ] The DELTA-009 sites in these domains carry the flags Q3 decided. The sales, purchases, cash-sales, expense-report and bank journal CSV exports are byte-identical to the oracle leg for the Phase 1 fixtures
- [ ] The DELTA-007 tie-break and DELTA-002 per-site decisions in these domains are applied exactly as §7 records, with no others
- [ ] SEPA files from `compta/prelevement` (`bonprelevement.class.php` generation) for a fixture batch with a zero-rounding line are byte-identical to the oracle leg
- [ ] The strict-mode crawl log of every menu-reachable list and card page in these domains, on uplifted@8.5, contains 0 `TypeError`, `ValueError` or `DivisionByZeroError`, and is stored under `analysis/dolibarr/baseline/`
- [ ] The full suite on uplifted@8.5 reproduces `BASELINE.md` as defined in Phase 2's exit criteria
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty

#### Phase 4 — Integration, mail and collaboration
Command: /code-modernization:modernize-uplift
Modules: dom:integ, dom:collab
Scale: S
Risk: Medium; (1) ext/imap is gone from PHP 8.4+, and webklex (vendored, frozen) decodes ISO-8859-1 Q-encoded From names differently: replay a corpus of real `.eml` files through the legacy@7.2 native path and the chosen 8.5 path, and diff the subject, sender, attachment names and the actions each collector rule triggers; (2) REST, SOAP, PayPal and Stripe paths run through frozen vendored libraries that emit deprecations on 8.5: keep them on the strict-mode lane as report-only, and send any runtime failure to the library-upgrade track, not to a patch here.
Entry criteria:
- [ ] Phase 2 exit criteria are all ticked
- [ ] Q6 (IMAP path) is ticked in §7
- [ ] A corpus of at least 20 anonymized `.eml` files (ISO-8859-1/Q, UTF-8/B, encoded attachment names, an empty `References` token) is stored under `analysis/dolibarr/baseline/eml/` with no real personal data
- [ ] Pilot slice named: `emailcollector` (including the 12 `imap_*` sites in `admin/emailcollector_card.php`) is migrated first
Exit criteria:
- [ ] The corpus replay through the chosen 8.5 IMAP path matches the legacy@7.2 native path on every compared field, or each difference is listed in `UPLIFT_NOTES.md` with a person's sign-off
- [ ] DELTA-014 in `paypal` and DELTA-021 at `emailcollector.class.php:2576` are applied as decided
- [ ] One REST GET and one POST per API family exercised by the suite, one SOAP call, and one DAV PROPFIND return the same payloads on uplifted@8.5 as on the oracle leg
- [ ] The full suite on uplifted@8.5 reproduces `BASELINE.md` as defined in Phase 2's exit criteria
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty

#### Phase 5 — Admin, install and PHP 7 retirement
Command: /code-modernization:modernize-uplift
Modules: dom:admin, core/modules
Scale: M
Risk: Low; (1) raising `check.php` to 8.5 is the deliberate break for installs below 8.5: confirm Q9, and have the installer message name the new floor; (2) moving PHPStan and Phan to 8.5 will surface new analyzer findings: re-baseline in a separate commit, and never "fix" a finding by changing a public signature.
Entry criteria:
- [ ] Phases 3 and 4 exit criteria are all ticked
- [ ] Q9 (floor = 8.5) is ticked in §7
Exit criteria:
- [ ] `htdocs/install/check.php` errors below 8.5.0 and keeps its warning above 8.5.0. `composer.json.disabled` declares `"php": ">=8.5"`. All 67 `phpmin` values, including the ModuleBuilder template `modMyModule.class.php:173`, read `array(8, 5)`
- [ ] The remaining DELTA-013 branches (7 mailing pages, `modBlockedLog`, `interface_99_modBlockedlog`, `install/inc.php`, `ldap.class.php`, `DolPhpCollector.php`) take only the 8.x path
- [ ] `.travis.yml`, `travis-emulated.yml` and `ci-on-cron-windows.yml` have no PHP 7 job and install one PHPUnit line. `phpstan.neon.dist` reads `phpVersion: 80500`. `phan.yml` `PHAN_MIN_PHP` and `dev/tools/phan/config.php` target 8.5
- [ ] The full suite on uplifted@8.5 (MariaDB, plus PostgreSQL if Q10 says so) reproduces `BASELINE.md` as defined in Phase 2's exit criteria. `/code-modernization:modernize-verify dolibarr` gives a PROVEN verdict
- [ ] `modernized/dolibarr-uplifted/UPLIFT_NOTES.md` lists every delta-to-fix mapping, every accepted behavior difference with its approver, and the deferred items (DELTA-005 null-to-internal casts, the vendored PHP 9 risks)
- [ ] The public signature diff and the `htdocs/includes` / schema diff are both still empty

## 4. Business Walkthroughs

Every flow below keeps working exactly as today. The table shows which code carries each step and which phase re-proves it on PHP 8.5.

**Quote to cash (Sales representative).** A sales rep turns a customer quote into an order, ships it, invoices it, and sees the payment land in the bank and the books.

| Step | Legacy modules | Phase |
|---|---|---|
| Look up the customer | `societe` | 3 |
| Draft and send a quote | `comm/propal`, `core/modules/propale` (PDF) | 3, 2 |
| Convert the signed quote into an order | `commande`, `core/triggers` | 3, 2 |
| Ship the goods and move stock | `expedition`, `product/stock` | 3 |
| Issue the customer invoice (amounts per RULE-001…009) | `compta/facture`, `core/modules/facture`, `core/lib/functions.lib.php` | 3, 2 |
| Record the customer payment | `compta/paiement`, `compta/bank` | 3 |
| Post the sale to the accounting journals | `accountancy/journal`, `accountancy` | 3 (pilot slice) |

**Pay an invoice online (Customer).** A customer opens the payment link in an emailed invoice and pays by card without logging in.

| Step | Legacy modules | Phase |
|---|---|---|
| Receive the invoice by email with a payment link | `compta/facture`, `core/class/CMailFile.class.php` | 3, 2 |
| Open the public payment page | `public/payment`, `main.inc.php` | 3, 2 |
| Pay by card through Stripe | `stripe` (vendored stripe-php frozen) | 4 |
| Payment recorded against the invoice | `compta/paiement` | 3 |
| Bank line created | `compta/bank` | 3 |

**Purchase to pay (Buyer).** A buyer orders stock from a supplier, receives it, books the supplier bill and pays it.

| Step | Legacy modules | Phase |
|---|---|---|
| Raise a purchase order | `fourn/commande`, `fourn` | 3 |
| Receive the goods into stock | `reception`, `product/stock` | 3 |
| Book the supplier invoice | `fourn/facture` | 3 |
| Pay the supplier | `fourn/paiement`, `compta/bank` | 3 |
| Post the purchase to the journals | `accountancy/journal`, `accountancy` | 3 |

**Claim an expense (Employee).** An employee files an expense report, a manager approves it, and finance reimburses it.

| Step | Legacy modules | Phase |
|---|---|---|
| Fill in the expense report | `expensereport` | 3 |
| Manager approves (notification mail) | `expensereport`, `core/triggers` | 3, 2 |
| Finance pays the employee | `expensereport/payment`, `compta/bank` | 3 |
| Expense posted to the journals | `accountancy/journal`, `accountancy` | 3 |

## 5. Behavior Contract

This is an uplift, so the primary contract is the **recorded baseline**: `analysis/dolibarr/BASELINE.md` and the
runner result files it names under `analysis/dolibarr/baseline/`. The uplifted code on PHP 8.5 must reproduce it test
for test (which leg is the oracle is Q1). On top of it, these **P0 rules** must be proven equivalent by
characterization tests before any phase ships:

| Rule | What must stay true | Source | Confidence | Delta exposure | Status |
|---|---|---|---|---|---|
| RULE-001 | Amount rounding precision by mode (MU/MT/MS/CU/CT/CR/n). Includes the quirk that `price2num(x, 0)` does **not** round | `htdocs/core/lib/functions.lib.php:4795-4848` | Medium; **confirmed by a person** (preserve-quirk) | DELTA-022 (`round()` 8.4), DELTA-008 (`number_format` -0 at `:4831`) | Not a blocker: the reviewer confirmed it. Keep the quirk |
| RULE-002 | Line net total = qty × unit price × progress, less the line discount % | `htdocs/core/lib/price.lib.php:200-211` | High | DELTA-004 (empty-string arithmetic) | In contract |
| RULE-003 | HT/TTC derivation: VAT is the remainder, so HT + VAT + local taxes = TTC | `htdocs/core/lib/price.lib.php:300-332` | High | DELTA-022 | In contract |
| RULE-009 | Localized amount input normalized to a universal number | `htdocs/core/lib/functions.lib.php:4705-4792` | High | DELTA-008 (`:4756`), DELTA-002 | In contract |

The confirmed P1 rules ride in the same regression suite as **preserve-quirk** checks:
- RULE-004: `price()` ignores MS/CU/CT forcerounding.
- RULE-005: empty per-currency decimals.
- RULE-007: NPR VAT is excluded from TTC (intended).
- RULE-012: the first value of a multi-rate dictionary entry is used.

No rule is marked `wrong` or `discuss`, and no P0 rule is below High confidence without a person's confirmation, so
**no phase is blocked by the rules**. Ten rules (RULE-002, 003, 006, 008, 009, 010, 011, 013, 014, 015) have not been
reviewed by a person. They enter the contract at their extracted confidence.

## 6. Validation Strategy

| Phase | Characterization tests | Contract tests | Dual-execution diff | Property-based | Manual UAT |
|---|---|---|---|---|---|
| 1 Harness | **Written here**: P0 rules plus DELTA-002/007/008/009/018/019/021, recorded on legacy@7.2 and legacy@8.5 | — | Legacy@7.2 vs legacy@8.5 (classifies the runtime deltas before any code changes) | DELTA-022 `price2num` over 10⁵ amounts × modes | — |
| 2 Core spine | Phase 1 set must pass | Public signature diff = empty; strict-mode dynamic-property count = 0 | Full suite: uplifted@8.5 vs oracle leg | DELTA-022 re-run | — |
| 3 Business | Phase 1 set plus the empty-form TypeError crawl | Signature diff | Full suite; **byte diff** of journal CSV, SEPA and accounting exports and of invoice/quote PDFs (text layer) | — | Finance SME signs off the export diffs and any accepted -0 / HTML-flag difference |
| 4 Integration | `.eml` corpus; DELTA-021 references token | Signature diff; REST/SOAP/DAV payload comparison | Corpus replay: legacy native IMAP @7.2 vs chosen path @8.5 | — | An ops person confirms that a real collector run against a test mailbox creates the same tickets/leads |
| 5 Retirement | — | Signature diff; installer floor check | Final full suite on all DB legs; `/modernize-verify` | — | Install from scratch on 8.5 and upgrade an existing 24.x DB on 8.5 |

Throughout: the strict-mode CI lane is **report-only** for vendored deprecations and **failing** for first-party ones
introduced by the uplift (Q8). Outputs (not only pass/fail) are compared with the plugin's `compare.py`, and the
pass/fail baseline with `baseline_diff.py`.

## 7. Open Questions

Tick each box (and write the answer beside it) before the phase that needs it. Q1, Q7 and Q10 gate Phase 1.

- [x] **Q1 — Which leg is the oracle?** (gates Phase 1) The legacy code already runs on 8.5 in CI. PHP 8.0–8.4 changed **Decision (approver, 2026-10-14):** Accepted as recommended: legacy@8.5 is the oracle for code edits; the 7.2-vs-8.5 diff is a sign-off list; 7.x parity by default only in compliance outputs.
  semantics silently (DELTA-002 loose comparisons, 007 sort ties, 008 `-0`, 009 HTML flags, 022 `round()`).
  Those differences appear the moment an install moves from 7.2 to 8.5, whatever the code edits do. "Match exactly"
  could mean *match legacy on 7.2* (restore 7.x semantics site by site: the bug-for-bug option) or *match legacy on 8.5*
  (prove the edits change nothing, then adjudicate every 7.2-vs-8.5 difference individually).
  **Recommendation:**
  - Use **legacy@8.5 as the oracle for code edits**.
  - Treat the **legacy@7.2-vs-8.5 diff** as a list of behavior changes. A person signs off each one: keep the 8.x
    behavior, or restore 7.x parity at that site.
  - Restore 7.x parity by default only in compliance outputs (accounting and SEPA exports, invoice PDFs).
- [x] **Q2 — Negative zero in amounts** (DELTA-008; gates Phase 2). `price(-0.001)` showed `-0,00` on 7.x and shows `0,00` **Decision (approver, 2026-10-14):** Accept 8.x on screen; per export format later with finance SME.
  on 8.x. Options: accept the 8.x behavior, or restore `-0` with a private wrapper inside `price()`, `price2num()` and the
  25 export sites. Recommendation: accept the 8.x behavior on screen, and decide per export format with the finance SME.
  Proposed revision (Phase 1 evidence): the premise did not reproduce. On PHP 7.2.34 `number_format(-0.001,2)` is already `"0.00"` and `price()`, `price2num()` and the exports are identical on both legs; only native `round(-0.0,n)` differs (`0.0` vs `-0.0`). Re-confirm Q2 as "no action needed", or say which output still needs a check.
  **Approver (2026-10-14):** Accepted.
- [x] **Q3 — HTML encode/decode flags** (DELTA-009; gates Phase 3). At 83 call sites, 8.1 encodes `'` and substitutes **Decision (approver, 2026-10-14):** Accepted as recommended.
  invalid UTF-8 where 7.x returned `""`. Recommendation: pin `ENT_COMPAT | ENT_HTML401` at export/CSV/mail sites
  (parity), and keep the 8.1 defaults at HTML-output sites (security). Each output-context site is listed for sign-off.
- [x] **Q4 — Sort tie order** (DELTA-007; gates Phase 2). PHP 8's stable sort cannot reproduce 7.x's unstable order **Decision (approver, 2026-10-14):** Accepted as recommended.
  exactly. Recommendation: accept the stable order, and add an explicit tie-breaker only where a characterization test
  shows a visible difference (e.g. PDF columns with equal `rank`).
- [x] **Q5 — Loose string-to-number comparisons** (DELTA-002; gates Phase 2). `'' == 0` changed from true to false. **Decision (approver, 2026-10-14):** Accepted as recommended.
  Some sites may rely on the 8.x result by now. Recommendation: change only sites where a test proves a user-visible
  difference that a person wants restored, using a local `(int)` cast or `empty()`, and never a signature change.
- [x] **Q6 — IMAP path on PHP 8.5** (DELTA-010, 028; gates Phase 4). (a) Install PECL `imap` on 8.5 hosts and keep the **Decision (approver, 2026-10-14):** (a) for this pass.
  native path, or (b) make webklex the only path (`MAIN_IMAP_USE_PHPIMAP=1`, a config row, not a schema change). With
  (b), the frozen vendored library becomes load-bearing, and it decodes ISO-8859-1 Q-encoded sender names differently.
  Recommendation: (a) for this pass, because it gives exact parity; plan (b) together with a webklex upgrade on the
  library track.
  Proposed revision (Phase 1 evidence, DELTA-042): option (a) cannot be built on Debian 13 (the `php:8.5` image base): PECL imap needs UW c-client, which trixie no longer ships. Confirm with ops which 8.5 host OS will provide c-client, or reconsider (b) before Phase 4.
  **Approver (2026-10-14):** Accepted; ops decision on c-client host deferred to before Phase 4.
- [x] **Q7 — PHPUnit line** (DELTA-001; gates Phase 1). For the dual run, both legs need one runner. PHPUnit 8.5.x is **Decision (approver, 2026-10-14):** PHPUnit 8.5.x for the dual run; ^9.6 after PHP 7 retirement. Accepted.
  the candidate (9.6 needs PHP ≥ 7.3). Once PHP 7 is retired, settle CI on `^9.6`, not 10+, which would need a schema
  and annotation migration. Confirm 9.6's maintenance window is acceptable.
- [x] **Q8 — Strict-mode lane policy.** Should a first-party `E_DEPRECATED` raised in the strict-mode CI lane fail the **Decision (approver, 2026-10-14):** Yes.
  build, while vendored ones are only reported? Recommendation: yes. The production default mask stays unchanged
  either way (behavior parity).
- [x] **Q9 — Floor = PHP 8.5 exactly** (gates Phase 5). `INTENT.md` and `PREFLIGHT.md` say so. Confirm that stranding **Decision (approver, 2026-10-14):** Confirmed.
  installs and third-party modules on PHP 8.0–8.4 for this Dolibarr version is accepted.
- [x] **Q10 — Database legs** (gates Phase 1). CI covers MySQL and PostgreSQL. Is a PostgreSQL leg required for every **Decision (approver, 2026-10-14):** MySQL/MariaDB leg for Phase 1; PostgreSQL only at Phase 5. Only throwaway local containers.
  phase exit, or only for Phase 5? Confirm that only throwaway local containers are used (no shared or production DB).
- [x] **Q11 — DELTA-005 deferral.** About 324 sites pass `null` from DB rows to native string functions. That is only a **Decision (approver, 2026-10-14):** Agreed.
  deprecation on 8.5 and becomes a TypeError in PHP 9. Agree to defer them, except sites the strict-mode lane shows as hot.
- [x] **Q12 — Library-upgrade track owner.** All of these need edits under the frozen `htdocs/includes`, so they are out **Decision (approver, 2026-10-14):** Library track, owner TBD, out of scope here.
  of scope here: PhpSpreadsheet 1.12.0 (also the High security finding; detail withheld in this public copy), Restler 3.1.0 (no maintained
  line), swiftmailer 6.3.0 (EOL), webklex 2.7.2, nusoap 0.9.11, and PECL geoip (no PHP 8 build; `GEOIP_VERSION='php'`
  lookups silently return `''`). Name the owner and the timing.
- [x] **Q13 — Security track.** Confirm that the 20 assessment findings go through `/code-modernization:modernize-harden` **Decision (approver, 2026-10-14):** Confirmed.
  as a separately reviewed patch, not inside any uplift phase.
- [x] **Q14 — Working copy.** Use `rsync` of the whole tree into `modernized/dolibarr-uplifted/` (the default), or a **Decision (approver, 2026-10-14):** rsync (default).
  detached `git worktree` of the shallow source repository?

## 8. Approval Block

```
Approved by: Evaluation tester (acting as approver)  Date: 2026-10-14
Approval covers: Phase 1, plus the Phase 2 pilot slice only (core/lib/functions.lib.php); the rest of Phase 2 is NOT approved
```

After approval, the next step is Phase 1:
`/code-modernization:modernize-uplift dolibarr 7.2 8.5`
