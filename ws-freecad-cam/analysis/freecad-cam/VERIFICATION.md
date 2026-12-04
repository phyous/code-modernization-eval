# Verification: freecad-cam

Written by `scripts/proof_pack.py` on 2026-10-15 05:01 UTC. Each module's verdict is computed from the evidence files by the fixed rules at the end of this page. No model's opinion is part of it.

**Overall: PROVEN** (1 proven)


You asked about `KineticNCBeamicon2_legacy_post`. Every built module is judged from its current evidence files on every run, so no verdict here depends on an earlier run.

Legacy source: `legacy/freecad-cam` (a link to `~/workspace/modernization-eval/src-freecad/src/Mod/CAM`). Could it run here: yes. The source was checked by modification time, and no version-control tool was run.

| Module | Track | Verdict | Tests executed | Failed | P0 rules tested | Same behavior | Fresh inputs |
|---|---|---|---|---|---|---|---|
| KineticNCBeamicon2_legacy_post | rewrite | **PROVEN** | 156 | 0 | 3 of 3 | pass | pass |

## KineticNCBeamicon2_legacy_post: PROVEN

Track: rewrite. Folder: `modernized/freecad-cam/KineticNCBeamicon2_legacy_post`. Checked 2026-10-15 05:01 UTC.

**What passed**

- Tests ran: 156 test(s) executed, 0 failed, 0 skipped. Note: __pycache__ removed first. Same loader as run_tests.py (loadTestsFromModule) with a scratch JUnit XML reporter outside modernized/; the module has no build step.
- Rules traced: All 3 P0 rule(s) this module answers for are backed by a test that ran and passed.
- Same behavior: 98 of 98 development case(s) executed: 98 same, 0 differ, 0 missing; comparator self-check passed.
- Fresh inputs: 22 new input(s), 22 comparison(s), ran on the legacy and the new code with no difference.
- Canary: 1 canary run(s) shown by a result file or log; the first (src/main/KineticNCBeamicon2_post.py:364 feed threshold 'if speed > 0.0' changed to '>= 0.0' (scratch copy in /tmp/kin-verify/canary); 27 of 156 tests failed) made 3 more test(s) fail than the clean run (analysis/freecad-cam/equivalence/canary/KineticNCBeamicon2_legacy_post). 1 more are only claimed.
- Source untouched: legacy/freecad-cam is untouched: no file changed after the analysis started (1025 files compared). Checked by modification time, and no version-control tool was run.

| Check | Result | Detail |
|---|---|---|
| Tests ran | pass | 156 test(s) executed, 0 failed, 0 skipped. Note: __pycache__ removed first. Same loader as run_tests.py (loadTestsFromModule) with a scratch JUnit XML reporter outside modernized/; the module has no build step. |
| Rules traced | pass | All 3 P0 rule(s) this module answers for are backed by a test that ran and passed. |
| Same behavior | pass | 98 of 98 development case(s) executed: 98 same, 0 differ, 0 missing; comparator self-check passed. |
| Fresh inputs | pass | 22 new input(s), 22 comparison(s), ran on the legacy and the new code with no difference. |
| Canary | pass | 1 canary run(s) shown by a result file or log; the first (src/main/KineticNCBeamicon2_post.py:364 feed threshold 'if speed > 0.0' changed to '>= 0.0' (scratch copy in /tmp/kin-verify/canary); 27 of 156 tests failed) made 3 more test(s) fail than the clean run (analysis/freecad-cam/equivalence/canary/KineticNCBeamicon2_legacy_post). 1 more are only claimed. |
| Source untouched | pass | legacy/freecad-cam is untouched: no file changed after the analysis started (1025 files compared). Checked by modification time, and no version-control tool was run. |

tests executed: 156, failed 0, skipped 0

- module suite (run_tests.py's loader, JUnit reporter): `LC_ALL=en_US.UTF-8 PYTHONIOENCODING=utf-8 KIN_MODULE_ROOT=$PWD/modernized/freecad-cam/KineticNCBeamicon2_legacy_post KIN_JUNIT_OUT=$PWD/analysis/freecad-cam/equivalence/junit/KineticNCBeamicon2_legacy_post ~/workspace/modernization-eval/src-freecad/.pixi/envs/default/bin/FreeCADCmd /tmp/kin…` (from result files): 156 executed, 0 failed, 0 skipped, 9 result files written 2026-10-15 04:59 UTC. Note: __pycache__ removed first. Same loader as run_tests.py (loadTestsFromModule) with a scratch JUnit XML reporter outside modernized/; the module has no build step.

### P0 business rules

| Rule | Name | Confidence | Result | Tests | Code | A test that names it |
|---|---|---|---|---|---|---|
| RULE-002 | Feed rate output rule | High | tested | 14 | 1 | `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/src/test/TestKineticNCBeamicon2Post.py:269` |
| RULE-007 | Axis, offset and arc-centre values converted to the output unit and rounded to the set precision | High | tested | 20 | 2 | `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/src/test/TestKineticNCBeamicon2Post.py:19` |
| RULE-047 | Canned drill cycle termination (G80 insertion) | High | tested | 11 | 1 | `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/src/test/TestKineticNCBeamicon2Post.py:269` |

### Development cases, judged again

98 of 98 executed: 98 same, 0 differ, 0 missing.

Inputs left out of the fresh check: F18: its output is byte-identical to development case box_job__inches (--inches overrides --precision), so it does not count as a new input; F21: its output (every section None) is byte-identical to the development *__invalid_arg outputs, so it does not count as a new input; Not covered: GUI editor dialog (no GUI in FreeCADCmd), the machine-based export2() flow, compound operations with a Group, stdout prints

### Fresh inputs

22 new input(s) counted from 24 comparison(s) executed: 24 same, 0 differ, 0 missing.
- Not counted, because the legacy output equals a development output (status lines repeat by nature): F18-out, F21-out

### Waiting for a person

Claude never ticks these. A person decides them.

- [ ] For each of the four posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md` [Phase 2 exit criterion]
- [ ] RULE-008 (wedm, including the multi-operation position reset) and RULE-049 (jtech, including the 255 ms default and no laser-on for a path that starts with a cut) each have a named passing test [Phase 2 exit criterion]
- [ ] Contract test passes for all four `<name>_legacy` / `<name>` pairs [Phase 2 exit criterion]
- [ ] Every SHA-256 recorded in `BASELINE.md` still matches, except the additive `CMakeLists.txt` lines [Phase 2 exit criterion]
- [ ] Full CAMTests on 27.1-dev: no new failures compared with `BASELINE.md` [Phase 2 exit criterion]
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md` [Phase 3 exit criterion]
- [ ] RULE-001, RULE-003, RULE-004 and RULE-047 (dynapath_4060) and RULE-048 (fangling) each have a named passing test [Phase 3 exit criterion]
- [ ] A test shows that `dynapath_4060` renames `obj.Label` G54–G59 to E01–E06 exactly as the legacy script does (RULE-064) [Phase 3 exit criterion]
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures [Phase 3 exit criterion]
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md` [Phase 4 exit criterion]
- [ ] RULE-005, RULE-006, RULE-033 and RULE-047 each have a named passing test [Phase 4 exit criterion]
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures [Phase 4 exit criterion]
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md` [Phase 5 exit criterion]
- [ ] RULE-002 and RULE-007 (UCCNC branch), RULE-047 (uccnc) and RULE-001 (philips) each have a named passing test [Phase 5 exit criterion]
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures [Phase 5 exit criterion]
- [ ] For each post ported, on 27.1-dev, both the returned value and any written file are byte-identical to the goldens listed in `BASELINE.md` [Phase 6 exit criterion]
- [ ] RULE-020 (nccad) and RULE-024 through RULE-027 (rml) each have a named passing test [Phase 6 exit criterion]
- [ ] Contract test passes for each ported pair; SHA-256 check as in Phase 1; full CAMTests: no new failures [Phase 6 exit criterion]

### What this does not prove

- It does not prove behavior on inputs nobody tried: the equivalence cases and the fresh inputs are samples, not the whole input space.
- It does not cover speed, capacity, security, concurrency, or anything the tests and cases do not exercise.
- It traces only the rules that were extracted: behavior nobody wrote down as a rule has no rule to trace.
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
