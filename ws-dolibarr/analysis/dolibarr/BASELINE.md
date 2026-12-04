# BASELINE: dolibarr, legacy code on PHP 7.2 and PHP 8.5 (Phase 1 dual run)

Date: 2026-10-14 · Code: `legacy/dolibarr` → `~/workspace/modernization-eval/src-dolibarr` (Dolibarr 25.0.0-alpha, unmodified),
run from scratch copies (`scratch/legacy-php72`, `scratch/legacy-php85`). The recipe is in `PLAYBOOK.md`.

**This is a true dual run, measured.** The same suite and the same PHPUnit (8.5.56) ran on both runtimes against identical seeded
MariaDB 11.8 databases. Per brief Q1, **legacy@8.5 is the oracle for code edits** (the `Result` column below). The legacy@7.2
column is the behavior that the 7.2-vs-8.5 sign-off list is measured against.

Recorded: baseline/legacy-php85.junit.xml baseline/legacy-php72.junit.xml baseline/char-legacy-php85.junit.xml baseline/char-legacy-php72.junit.xml baseline/scan-legacy-php85.LangTest.junit.xml baseline/scan-legacy-php85.CodingSqlTest.junit.xml baseline/scan-legacy-php85.CodingPhpTest.junit.xml baseline/scan-legacy-php72.LangTest.junit.xml baseline/scan-legacy-php72.CodingSqlTest.junit.xml baseline/scan-legacy-php72.CodingPhpTest.junit.xml

Raw runner logs are kept gzip'd next to those files (`*.log.gz`, API tokens masked). Repeat runs `legacy-php{72,85}-rerun.junit.xml`
are identical test for test to the first runs (no flaky test). Characterization output diff: `baseline/char-golden-diff-php72-vs-php85.diff`.
Seed DB diff (DB upgraded 4.0.0→25.0.0 by PHP 7.2 vs by PHP 8.5, secrets masked): `baseline/db/seed-diff-72-vs-85.diff`.

## Legs

| Leg | Runtime | DB | Suites | Tests executed | Pass count | Fail count | Error count | Skip count |
|---|---|---|---|---|---|---|---|---|
| legacy@7.2 | PHP 7.2.34 (`doli-test:php72`, with ext/imap) | MariaDB 11.8.9, seed built on 8.5 | AllTests + characterization + source scan | 872 | 868 | 1 | 0 | 3 |
| legacy@8.5 (oracle) | PHP 8.5.11 (`doli-test:php85`, **no ext/imap**, see DELTA-042) | same seed | same | 872 | 868 | 1 | 0 | 3 |
| legacy@8.5 strict lane | PHP 8.5.11, `$dolibarr_strict_mode=1` | same seed | AllTests only | 831 | 827 | 1 | 0 | 3 |

- legacy@7.2: **tests executed: 872** (AllTests 831 + characterization 30 + source scan 11)
- legacy@8.5: **tests executed: 872** (AllTests 831 + characterization 30 + source scan 11)
- legacy@8.5 strict lane: **tests executed: 831** (AllTests). Report-only for vendored deprecations; it fails on new first-party ones (Q8). See `strict-lane/STRICT_LANE_REPORT.md`.
- PostgreSQL leg: **not run in Phase 1** (Q10: PostgreSQL only at Phase 5).

**Count reconciliation against `AllTests::suite()`:** 133 suites declare 824 `test*` methods. From those, subtract:
- 21 in five suites that are commented out (`CoreTest`, `AiMcpWireTest`, `AiWriteConfirmationTest`, `DateLibTzFranceTest`, `PhpSessionInDbTest`, at `AllTests.php:174-227`);
- 11 in the three source-scan suites, which `PHPUNIT_DISABLE_SOURCE_SCAN=1` turns off (CI default; they were run separately below);
- 2 methods inside comments (`FactureTest::testFactureLoadBoard`, `DoliDBTest::testPrepareExecute`).

That leaves 790. Data providers add 41 cases (`CommonObjectTest` +12, `FormTest` +29), so **831 = 831 executed** on every leg. The source-scan
suites (`LangTest` 4, `CodingSqlTest` 4, `CodingPhpTest` 3) were run on both legs as their own invocation. All 11 pass on both legs,
with identical assertion counts (36,715 / 9,006 / 90,661).

## Tests whose result differs between legacy@7.2 and legacy@8.5

**None.** All 872 test results are identical on the two legs. The existing suite (831) cannot see any of the silent 8.0–8.5 changes.

The one non-passing test is the same on every leg and is **environmental**: `GetUrlLibTest::testResolveDNS` asserts live public DNS
answers (`ipv6.dolicloud.com` AAAA). The containers have no IPv6 DNS path. CI with a real network would pass it. The 3 skipped tests
are skipped by the test itself (`GetUrlLibTest` testGetDomainFromURL, testGetRootURLFromURL, testRemoveHtmlComment).

Harness facts that changed the raw results:
- Without a web server at `http://127.0.0.1`, 15 REST/SOAP/payment tests fail identically on both legs (curl error 7). The harness
  serves `htdocs` with the leg's own PHP built-in server, standing in for CI's Apache. All 15 then pass on both legs.
- With strict mode and `display_errors` on in that server, 5 SOAP tests error (DELTA-041). The strict lane now logs instead.

## Behavior differences between PHP 7.2 and PHP 8.5, awaiting a person's sign-off

The characterization tests pin each leg's own output (`golden/php7.2` vs `golden/php8.5`) and pass on both legs. Per Q1, **these
are not accepted by this run**. Each line needs a person's decision: keep the 8.5 behavior, or restore 7.2 parity at that site. Out of 104,204
compared cases, 334 differ. The full list is in `baseline/char-golden-diff-php72-vs-php85.diff`.

| # | Delta | What differs (7.2 → 8.5) | Where (measured through) | Cases | Compliance output? |
|---|---|---|---|---|---|
| 1 | DELTA-009 | Sales-journal CSV: account key with `&#039;` written `411L&#039;AT` → `411L'AT` (`html_entity_decode($k)` default flags) | `accountancy/journal/sellsjournal.php` block replay (**not** an HTTP export) | 2 | **yes** (accounting export) |
| 2 | DELTA-009 | `htmlspecialchars`/`htmlentities` default flags: `'` → `&#039;`; malformed UTF-8 `""` → U+FFFD text; decode of `&#039;`/`&#39;` | native calls on fixtures | 12 | at the 84 sites, per context |
| 3 | DELTA-002 | `GETPOST()==N` sites: absent/`''`/`'abc'`/`'1abc'` compare differently (32 sites inventoried) | site expressions with the real getter | 21 | no (UI and filters) |
| 4 | DELTA-002 | `getDolGlobalString()==N` sites (20 inventoried), e.g. `main.inc.php` `MAIN_OPTIMIZEFORTEXTBROWSER==1`, `opensurvey` `MAIN_START_WEEK==0` | site expressions | 12 | no |
| 5 | DELTA-002 / 040 | Mailing target filter "third parties": description label and **SQL filter** (`s.client=0` → `=1` for `'1 '`) | real `mailing_thirdparties::add_to_target()` | 8 | no (mailing target lists) |
| 6 | DELTA-002 | Comparison primitives (`''==0`, `in_array('',[0])`, `switch` arm, `is_numeric('1 ')`, `GETPOSTINT('1 ')`) | primitives | 17 | — |
| 7 | DELTA-039 | Module const declared int/float 0 stored as `''` → `'0'` in `llx_const` | real `DolibarrModules::insert_const()`; also seen in the seed-DB diff (`TICKET_*`, `MAIN_SECURITY_ENABLECAPTCHA_TICKET`) | 2 | no (config data) |
| 8 | DELTA-007 | Tie order of PDF columns with equal `rank` (from 5 columns up; stock `pdf_sponge` alone identical) | real `pdf_sponge::prepareArrayColumnField()` + fixtures | 12 | **yes** (invoice PDF layout, only with hook-added tied columns) |
| 9 | DELTA-007 | Webportal menu tie order (17 and 24 items; 6 and 16 identical) | `menuSortInv` statement | 2 | no |
| 10 | DELTA-007 | Native `asort/arsort/sort/ksort/krsort` tie and mixed-key order | native | 8 | — |
| 11 | DELTA-021 | EmailCollector `References` merge: double space from an empty token on 7.2 only | replay `emailcollector.class.php:2393-2398,2575-2580` | 3 | no |
| 12 | DELTA-021 | `modulebuilder/index.php:3322` with empty module: error raised on 7.2 only | replay | 2 | no |
| 13 | DELTA-021 | `str_contains/starts_with/ends_with(x,'')` false → true; `strpos(x,'')` warning+false → 0; `substr` past end false → `""` | runtime primitives | 28 | — |
| 14 | DELTA-022 | Raw `round()` of values within 1 ulp below .5: up → down (e.g. `round(898.6949999999999,2)` 898.7 → 898.69). **`price2num` MU/MT/MS: 0 of 100,088 differ** | property test | 203 | at raw `round()` sites (not via `price2num`) |
| 15 | DELTA-008 | Only `round(-0.0, n)`: `0.0` → `-0.0`. **`price()`/`price2num()`/exports identical** (premise of DELTA-008 refuted on 7.2.34) | real `price()`, `price2num()`, exports | 1 | no measured output |
| 16 | DELTA-004 | `calcul_price_total()` with qty `''`: zero totals + warning → `TypeError` | real `core/lib/price.lib.php` | 1 | possible (empty-form posts) |

**Measured as identical on both legs** (they need no decision): RULE-001/004/005/006/007/008/009/010/011/012/013/014 outputs, DELTA-018 `san_alpha`
(27 inputs), DELTA-019 CR-only and CRLF CSV import, DELTA-008 exports (WinFic, EBP) and number-to-words, the DELTA-009 flag inventory, and the
DELTA-021 real functions.

## Per-test table

`Result` = legacy@8.5, the oracle for code edits (brief Q1). Test ids are `<class>#<method>`, as `baseline_diff.py` reads them from JUnit.

| Test | Result | legacy@7.2 | Strict lane @8.5 | Suite |
|---|---|---|---|---|
| AccountancySystemTest#testAccountancySystemCreate | PASS | PASS | PASS | AllTests |
| AccountancySystemTest#testAccountancySystemFetch | PASS | PASS | PASS | AllTests |
| AccountingAccountTest#testAccountingAccountCreate | PASS | PASS | PASS | AllTests |
| AccountingAccountTest#testAccountingAccountDelete | PASS | PASS | PASS | AllTests |
| AccountingAccountTest#testAccountingAccountFetch | PASS | PASS | PASS | AllTests |
| AccountingAccountTest#testAccountingAccountUpdate | PASS | PASS | PASS | AllTests |
| AccountingAccountTest#testGetCurrentPeriodOfFiscalYear | PASS | PASS | PASS | AllTests |
| ActionCommTest#testActionCommCreate | PASS | PASS | PASS | AllTests |
| ActionCommTest#testActionCommDelete | PASS | PASS | PASS | AllTests |
| ActionCommTest#testActionCommFetch | PASS | PASS | PASS | AllTests |
| ActionCommTest#testActionCommGetTranslatedCompanyCreateLabel | PASS | PASS | PASS | AllTests |
| ActionCommTest#testActionCommUpdate | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentCreate | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentDelete | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentFetch | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentFetchLogin | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentMakeSubstitution | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentOther | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentResiliate | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentSetThirdPartyId | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentSetUserId | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentTypeCreate | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentTypeDelete | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentUpdate | PASS | PASS | PASS | AllTests |
| AdherentTest#testAdherentValidate | PASS | PASS | PASS | AllTests |
| AdminLibTest#testDolModuleBuilderSqlIdentifier | PASS | PASS | PASS | AllTests |
| AdminLibTest#testEnableModule | PASS | PASS | PASS | AllTests |
| AdminLibTest#testVersionCompare | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testChoiceFollowsTheParameterType | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testDescriptionWithoutTagIsUnchanged | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testMinAndMaxBecomeNumbers | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testPatternBecomesAConstraintAndLeavesTheText | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testPatternWithASemanticFlagIsDropped | PASS | PASS | PASS | AllTests |
| AiMcpApiBridgeTest#testUntranslatableTagsAreStrippedWithoutConstraint | PASS | PASS | PASS | AllTests |
| AssetModelTest#testAssetModelCreate | PASS | PASS | PASS | AllTests |
| AssetModelTest#testAssetModelDelete | PASS | PASS | PASS | AllTests |
| AssetModelTest#testAssetModelFetch | PASS | PASS | PASS | AllTests |
| AssetModelTest#testAssetModelUpdate | PASS | PASS | PASS | AllTests |
| BOMTest#testBOMCreate | PASS | PASS | PASS | AllTests |
| BOMTest#testBOMDelete | PASS | PASS | PASS | AllTests |
| BankAccountTest#testBankAccountCreate | PASS | PASS | PASS | AllTests |
| BankAccountTest#testBankAccountDelete | PASS | PASS | PASS | AllTests |
| BankAccountTest#testBankAccountFetch | PASS | PASS | PASS | AllTests |
| BankAccountTest#testBankAccountOther | PASS | PASS | PASS | AllTests |
| BankAccountTest#testCheckSwiftForAccount | PASS | PASS | PASS | AllTests |
| BlockedLogAndLNETest#testBlockedLogAndLNETest | PASS | PASS | PASS | AllTests |
| BlockedLogAndLNETest#testGetNextAutoIncrementId | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testBonPrelevementCreate | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testCreateRejectsInvalidSepaSequenceType | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testGenerateRejectsInvalidSepaSequenceType | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testGenerateWithSepaSchemaVersion8 | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testLoadBoardLateOrders | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testMixedOrderFourInvoices | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testOneCompanyTwoRibs | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testOneCompanyTwoRibsSpecificOnly | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testTwoCompaniesDefaultRib | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testTwoCompaniesDefaultRibFilteredToFirst | PASS | PASS | PASS | AllTests |
| BonPrelevementTest#testTwoCompaniesSimpleRib | PASS | PASS | PASS | AllTests |
| BuildDocTest#testCommandeBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testCommandeFournisseurBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testExpeditionBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testFactureBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testFactureFournisseurBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testFichinterBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testProjectBuild | PASS | PASS | PASS | AllTests |
| BuildDocTest#testPropalBuild | PASS | PASS | PASS | AllTests |
| CDavLibTest#testCdavLibConstruct | PASS | PASS | PASS | AllTests |
| CDavLibTest#testGetFullCalendarObjects | PASS | PASS | PASS | AllTests |
| CDavLibTest#testGetSqlCalEvents | PASS | PASS | PASS | AllTests |
| CDavLibTest#testToVCalendar | PASS | PASS | PASS | AllTests |
| CMailFileTest#testCMailFileHTMLWithImage | PASS | PASS | PASS | AllTests |
| CMailFileTest#testCMailFileStatic | PASS | PASS | PASS | AllTests |
| CMailFileTest#testCMailFileText | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieCreate | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieDelete | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieFetch | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieOther | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieProduct | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieStatic | PASS | PASS | PASS | AllTests |
| CategorieTest#testCategorieUpdate | PASS | PASS | PASS | AllTests |
| CharCsvLineEndingsTest#testDelta019ImportCsvLineEndings | PASS | PASS | not run | characterization |
| CharCsvLineEndingsTest#testDelta019XinputfileReadLoopReplay | PASS | PASS | not run | characterization |
| CharHtmlFlagsJournalTest#testDelta009DefaultFlagSiteInventory | PASS | PASS | not run | characterization |
| CharHtmlFlagsJournalTest#testDelta009NativeDefaultFlagsOnFixtures | PASS | PASS | not run | characterization |
| CharHtmlFlagsJournalTest#testDelta009SalesJournalCsvLinesReplay | PASS | PASS | not run | characterization |
| CharLocalizedInputTest#testRule009LocalizedAmountInput | PASS | PASS | not run | characterization |
| CharLooseCompareTest#testDelta002ComparisonPrimitives | PASS | PASS | not run | characterization |
| CharLooseCompareTest#testDelta002DolibarrModulesInsertConstValues | PASS | PASS | not run | characterization |
| CharLooseCompareTest#testDelta002GetDolGlobalStringSiteInventory | PASS | PASS | not run | characterization |
| CharLooseCompareTest#testDelta002GetpostSiteInventory | PASS | PASS | not run | characterization |
| CharLooseCompareTest#testDelta002MailingThirdpartiesRealPath | PASS | PASS | not run | characterization |
| CharNegativeZeroTest#testDelta008AccountancyExportWinficLine | PASS | PASS | not run | characterization |
| CharNegativeZeroTest#testDelta008NumberFormatSiblings | PASS | PASS | not run | characterization |
| CharNegativeZeroTest#testDelta008PriceAndPrice2num | PASS | PASS | not run | characterization |
| CharPrice2numPropertyTest#testDelta022HardListReadable | PASS | PASS | not run | characterization |
| CharPrice2numPropertyTest#testDelta022Price2numProperty100k | PASS | PASS | not run | characterization |
| CharPriceLibRulesTest#testRule002Rule003LineTotalsHtTtc | PASS | PASS | not run | characterization |
| CharPriceLibRulesTest#testRule005Rule008Rule010Rule013Options | PASS | PASS | not run | characterization |
| CharPriceLibRulesTest#testRule007NprVat | PASS | PASS | not run | characterization |
| CharPriceLibRulesTest#testRule012LocalTaxSourceAndRule006Types | PASS | PASS | not run | characterization |
| CharPriceRoundingTest#testRule001Price2numRoundingModesEnUS | PASS | PASS | not run | characterization |
| CharPriceRoundingTest#testRule001Price2numSpecExamplesAndCurrencyModes | PASS | PASS | not run | characterization |
| CharPriceRoundingTest#testRule004Rule011Rule014PriceDisplay | PASS | PASS | not run | characterization |
| CharSanAlphaTest#testDelta018GetpostSanAlpha | PASS | PASS | not run | characterization |
| CharSortTiesTest#testDelta007NativeSortsPriceListWithDuplicates | PASS | PASS | not run | characterization |
| CharSortTiesTest#testDelta007PdfColumnSortTiedRanks | PASS | PASS | not run | characterization |
| CharSortTiesTest#testDelta007WebportalMenuSortInvTiedRanks | PASS | PASS | not run | characterization |
| CharStrContainsTest#testDelta021EmptyNeedleSiteReplays | PASS | PASS | not run | characterization |
| CharStrContainsTest#testDelta021PrimitivesAsSeenAtRuntime | PASS | PASS | not run | characterization |
| CharStrContainsTest#testDelta021RealFunctions | PASS | PASS | not run | characterization |
| ChargeSocialesTest#testChargeSocialesCreate | PASS | PASS | PASS | characterization |
| ChargeSocialesTest#testChargeSocialesDelete | PASS | PASS | PASS | characterization |
| ChargeSocialesTest#testChargeSocialesFetch | PASS | PASS | PASS | characterization |
| ChargeSocialesTest#testChargeSocialesOther | PASS | PASS | PASS | characterization |
| ChargeSocialesTest#testChargeSocialesValid | PASS | PASS | PASS | characterization |
| CodingPhpTest#testPHP | PASS | PASS | not run | source scan |
| CodingPhpTest#testRemovePhpComments | PASS | PASS | not run | source scan |
| CodingPhpTest#testVerifyNoActiveVardump | PASS | PASS | not run | source scan |
| CodingSqlTest#testEscape | PASS | PASS | not run | source scan |
| CodingSqlTest#testEscapeForLike | PASS | PASS | not run | source scan |
| CodingSqlTest#testInitData | PASS | PASS | not run | source scan |
| CodingSqlTest#testSql | PASS | PASS | not run | source scan |
| CommandeFournisseurTest#testCommandeFournisseurApprove | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurCancel | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurCreate | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurDelete | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurFetch | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurOther | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testCommandeFournisseurValid | PASS | PASS | PASS | AllTests |
| CommandeFournisseurTest#testSupplierOrderLineInsertMulticurrencySubpriceTtc | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeAddLine | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeCancel | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeCreate | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeDelete | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeDeleteLine | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeFetch | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeOther | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeUpdate | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeUpdateLine | PASS | PASS | PASS | AllTests |
| CommandeTest#testCommandeValid | PASS | PASS | PASS | AllTests |
| CommentTest#testCommentCreate | PASS | PASS | PASS | AllTests |
| CommentTest#testCommentDelete | PASS | PASS | PASS | AllTests |
| CommentTest#testCommentFetch | PASS | PASS | PASS | AllTests |
| CommentTest#testCommentFetchAllFor | PASS | PASS | PASS | AllTests |
| CommentTest#testCommentUpdate | PASS | PASS | PASS | AllTests |
| CommonInvoiceTest#testCalculateDateLimReglement | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testCrudCommonTriggerCodesFallBackToClassName | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testCrudCommonTriggerCodesUseTriggerPrefix | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testFetchProject | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testFetchThirdParty | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testFetchUser | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testFieldEditRulesOnCoreChildClasses | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testFieldPropertyName | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testGetRightsForUserWhenModuleIsSet | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldBlockedByObjectStateWithVariousStates | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEditAllowedWithVariousConfigurations with data set "field_disabled" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEditAllowedWithVariousConfigurations with data set "field_enabled_default" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEditAllowedWithVariousConfigurations with data set "field_enabled_explicit" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEditAllowedWithVariousConfigurations with data set "field_not_defined" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEditAllowedWithVariousConfigurations with data set "field_noteditable" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsFieldEnabledWithExpression | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testIsInt | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testOnFieldValueChangedCalledForVariousFieldTypes | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValueBlocksRecursiveSideEffectLoop | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValueDoesNotCorruptUnrelatedProperties | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "alreadypaid_to_totalpaid" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "project_to_projet" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "projet_to_project" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "status_to_statut_draft" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "status_to_statut_validated" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "statut_to_status_canceled" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "statut_to_status_draft" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "statut_to_status_validated" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesAllDeprecatedPropertyMappings with data set "totalpaid_to_alreadypaid" | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValuePropagatesDeprecatedStatutAlias | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValueTriggersOnFieldValueChangedHook | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testSetFieldValueWithChildClassDeprecatedProperties | PASS | PASS | PASS | AllTests |
| CommonObjectTest#testShowOutputFieldAndValidateFieldWithDoublePrecision | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testCompanyBankAccountCreate | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testCompanyBankAccountFetch | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testCompanyBankAccountOther | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testCompanyBankAccountSetAsDefault | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testCompanyBankAccountUpdate | PASS | PASS | PASS | AllTests |
| CompanyBankAccountTest#testSepaMandateForcedOutputDirectory | PASS | PASS | PASS | AllTests |
| CompanyLibTest#testNameCurrency | PASS | PASS | PASS | AllTests |
| ContactTest#testContactCreate | PASS | PASS | PASS | AllTests |
| ContactTest#testContactDelete | PASS | PASS | PASS | AllTests |
| ContactTest#testContactFetch | PASS | PASS | PASS | AllTests |
| ContactTest#testContactGetFullAddress | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMerge | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeDeduplicatesElementContact | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeDeduplicatesPolymorphicRefs | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeDeduplicatesSocieteContacts | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeDoesNotWipeRoles | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeKeepsInternalElementContact | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeMovesActioncommResources | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeMovesFiles | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeMovesUserLink | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeRefusesToHideDataIntoPrivate | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeRefusesUnloadedTarget | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeRejectsInvalidInput | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeRemapsChildren | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeRemovesSelfLink | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeThirdPartyOfTheTarget | PASS | PASS | PASS | AllTests |
| ContactTest#testContactMergeUnionOfCategories | PASS | PASS | PASS | AllTests |
| ContactTest#testContactOther | PASS | PASS | PASS | AllTests |
| ContactTest#testContactUpdate | PASS | PASS | PASS | AllTests |
| ContratTest#testContratCreate | PASS | PASS | PASS | AllTests |
| ContratTest#testContratDelete | PASS | PASS | PASS | AllTests |
| ContratTest#testContratFetch | PASS | PASS | PASS | AllTests |
| ContratTest#testContratOther | PASS | PASS | PASS | AllTests |
| ContratTest#testContratUpdate | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testAlphaToDigits | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testCheckDigitsIgnoreLeadingZeros | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testCheckDigitsIso11649Example | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testCreditorRefGenerate | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testCreditorRefIsValid | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testDetectScheme | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testEveryReferenceFitsColumn | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testFormatAndStrip | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testGreekDiasReference | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testGreekExtractDiasCode | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testGreekReferenceIsAlways25Chars | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testGreekReferenceNeedsDiasCode | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testGreekReferencesAreDistinct | PASS | PASS | PASS | AllTests |
| CreditorRefLibTest#testSchemeForCountry | PASS | PASS | PASS | AllTests |
| CronjobTest#testCronjobCreate | PASS | PASS | PASS | AllTests |
| CronjobTest#testCronjobDelete | PASS | PASS | PASS | AllTests |
| CronjobTest#testCronjobFetch | PASS | PASS | PASS | AllTests |
| CronjobTest#testCronjobUpdate | PASS | PASS | PASS | AllTests |
| DAVLibTest#testCdavConstants | PASS | PASS | PASS | AllTests |
| DAVLibTest#testCdavContactTag | PASS | PASS | PASS | AllTests |
| DAVLibTest#testCdavUriKeyGeneration | PASS | PASS | PASS | AllTests |
| DAVLibTest#testDavAdminPrepareHead | PASS | PASS | PASS | AllTests |
| DAVLibTest#testDavAdminPrepareHeadStructure | PASS | PASS | PASS | AllTests |
| DateLibTest#testConvertSecondToTime | PASS | PASS | PASS | AllTests |
| DateLibTest#testConvertTime2Seconds | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolGetFirstDayWeek | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolGetFirstHour | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolPrintDate | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolSqlDateFilter | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolStringToTime | PASS | PASS | PASS | AllTests |
| DateLibTest#testDolTimePlusDuree | PASS | PASS | PASS | AllTests |
| DateLibTest#testGetFirstDayOfEachWeek | PASS | PASS | PASS | AllTests |
| DateLibTest#testGetLastDayOfEachWeek | PASS | PASS | PASS | AllTests |
| DateLibTest#testNumBetweenDay | PASS | PASS | PASS | AllTests |
| DateLibTest#testNumOpenDay | PASS | PASS | PASS | AllTests |
| DateLibTest#testNumPublicHoliday | PASS | PASS | PASS | AllTests |
| DiscountTest#testDiscountCreate | PASS | PASS | PASS | AllTests |
| DiscountTest#testDiscountDelete | PASS | PASS | PASS | AllTests |
| DiscountTest#testDiscountFetch | PASS | PASS | PASS | AllTests |
| DiscountTest#testDiscountScenarioSetRemise | PASS | PASS | PASS | AllTests |
| DiscountTest#testDiscountSplitScenarioConfirmSplit | PASS | PASS | PASS | AllTests |
| DoliDBTest#testDDLCreateTable | PASS | PASS | PASS | AllTests |
| DoliDBTest#testDDLUpdateField | PASS | PASS | PASS | AllTests |
| DolresourceTest#testDolresourceCreate | PASS | PASS | PASS | AllTests |
| DolresourceTest#testDolresourceDelete | PASS | PASS | PASS | AllTests |
| DolresourceTest#testDolresourceFetch | PASS | PASS | PASS | AllTests |
| DolresourceTest#testDolresourceUpdate | PASS | PASS | PASS | AllTests |
| DonTest#testDonCancel | PASS | PASS | PASS | AllTests |
| DonTest#testDonCreate | PASS | PASS | PASS | AllTests |
| DonTest#testDonDelete | PASS | PASS | PASS | AllTests |
| DonTest#testDonFetch | PASS | PASS | PASS | AllTests |
| DonTest#testDonUpdate | PASS | PASS | PASS | AllTests |
| DonTest#testDonValidateAndPay | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testDisabledLoggerDoesNotWrite | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testFailedLoggerDoesNotReturnStaleId | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testLegacyLoggerCallStillTruncatesPayloads | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testLoggerAllowsMetadataWithoutEvent | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testLoggerPreservesLinkedPayloadAndAuditMetadata | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testMessageIdLineageIsUnique | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testQuotedMessagesBuildTechnicalTimeline | PASS | PASS | PASS | AllTests |
| EmailCleanerTest#testUtf8TextBeforeQuotedMessage | PASS | PASS | PASS | AllTests |
| EmailCollectorTest#testEmailCollectorCollect | PASS | PASS | PASS | AllTests |
| EmailCollectorTest#testEmailCollectorCreate | PASS | PASS | PASS | AllTests |
| EmailCollectorTest#testEmailCollectorDelete | PASS | PASS | PASS | AllTests |
| EmailCollectorTest#testEmailCollectorExtractBodyKeepsUtf8 | PASS | PASS | PASS | AllTests |
| EmailCollectorTest#testEmailCollectorFetch | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testEmptySignatureIsPoor | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testGibberishShortSignatureIsPoor | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testImageOnlySignatureScoresPoor | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testMaxImageThresholdIsConfigurable | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testMissingImageAltRaisesWarning | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testNonAbsoluteImageUrlIsError | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testPlainTextSignatureScoresExcellent | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testResultAlwaysCarriesAllCheckCodes | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testScoreIsClampedToRange | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testScriptTagIsHeavilyPenalised | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testShortGenuineSignatureIsAcceptable | PASS | PASS | PASS | AllTests |
| EmailSignatureLibTest#testSingleWordSignatureIsPoor | PASS | PASS | PASS | AllTests |
| EntrepotTest#testEntrepotCreate | PASS | PASS | PASS | AllTests |
| EntrepotTest#testEntrepotDelete | PASS | PASS | PASS | AllTests |
| EntrepotTest#testEntrepotFetch | PASS | PASS | PASS | AllTests |
| EntrepotTest#testEntrepotOther | PASS | PASS | PASS | AllTests |
| EntrepotTest#testEntrepotUpdate | PASS | PASS | PASS | AllTests |
| ExpeditionDispatchTest#testRejectAllocationsOutsideTheirSourceGroup | PASS | PASS | PASS | AllTests |
| ExpeditionDispatchTest#testRejectUnavailableStandaloneDispatch | PASS | PASS | PASS | AllTests |
| ExpeditionDispatchTest#testResolveAllocationsWithinTheirSourceGroup | PASS | PASS | PASS | AllTests |
| ExpeditionLineFetchTest#testFetchLinesFreeRestoresWarehouseAndOriginType | PASS | PASS | PASS | AllTests |
| ExpeditionLineFetchTest#testFetchRestoresLineRelationships | PASS | PASS | PASS | AllTests |
| ExpeditionLineFetchTest#testUpdateFreeLinePreservesProductAndHandlesWarehouse | PASS | PASS | PASS | AllTests |
| ExpeditionLineFetchTest#testUpdateFreeLineStopsOnFetchFailure | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionCreate | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionDelete | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionFetch | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionReOpen | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionSetClosed | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionSetDraft | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionUpdate | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testExpeditionValid | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentAcceptsMissingWarehouse | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentAllowsMissingWarehouseWhenConfigured | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentChecksStockOnlyForProductLines | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentChecksStockWhenUpdatingLine | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentDecreasesStockOnClose | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentDecreasesStockOnValidation | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentLineStoresWarehouse | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentRejectsBatchProduct | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentSupportsServicesWithStock | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentSupportsServicesWithoutStock | PASS | PASS | PASS | AllTests |
| ExpeditionTest#testStandaloneShipmentWithoutWarehouseMovesNoStock | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportApprove | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportCancel | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportCreate | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportDelete | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportFetch | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportLineFetch | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportOther | PASS | PASS | PASS | AllTests |
| ExpenseReportTest#testExpenseReportValid | PASS | PASS | PASS | AllTests |
| ExportTest#testExportCsvUtf | PASS | PASS | PASS | AllTests |
| ExportTest#testExportDatasetSqlScopingForRestrictedUser | PASS | PASS | PASS | AllTests |
| ExportTest#testExportModulesDatasets | PASS | PASS | PASS | AllTests |
| ExportTest#testExportOther | PASS | PASS | PASS | AllTests |
| ExportTest#testExportPersonalizedExport | PASS | PASS | PASS | AllTests |
| ExportTest#testExportPersonalizedWithFilter | PASS | PASS | PASS | AllTests |
| ExtraFieldsTest#testShowInputFieldFiltersADependentListOnTheSavedParentValue | PASS | PASS | PASS | AllTests |
| ExtraFieldsTest#testShowInputFieldKeepsAllValuesOfADependentListByDefault | PASS | PASS | PASS | AllTests |
| ExtraFieldsTest#testShowInputFieldKeepsAllValuesWhenParentValueIsEmpty | PASS | PASS | PASS | AllTests |
| ExtraFieldsTest#testShowInputFieldKeepsTheSelectedValueNotMatchingTheParentValue | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurCreate | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurDelete | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurFetch | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurOther | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurRecGetNextDate | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurUpdate | PASS | PASS | PASS | AllTests |
| FactureFournisseurTest#testFactureFournisseurValid | PASS | PASS | PASS | AllTests |
| FactureRecTest#testFactureRecCreate | PASS | PASS | PASS | AllTests |
| FactureRecTest#testFactureRecFetch | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureAddLine | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureCreate | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureDelete | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureDeleteLine | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureFetch | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureOther | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureUpdate | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureUpdateLine | PASS | PASS | PASS | AllTests |
| FactureTest#testFactureValid | PASS | PASS | PASS | AllTests |
| FactureTestRounding#testFactureAddLine1 | PASS | PASS | PASS | AllTests |
| FactureTestRounding#testFactureAddLine2 | PASS | PASS | PASS | AllTests |
| FactureTestRounding#testFactureAddLine3 | PASS | PASS | PASS | AllTests |
| FactureTestRounding#testFactureRoundingCreate1 | PASS | PASS | PASS | AllTests |
| FactureTestRounding#testFactureRoundingCreate2 | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterCreate | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterDelete | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterFetch | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterOther | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterUpdate | PASS | PASS | PASS | AllTests |
| FichinterTest#testFichinterValid | PASS | PASS | PASS | AllTests |
| FilesLibMoveDirTest#testRenameDirectoryDepthOfTwo | PASS | PASS | PASS | AllTests |
| FilesLibMoveDirTest#testRenameEmptyDirToExistingEmptyDir | PASS | PASS | PASS | AllTests |
| FilesLibMoveDirTest#testRenameEmptyDirToNonEmptyDir | PASS | PASS | PASS | AllTests |
| FilesLibMoveDirTest#testRenameNonEmptyDirToEmptyDir | PASS | PASS | PASS | AllTests |
| FilesLibMoveDirTest#testRenameNonEmptyDirToNonEmptyDir | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolBasename | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolCheckSecureAccessDocument | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolCompressUnCompress | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolConvertFile | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolCopyMoveDelete | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolCountNbOfLine | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolDeleteDir | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolDirMove | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolIsFileDir | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolMimeType | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolMoveUploadedFileReturnsATranslationKeyOnVirus | PASS | PASS | PASS | AllTests |
| FilesLibTest#testDolOther | PASS | PASS | PASS | AllTests |
| FormAdminTest#testSelectPaperFormat | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetEMailTemplateFindsTemplatesForNotificationObjectTypes | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetFormDispatchesToFreetagRenderersWhenConstantIsOn | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetHtmlForCcNewRendersFreetagSelect2 | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetHtmlForToNewRendersFreetagSelect2 | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetHtmlForToOldHasNoFreetagScript | PASS | PASS | PASS | AllTests |
| FormMailTest#testGetHtmlForWithCccNewRendersFreetagSelect2 | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaReusesAllCachedTypes | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaSellerNotSubjectToVat | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaSharedNonRecoverableSelection | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaSharedRates | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all--1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all--1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all-0-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all-0-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all-1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "all-1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default--1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default--1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default-0-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default-0-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default-1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "default-1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases--1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases--1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases-0-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases-0-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases-1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "purchases-1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales--1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales--1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales-0-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales-0-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales-1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "sales-1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero--1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero--1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero-0-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero-0-1" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero-1-0" | PASS | PASS | PASS | AllTests |
| FormTest#testLoadTvaTypes with data set "string-zero-1-1" | PASS | PASS | PASS | AllTests |
| FormTest#testProductOptionUsesFullEscapedTextForSearch | PASS | PASS | PASS | AllTests |
| FormTest#testSelectContactAjaxMultiplePagination | PASS | PASS | PASS | AllTests |
| FormTest#testSelectContactMultipleSearchToSelect | PASS | PASS | PASS | AllTests |
| FormTest#testSelectContactSingleSearchToSelectUsesSelect2Pagination | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersAjaxMorefilterForwarded | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersAjaxMultiplePagination | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersFilterKey | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersLimit | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersLimitOffset | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersMultipleSearchToSelect | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersSingleSearchToSelectPreselectedOption | PASS | PASS | PASS | AllTests |
| FormTest#testSelectDolusersSingleSearchToSelectUsesSelect2Pagination | PASS | PASS | PASS | AllTests |
| FormTest#testSelectProduitsList | PASS | PASS | PASS | AllTests |
| FormTest#testSelectcontactsLimitOffset | PASS | PASS | PASS | AllTests |
| FormTest#testUserComboMorefilterAllowlist | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testGetStringBetween | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testIsIP | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testIsValidMailDomain | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testIsValidUrl | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testJsUnEscape | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testNumeroSemaine | PASS | PASS | PASS | AllTests |
| Functions2LibTest#testRemoveEmoji | PASS | PASS | PASS | AllTests |
| FunctionsBELibTest#testBuildEPCQrCodeStringUsesStructuredCommunication | PASS | PASS | PASS | AllTests |
| FunctionsBELibTest#testdolBECalculateStructuredCommunication | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testColorIsLight | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolAsciiCheck | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolBuildPath | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolCheckFilters | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolClone | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolCloneInArray | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolConcat | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolEscapeHtmlTag | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolEscapeJs | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolExplodeIntoArray | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolExplodeKeepIfQuotes | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolForgeExplodeAnd | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolForgeSQLCriteriaCallback | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolFormatAddress | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolGetDate | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolGetFirstLastname | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolGetFirstLineOfText | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolGetThemeFilePath | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolHtmlCleanLastBr | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolHtmlEntitiesBr | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolMkTime | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolNbOfLinesBis | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolNl2Br | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolNow | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolPrice2Num | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolPrintDate | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolPrintPhone | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolPrintSize | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolSanitizePathName | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolStringIsGoodIso | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolStringNoSpecial | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolStringNohtmltag | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolStrlenDolSubstr | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolTextIsHtml | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolTrunc | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolUnaccent | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testDolUtf8Check | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testFetchObjectByElement | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testFetchObjectByElementNeverInstantiatesInternalClass | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetBrowserInfo | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetDefaultLocalTax | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetDefaultTva | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetDefaultTvaForBuyerState | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetElementProperties | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetElementPropertiesDirOutput | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetExdir | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetExdirForObject | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetLanguageCodeFromCountryCode | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetLocalTaxByThird | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testGetUserRemoteIP | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testImgPicto | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testIsModEnabled | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testIsValidEmail | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testIsValidMXRecord | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testJsonOrUnserialize | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testMakeSubstitutions | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testNaturalSearch | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testNum2Alpha | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testPictoFromLangcode | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testPrice | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testRoundUpToNextMultiple | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testUtf8Check | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testUtf8Valid | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testVatrate | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testVerifCond | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testVerifCondFastPath | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testVerifCondOnMethods | PASS | PASS | PASS | AllTests |
| FunctionsLibTest#testYn | PASS | PASS | PASS | AllTests |
| GetUrlLibTest#testGetDomainFromURL | SKIP | SKIP | SKIP | AllTests |
| GetUrlLibTest#testGetRootURLFromURL | SKIP | SKIP | SKIP | AllTests |
| GetUrlLibTest#testGetURLContent | PASS | PASS | PASS | AllTests |
| GetUrlLibTest#testGetURLContentHostParsing | PASS | PASS | PASS | AllTests |
| GetUrlLibTest#testRemoveCredentialHeaders | PASS | PASS | PASS | AllTests |
| GetUrlLibTest#testRemoveHtmlComment | SKIP | SKIP | SKIP | AllTests |
| GetUrlLibTest#testResolveDNS | FAIL | FAIL | FAIL | AllTests |
| HolidayTest#testHolidayCreate | PASS | PASS | PASS | AllTests |
| HolidayTest#testHolidayDelete | PASS | PASS | PASS | AllTests |
| HolidayTest#testHolidayFetch | PASS | PASS | PASS | AllTests |
| HolidayTest#testHolidayOther | PASS | PASS | PASS | AllTests |
| HolidayTest#testHolidayUpdate | PASS | PASS | PASS | AllTests |
| HolidayTest#testUpdateBalance | PASS | PASS | PASS | AllTests |
| HolidayTest#testVerifDateHolidayCP | PASS | PASS | PASS | AllTests |
| ImagesLibTest#testDolImageResizeOrCrop | PASS | PASS | PASS | AllTests |
| ImagesLibTest#testgetImageSize | PASS | PASS | PASS | AllTests |
| ImportTest#testImportSample1 | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryCreate | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryDelete | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryFetch | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryOther | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventorySetCanceled | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventorySetDraft | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventorySetRecorded | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryUpdate | PASS | PASS | PASS | AllTests |
| InventoryTest#testInventoryValidate | PASS | PASS | PASS | AllTests |
| JsonLibTest#testJsonEncode | PASS | PASS | PASS | AllTests |
| KnowledgeRecordTest#testKnowledgeRecordCreate | PASS | PASS | PASS | AllTests |
| KnowledgeRecordTest#testKnowledgeRecordDelete | PASS | PASS | PASS | AllTests |
| KnowledgeRecordTest#testKnowledgeRecordFetch | PASS | PASS | PASS | AllTests |
| KnowledgeRecordTest#testKnowledgeRecordUpdate | PASS | PASS | PASS | AllTests |
| LangTest#testLang | PASS | PASS | not run | source scan |
| LangTest#testTrans | PASS | PASS | not run | source scan |
| LangTest#testTransWithHTMLInParam | PASS | PASS | not run | source scan |
| LangTest#testTransWithPercent | PASS | PASS | not run | source scan |
| LesscTest#testLessc | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkCount | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkCreate | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkCreateWithoutUrl | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkDelete | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkFetch | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkFetchAll | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkFetchWithoutParameters | PASS | PASS | PASS | AllTests |
| LinkTest#testLinkUpdate | PASS | PASS | PASS | AllTests |
| LoadBoardTest#testLoadBoards | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanCalcMonthlyPaymentWithGracePeriod | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanScheduleCalcMonthlyPayments | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanScheduleCreate | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanScheduleDelete | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanScheduleFetch | PASS | PASS | PASS | AllTests |
| LoanScheduleTest#testLoanScheduleUpdate | PASS | PASS | PASS | AllTests |
| LoanTest#testLoanCreate | PASS | PASS | PASS | AllTests |
| LoanTest#testLoanDelete | PASS | PASS | PASS | AllTests |
| LoanTest#testLoanFetch | PASS | PASS | PASS | AllTests |
| LoanTest#testLoanOther | PASS | PASS | PASS | AllTests |
| LocaltaxTest#testLocaltaxCreate | PASS | PASS | PASS | AllTests |
| LocaltaxTest#testLocaltaxDelete | PASS | PASS | PASS | AllTests |
| LocaltaxTest#testLocaltaxFetch | PASS | PASS | PASS | AllTests |
| LocaltaxTest#testLocaltaxUpdate | PASS | PASS | PASS | AllTests |
| MarginsLibTest#testGetMarginInfos | PASS | PASS | PASS | AllTests |
| MemoTest#testMemoCreate | PASS | PASS | PASS | AllTests |
| MemoTest#testMemoDelete | PASS | PASS | PASS | AllTests |
| MemoTest#testMemoFetch | PASS | PASS | PASS | AllTests |
| MemoTest#testMemoUpdate | PASS | PASS | PASS | AllTests |
| MoTest#testMoCancel | PASS | PASS | PASS | AllTests |
| MoTest#testMoCreate | PASS | PASS | PASS | AllTests |
| MoTest#testMoDelete | PASS | PASS | PASS | AllTests |
| MoTest#testMoDeleteRemovesCategoryLinks | PASS | PASS | PASS | AllTests |
| MoTest#testMoFetch | PASS | PASS | PASS | AllTests |
| MoTest#testMoReopen | PASS | PASS | PASS | AllTests |
| MoTest#testMoUpdate | PASS | PASS | PASS | AllTests |
| MoTest#testMoValidate | PASS | PASS | PASS | AllTests |
| ModulesTest#testModulesInit | PASS | PASS | PASS | AllTests |
| MouvementStockTest#testCalculateBalanceForProductBefore | PASS | PASS | PASS | AllTests |
| MouvementStockTest#testMouvementCheck | PASS | PASS | PASS | AllTests |
| MouvementStockTest#testMouvementCreate | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyAddRate | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyCreate | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyDelete | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyFetch | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyStaticHelpers | PASS | PASS | PASS | AllTests |
| MultiCurrencyTest#testMultiCurrencyUpdate | PASS | PASS | PASS | AllTests |
| NumberingModulesTest#testFactureMercure | PASS | PASS | PASS | AllTests |
| NumberingModulesTest#testShipmentSafor | PASS | PASS | PASS | AllTests |
| OpensurveysondageTest#testOpensurveysondageCreate | PASS | PASS | PASS | AllTests |
| OpensurveysondageTest#testOpensurveysondageDelete | PASS | PASS | PASS | AllTests |
| OpensurveysondageTest#testOpensurveysondageFetch | PASS | PASS | PASS | AllTests |
| OpensurveysondageTest#testOpensurveysondageUpdate | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementAddToBank | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementCreate | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementDelete | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementFetch | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementInvoiceSommePaiement | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementPrepareInvoice | PASS | PASS | PASS | AllTests |
| PaiementTest#testPaiementUpdateDateAndNum | PASS | PASS | PASS | AllTests |
| PaymentDonationTest#testPaymentDonationCreate | PASS | PASS | PASS | AllTests |
| PaymentDonationTest#testPaymentDonationDelete | PASS | PASS | PASS | AllTests |
| PaymentDonationTest#testPaymentDonationFetch | PASS | PASS | PASS | AllTests |
| PaymentDonationTest#testPaymentDonationUpdate | PASS | PASS | PASS | AllTests |
| PaymentLoanTest#testPaymentLoanCreate | PASS | PASS | PASS | AllTests |
| PaymentLoanTest#testPaymentLoanDelete | PASS | PASS | PASS | AllTests |
| PaymentLoanTest#testPaymentLoanFetch | PASS | PASS | PASS | AllTests |
| PaymentLoanTest#testPaymentLoanUpdate | PASS | PASS | PASS | AllTests |
| PaymentSalaryTest#testPaymentSalaryCreate | PASS | PASS | PASS | AllTests |
| PaymentSalaryTest#testPaymentSalaryDelete | PASS | PASS | PASS | AllTests |
| PaymentSalaryTest#testPaymentSalaryFetch | PASS | PASS | PASS | AllTests |
| PaymentSalaryTest#testPaymentSalaryUpdate | PASS | PASS | PASS | AllTests |
| PaymentVATTest#testPaymentVATCreate | PASS | PASS | PASS | AllTests |
| PaymentVATTest#testPaymentVATDelete | PASS | PASS | PASS | AllTests |
| PaymentVATTest#testPaymentVATFetch | PASS | PASS | PASS | AllTests |
| PaymentVATTest#testPaymentVATUpdate | PASS | PASS | PASS | AllTests |
| PaypalTest#testPaypalOk | PASS | PASS | PASS | AllTests |
| PdfDocTest#testPdfDocGetLineDesc | PASS | PASS | PASS | AllTests |
| PdfDocTest#testPdfGetHeightForLogo | PASS | PASS | PASS | AllTests |
| PgsqlTest#testConvertSQLFromMysql | PASS | PASS | PASS | AllTests |
| PricesTest#testCalculPriceTotal | PASS | PASS | PASS | AllTests |
| PricesTest#testUpdatePrice | PASS | PASS | PASS | AllTests |
| ProductTest#testLoadStatsWithoutRightToSeeAllThirdparties | PASS | PASS | PASS | AllTests |
| ProductTest#testProductCreate | PASS | PASS | PASS | AllTests |
| ProductTest#testProductDelete | PASS | PASS | PASS | AllTests |
| ProductTest#testProductFetch | PASS | PASS | PASS | AllTests |
| ProductTest#testProductOther | PASS | PASS | PASS | AllTests |
| ProductTest#testProductUpdate | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsProfIdWithoutDot | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsProfIdWithoutSpace | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidLuhn | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidSiren | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidSiret | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidTinForBE | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidTinForDZ | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidTinForES | PASS | PASS | PASS | AllTests |
| ProfidLibTest#testIsValidTinForPT | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectCreate | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectDelete | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectFetch | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectOther | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectStatsOpportunityPartition | PASS | PASS | PASS | AllTests |
| ProjectTest#testProjectValid | PASS | PASS | PASS | AllTests |
| ProjectTest#testTaskCreate | PASS | PASS | PASS | AllTests |
| ProjectTest#testTaskFetch | PASS | PASS | PASS | AllTests |
| ProjectTest#testTaskOther | PASS | PASS | PASS | AllTests |
| PropalCommandeFactureWorkflowTest#testWorkflowCreateAndValidatePropal | PASS | PASS | PASS | AllTests |
| PropalCommandeFactureWorkflowTest#testWorkflowCreateInvoiceFromOrder | PASS | PASS | PASS | AllTests |
| PropalCommandeFactureWorkflowTest#testWorkflowCreateOrderFromPropal | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalAddLine | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalCreate | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalDelete | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalDeleteLine | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalFetch | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalOther | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalUpdate | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalUpdateLine | PASS | PASS | PASS | AllTests |
| PropalTest#testPropalValid | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionCreate | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionDelete | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionFetch | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionReOpen | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionSetClosed | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionSetDraft | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionUpdate | PASS | PASS | PASS | AllTests |
| ReceptionTest#testReceptionValid | PASS | PASS | PASS | AllTests |
| RemiseChequeTest#testRemiseChequeCreate | PASS | PASS | PASS | AllTests |
| RemiseChequeTest#testRemiseChequeDelete | PASS | PASS | PASS | AllTests |
| RemiseChequeTest#testRemiseChequeFetch | PASS | PASS | PASS | AllTests |
| RemiseChequeTest#testRemiseChequePrepareCheckPayment | PASS | PASS | PASS | AllTests |
| RemiseChequeTest#testRemiseChequeValidate | PASS | PASS | PASS | AllTests |
| RepositoryTest#testJqueryOnce | PASS | PASS | PASS | AllTests |
| RepositoryTest#testRepository | PASS | PASS | PASS | AllTests |
| RestAPIBankAccountsTest#testRestBankAccountReconcile | PASS | PASS | PASS | AllTests |
| RestAPIBankAccountsTest#testRestBankAccountReconcileCategory | PASS | PASS | PASS | AllTests |
| RestAPIBankAccountsTest#testRestBankAccountReconcileOtherAccount | PASS | PASS | PASS | AllTests |
| RestAPIBankAccountsTest#testRestBankAccountReconcileOtherStatement | PASS | PASS | PASS | AllTests |
| RestAPIContactTest#testRestCreateContact | PASS | PASS | PASS | AllTests |
| RestAPIContactTest#testRestGetContact | PASS | PASS | PASS | AllTests |
| RestAPIContactTest#testRestUpdateContact | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobCreate | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobDelete | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobGet | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobGetNotFound | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobList | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobRun | PASS | PASS | PASS | AllTests |
| RestAPICronJobTest#testRestCronJobUpdate | PASS | PASS | PASS | AllTests |
| RestAPIDocumentTest#testPushDocument | PASS | PASS | PASS | AllTests |
| RestAPIMoTest#testRestMoCreate | PASS | PASS | PASS | AllTests |
| RestAPIMoTest#testRestMoList | PASS | PASS | PASS | AllTests |
| RestAPIMoTest#testRestMoProduceAndConsume | PASS | PASS | PASS | AllTests |
| RestAPIUserTest#testRestCreateUser | PASS | PASS | PASS | AllTests |
| RestAPIUserTest#testRestGetUser | PASS | PASS | PASS | AllTests |
| SalaryTest#testSalaryCreate | PASS | PASS | PASS | AllTests |
| SalaryTest#testSalaryDelete | PASS | PASS | PASS | AllTests |
| SalaryTest#testSalaryFetch | PASS | PASS | PASS | AllTests |
| SalaryTest#testSalaryUpdate | PASS | PASS | PASS | AllTests |
| ScriptsTest#testBank | PASS | PASS | PASS | AllTests |
| ScriptsTest#testCompany | PASS | PASS | PASS | AllTests |
| ScriptsTest#testContracts | PASS | PASS | PASS | AllTests |
| ScriptsTest#testInvoices | PASS | PASS | PASS | AllTests |
| SecurityGETPOSTTest#testGETPOST | PASS | PASS | PASS | AllTests |
| SecurityLoginTest#testCheckLoginPassEntity | PASS | PASS | PASS | AllTests |
| SecurityTest#testCheckUserAccessToObjectBank | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolEncryptDolDecrypt | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolEval | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolEvalNew | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolHTMLEntityDecode | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolHtmlWithNoJs | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolPrintHTML | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolPrintHTMLAndDolPrintHtmlForAttribute | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolPrintHTMLForAttribute | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolSanitizeEmail | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolSanitizeFileName | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolSanitizeUrl | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolStringOnlyTheseHtmlAttributes | PASS | PASS | PASS | AllTests |
| SecurityTest#testDolStringOnlyTheseHtmlTags | PASS | PASS | PASS | AllTests |
| SecurityTest#testEncodeDecode | PASS | PASS | PASS | AllTests |
| SecurityTest#testGetObjectIdsRefusedToUser | PASS | PASS | PASS | AllTests |
| SecurityTest#testGetRandomPassword | PASS | PASS | PASS | AllTests |
| SecurityTest#testIsPasswordGenerationNoneForbidden | PASS | PASS | PASS | AllTests |
| SecurityTest#testRealCharforNumericEntities | PASS | PASS | PASS | AllTests |
| SecurityTest#testRestrictedArea | PASS | PASS | PASS | AllTests |
| SecurityTest#testRestrictedAreaBank | PASS | PASS | PASS | AllTests |
| SecurityTest#testSetLang | PASS | PASS | PASS | AllTests |
| SecurityTest#testSqlAndScriptInjectWithPHPUnit | PASS | PASS | PASS | AllTests |
| SocieteTest#testGetOutstandingBills | PASS | PASS | PASS | AllTests |
| SocieteTest#testIdProfCheck | PASS | PASS | PASS | AllTests |
| SocieteTest#testSetMysocCountryCode | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteCreate | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteDelete | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteFetch | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteFindNearest | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteGetFullAddress | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteMerge | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteOther | PASS | PASS | PASS | AllTests |
| SocieteTest#testSocieteUpdate | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferCancel | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferCreate | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferDelete | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferFetch | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferReopen | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferUpdate | PASS | PASS | PASS | AllTests |
| StockTransferTest#testStockTransferValidate | PASS | PASS | PASS | AllTests |
| StripeTest#testStripeConvertAmount | PASS | PASS | PASS | AllTests |
| StripeTest#testStripeOk | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalAddLine | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalCreate | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalDelete | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalFetch | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalOther | PASS | PASS | PASS | AllTests |
| SupplierProposalTest#testSupplierProposalValid | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketCreate | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketDelete | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketFetch | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketassignUser | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketassignUserOther | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketclose | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketmarkAsRead | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketsetContract | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketsetProgression | PASS | PASS | PASS | AllTests |
| TicketTest#testTicketsetProject | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerContractCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerContractLineUpdateTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerContractToInvoiceTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerContractTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceApplyDepositTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceLineUpdateLegacyNullSubpriceTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceToCreditNoteTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerInvoiceTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerOrderCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerOrderRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerOrderToInvoiceTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerOrderTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerProposalCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerProposalRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerProposalToOrderTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testCustomerProposalTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierInvoiceCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierInvoiceHtLineClone | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierInvoiceRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierInvoiceTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierOrderCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierOrderHtLineClone | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierOrderRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierOrderTtcWorkflow | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierProposalCloneTtc | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierProposalRoundOfTotalStable | PASS | PASS | PASS | AllTests |
| TtcRoundingTest#testSupplierProposalTtcWorkflow | PASS | PASS | PASS | AllTests |
| TvaTest#testTvaCreate | PASS | PASS | PASS | AllTests |
| TvaTest#testTvaDelete | PASS | PASS | PASS | AllTests |
| TvaTest#testTvaFetch | PASS | PASS | PASS | AllTests |
| TvaTest#testTvaSetPaidUnpaid | PASS | PASS | PASS | AllTests |
| TvaTest#testTvaUpdate | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupAddRight | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupCreate | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupDelRight | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupDelete | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupFetch | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupOther | PASS | PASS | PASS | AllTests |
| UserGroupTest#testUserGroupUpdate | PASS | PASS | PASS | AllTests |
| UserTest#testUserAddPermission | PASS | PASS | PASS | AllTests |
| UserTest#testUserCreate | PASS | PASS | PASS | AllTests |
| UserTest#testUserDelete | PASS | PASS | PASS | AllTests |
| UserTest#testUserDisable | PASS | PASS | PASS | AllTests |
| UserTest#testUserFetch | PASS | PASS | PASS | AllTests |
| UserTest#testUserHasRight | PASS | PASS | PASS | AllTests |
| UserTest#testUserOther | PASS | PASS | PASS | AllTests |
| UserTest#testUserSetPassword | PASS | PASS | PASS | AllTests |
| UserTest#testUserUpdate | PASS | PASS | PASS | AllTests |
| UtilsTest#testExecuteCLI | PASS | PASS | PASS | AllTests |
| VariantsTest#testAttributeDeleteRemovesExtrafields | PASS | PASS | PASS | AllTests |
| VariantsTest#testAttributeValueDeleteRemovesExtrafields | PASS | PASS | PASS | AllTests |
| VariantsTest#testChildAlreadyParentIsRefused | PASS | PASS | PASS | AllTests |
| VariantsTest#testChildNotResolvableByRefIsRefused | PASS | PASS | PASS | AllTests |
| VariantsTest#testCreateProductCombinationIsIdempotent | PASS | PASS | PASS | AllTests |
| VariantsTest#testCreateProductCombinationRefusesParentRef | PASS | PASS | PASS | AllTests |
| VariantsTest#testCustomisedChildDescriptionIsPreserved | PASS | PASS | PASS | AllTests |
| VariantsTest#testDeleteLinksByProductLeavesTheProductsAlone | PASS | PASS | PASS | AllTests |
| VariantsTest#testDescriptionOfAMultiAttributeVariantIsComplete | PASS | PASS | PASS | AllTests |
| VariantsTest#testExportedFieldsFeedTheImportDatasets | PASS | PASS | PASS | AllTests |
| VariantsTest#testFetchByRef | PASS | PASS | PASS | AllTests |
| VariantsTest#testFetchObjectByElementOnValuePair | PASS | PASS | PASS | AllTests |
| VariantsTest#testForcedCombinationIsCheckedAgainstItsParent | PASS | PASS | PASS | AllTests |
| VariantsTest#testImportDatasetsPreselectedUpdateKeys | PASS | PASS | PASS | AllTests |
| VariantsTest#testImportTriggerGuards | PASS | PASS | PASS | AllTests |
| VariantsTest#testImportTriggerReconciliation | PASS | PASS | PASS | AllTests |
| VariantsTest#testImportTriggerRefusesVariantAsParent | PASS | PASS | PASS | AllTests |
| VariantsTest#testReconciliationNeverStealsAnotherVariantChild | PASS | PASS | PASS | AllTests |
| VariantsTest#testResolveAttributeValueId | PASS | PASS | PASS | AllTests |
| VariantsTest#testSameValueRefOnTwoAttributes | PASS | PASS | PASS | AllTests |
| VariantsTest#testUserWrittenDescriptionInBoldIsPreserved | PASS | PASS | PASS | AllTests |
| VariantsTest#testVariationRefExtIsNotDoubleEscaped | PASS | PASS | PASS | AllTests |
| WebservicesInvoicesTest#testWSInvoicesCreateInvoice | PASS | PASS | PASS | AllTests |
| WebservicesInvoicesTest#testWSInvoicesGetInvoiceByRefExt | PASS | PASS | PASS | AllTests |
| WebservicesInvoicesTest#testWSInvoicesUpdateInvoiceByRefExt | PASS | PASS | PASS | AllTests |
| WebservicesOrdersTest#testWSOrderGetOrder | PASS | PASS | PASS | AllTests |
| WebservicesOtherTest#testWSOtherGetVersions | PASS | PASS | PASS | AllTests |
| WebservicesProductsTest#testWSProductsCreateProductOrService | PASS | PASS | PASS | AllTests |
| WebservicesProductsTest#testWSProductsDeleteProductOrService | PASS | PASS | PASS | AllTests |
| WebservicesProductsTest#testWSProductsGetProductOrService | PASS | PASS | PASS | AllTests |
| WebservicesThirdpartyTest#testWSThirdpartycreateThirdParty | PASS | PASS | PASS | AllTests |
| WebservicesThirdpartyTest#testWSThirdpartydeleteThirdPartyById | PASS | PASS | PASS | AllTests |
| WebservicesThirdpartyTest#testWSThirdpartygetThirdPartyById | PASS | PASS | PASS | AllTests |
| WebservicesThirdpartyTest#testWSThirdpartygetThirdPartyByRefExt | PASS | PASS | PASS | AllTests |
| WebservicesUserTest#testWSUserGetUser | PASS | PASS | PASS | AllTests |
| WebsiteTest#testCheckPHPCode | PASS | PASS | PASS | AllTests |
| WebsiteTest#testDolKeepOnlyPhpCode | PASS | PASS | PASS | AllTests |
| WebsiteTest#testDolStripPhpCode | PASS | PASS | PASS | AllTests |
| WebsiteTest#testGetImageFromHtmlContent | PASS | PASS | PASS | AllTests |
| WebsiteTest#testGetPagesFromSearchCriterias | PASS | PASS | PASS | AllTests |
| WorkstationTest#testWorkstationCreate | PASS | PASS | PASS | AllTests |
| WorkstationTest#testWorkstationDelete | PASS | PASS | PASS | AllTests |
| WorkstationTest#testWorkstationFetch | PASS | PASS | PASS | AllTests |
| WorkstationTest#testWorkstationSetStatus | PASS | PASS | PASS | AllTests |
| WorkstationTest#testWorkstationUpdate | PASS | PASS | PASS | AllTests |
| XCalLibTest#testQuotedPrintEncodeDecode | PASS | PASS | PASS | AllTests |
