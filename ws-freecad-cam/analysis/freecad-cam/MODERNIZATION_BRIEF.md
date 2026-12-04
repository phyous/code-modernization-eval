# Modernization Brief — freecad-cam

Written: 2026-10-14 · Status: **awaiting approval** · Build command for every phase: `transform` (from `INTENT.md`, goal = transform)

Inputs (file modification times, all 2026-10-14): `INTENT.md` 20:47 · `PREFLIGHT.md` 20:47 · `ASSESSMENT.md` 20:58 · `ARCHITECTURE.mmd` 20:56 · `topology.json` + `call-graph.mmd`, `critical-path.mmd`, `data-lineage.mmd` 21:09 · `BUSINESS_RULES.md` 21:20 · `RULE_REVIEWS.json` / `.md` 21:22 (the review text is dated 2026-10-15T04:22Z; 36 rules, all `confirmed`). No earlier brief existed. `DELTA_CATALOG.md` is not needed: this is a transform, not an uplift.

> **How to steer this plan.** This file is the contract. The build commands read it and treat every entry and exit criterion as binding. They may tick a box or add a note, but they never reword a criterion; a change they want goes on a `Proposed revision:` line for you to accept. To change the plan, **edit this file**. An edited criterion is honored. A chat message is not.

---

## 1. Objective

Port the 13 FreeCAD CAM post-processors that exist only as legacy scripts (`Path/Post/scripts/*_legacy_post.py`: module globals plus one `export()` function, run through `WrapperPost`) onto the refactored class-based framework (`Path.Post.Processor.PostProcessor`, Python 3.10+) that `grbl_post.py`, `linuxcnc_post.py`, `fanuc_post.py` and six other upstream ports already use. Each port is added **beside** its legacy script and never replaces it. Saved `.FCStd` jobs and user preferences that name `<name>_legacy` must keep resolving to the unchanged script, and for the same job and options the new post must emit **byte-identical** output, known quirks included. Why now: these 13 scripts are copy-paste forks (28% of their lines appear in three or more scripts), they leak module state between exports, and 8 of them have no output tests at all. Every fix today has to be made up to 11 times. The target framework already ships in the same tree with nine worked examples, so the remaining debt is confined to a single, isolated layer: nothing imports these scripts; they are reached only by name.

**Out of scope for this pass (PREFLIGHT Answer 5):** any edit to a `*_legacy_post.py`, to the framework (`Path/Post/Processor.py`, `PostList.py`, `Utils*.py` and related modules), or to any C++. The only shared file a phase may touch is `src/Mod/CAM/CMakeLists.txt`, and only to add list entries (see §2). Snapmaker is already class-based (`snapmaker_legacy_post.py:239,860`), so the scope is 13 scripts, not the 14 in `INTENT.md` (Q1 in §7).

## 2. Target Architecture

```mermaid
C4Container
  title freecad-cam post-processing: end state of this pass
  Person(op, "CNC machine operator", "Post-processes a job for a named machine")
  System_Ext(ctl, "Machine controller", "KineticNC, UCCNC, Duet RRF, Estlcam, Dynapath, Philips/Maho, FangLing plasma, JTech laser, wire EDM, Fablin, nccad, Roland Modela")

  System_Boundary(fc, "FreeCAD 27.1-dev, CAM workbench") {
    Container(cmd, "Post command and dialog", "Python, PySide6", "Path.Post.Command, Path.Post.Gui.DlgPostProcess (unchanged)")
    Container(fac, "PostProcessorFactory", "Python", "Loads <name>_post.py, class name.title(); falls back to WrapperPost (unchanged)")
    Container(fw, "PostProcessor framework", "Python", "Processor.py, PostList, UtilsArguments/Export/Parse, Utils (unchanged, off limits)")
    Container(newp, "13 new class-based posts", "Python 3.10+", "<name>_post.py, class <Name>(PostProcessor); dialect quirks in overrides inside each post")
    Container(wrap, "WrapperPost + 22 legacy scripts", "Python", "<name>_legacy_post.py, byte-for-byte unchanged and still selectable")
    Container(core, "Path core", "C++ / pybind11", "Path.Command, Annotations, tsp_solver (unchanged)")
    Container(tests, "CAMTests + golden harness", "Python unittest", "New Test<Name>Post modules; goldens recorded from the legacy scripts")
  }
  ContainerDb(doc, "FreeCAD document", ".FCStd", "Job.PostProcessor stores a post name")
  ContainerDb(pref, "CAM preferences", "User parameter tree", "Default post, blacklist, PostProcessorArgs")
  ContainerDb(mach, "Machine files", ".fcm JSON", "post-processor selection")
  ContainerDb(gc, "G-code files", "text", "Output written by every post")
  ContainerDb(cmake, "CMakeLists.txt", "CMake", "Install list + Tests_SRCS (entries added only)")

  Rel(op, cmd, "Starts Post Process")
  Rel(cmd, fac, "Asks for a post by name")
  Rel(doc, fac, "Name from Job.PostProcessor")
  Rel(pref, fac, "Default post name and args")
  Rel(mach, fac, "Post name from machine")
  Rel(fac, newp, "Instantiates <Name> for a new name")
  Rel(fac, wrap, "Wraps <name>_legacy, as today")
  Rel(newp, fw, "Subclasses, overrides init_values / init_argument_defaults / formatting")
  Rel(wrap, fw, "Calls export() once per section")
  Rel(fw, core, "Commands, annotations")
  Rel(newp, gc, "Writes")
  Rel(wrap, gc, "Writes")
  Rel(gc, ctl, "Loaded on the machine")
  Rel(tests, newp, "Byte-compares against goldens")
  Rel(tests, wrap, "Records goldens")
  Rel(cmake, newp, "Installs")
```

Nothing is removed or renamed, and no data store changes. The end state adds 13 posts, their tests, the golden files they are compared against, and the matching `CMakeLists.txt` entries.

**Factory naming rule (`Processor.py`).** The new post's selectable name is `<name>`, its file is `<name>_post.py`, and its class must be exactly `<name>.title()`. For example, `KineticNCBeamicon2` resolves to class `Kineticncbeamicon2`, and `dynapath_4060` to `Dynapath_4060`. Upstream works around the rule with aliases (`snapmaker_legacy_post.py:858-860`). Each new post may define such an alias inside its own file, but the factory itself is not changed.

| Legacy component (topology id) | Target component | Phase |
|---|---|---|
| `Path.Post.scripts.KineticNCBeamicon2_legacy_post` | `KineticNCBeamicon2_post.py` · `class Kineticncbeamicon2(PostProcessor)`, based on `linuxcnc_post.py` | 1 |
| `Path.Post.scripts.dynapath_legacy_post` | `dynapath_post.py` · `Dynapath`, based on `linuxcnc_post.py` | 2 |
| `Path.Post.scripts.fablin_legacy_post` | `fablin_post.py` · `Fablin` | 2 |
| `Path.Post.scripts.jtech_legacy_post` | `jtech_post.py` · `Jtech` | 2 |
| `Path.Post.scripts.wedm_legacy_post` | `wedm_post.py` · `Wedm` | 2 |
| `Path.Post.scripts.dynapath_4060_legacy_post` | `dynapath_4060_post.py` · `Dynapath_4060` | 3 |
| `Path.Post.scripts.fangling_legacy_post` | `fangling_post.py` · `Fangling` | 3 |
| `Path.Post.scripts.estlcam_legacy_post` | `estlcam_post.py` · `Estlcam`, based on `grbl_post.py` | 4 |
| `Path.Post.scripts.rrf_legacy_post` | `rrf_post.py` · `Rrf`, based on `grbl_post.py` | 4 |
| `Path.Post.scripts.uccnc_legacy_post` | `uccnc_post.py` · `Uccnc` | 5 |
| `Path.Post.scripts.philips_legacy_post` | `philips_post.py` · `Philips`, with bespoke block numbering, Y/Z swap and R arcs | 5 |
| `Path.Post.scripts.nccad_legacy_post` | `nccad_post.py` · `Nccad`, non-G-code formatter (**or stays legacy-only**, Q2) | 6 |
| `Path.Post.scripts.rml_legacy_post` | `rml_post.py` · `Rml`, Roland RML output (**or stays legacy-only**, Q2) | 6 |
| every `*_legacy_post` above, plus the 9 already ported | unchanged and still selectable as `<name>_legacy` | all |
| `Path.Post.scripts.snapmaker_legacy_post` | unchanged, already class-based (Q1) | — |
| `Path.Post.Processor`, `PostList`, `Utils*`, C++ | unchanged (off limits) | — |
| `src/Mod/CAM/CMakeLists.txt` (shared build file) | adds install-list and `Tests_SRCS` entries for each new post and test | every phase |

**Scope boundary (preflight Check 6, override 3).** The inbound consumers sit outside the slice: saved jobs, preferences and machine files that store `<name>_legacy`. The decision for every phase is **add alongside**. The legacy node stays buildable and selectable for old consumers, the new name serves new ones, and no consumer is migrated or broken. A contract test in each phase enforces this (§6).

## 3. Phased Sequence

The order follows the **strangler fig** pattern: the lowest-risk post with tests and the closest base comes first, so the shared recipe is proven before the bespoke posts. Each phase handles one family of posts that shares a recipe.

**Phase 1 is a pilot, and this brief is a hypothesis.** The pilot is expected to surface things the analysis missed, for example:
- a formatting delta the framework cannot express through overrides
- a header line that cannot be frozen
- a fact about the 27.1-dev runtime that nobody wrote down
- a prerequisite that changes the phase order

When that happens, the normal path is to regenerate this brief after Phase 1, or to add `Proposed revision:` lines to it. That is not a failure. Legacy systems hide their surprises in the build and the runtime, not in the source.

**Scale** is a T-shirt size based on each phase's share of the port scope (6,343 lines, about 4% of the system's complexity index of ≈796). Phases with bespoke dialects are sized up. Scale ranks the phases against each other. It is not a duration, and this plan makes no time estimate.

```mermaid
flowchart LR
  G{{"Decisions Q1–Q8<br/>(§7)"}} --> P1
  P1["Phase 1 — Pilot<br/>KineticNCBeamicon2<br/>+ golden harness"] --> P2["Phase 2 — linuxcnc family<br/>dynapath, fablin, jtech, wedm"]
  P2 --> P3["Phase 3 — heavy-parse linuxcnc forks<br/>dynapath_4060, fangling"]
  P1 --> P4["Phase 4 — grbl pair<br/>estlcam, rrf"]
  P3 --> P5["Phase 5 — bespoke G-code<br/>uccnc, philips"]
  P4 --> P5
  P1 --> P6["Phase 6 — non-G-code<br/>nccad, rml"]
  Q2{{"Q2 decision + rule cards<br/>for nccad/rml bugs"}} --> P6
```

Phases 2 and 4 depend only on the pilot, so they can run side by side.

#### Phase 1 — Pilot: KineticNCBeamicon2 and the golden harness
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.KineticNCBeamicon2_legacy_post
Scale: S
Risk: Medium. (1) The framework's single `itertools.count` line numbering (`Processor.py:1360-1405`) differs from Kinetic's pre-increment from N110 and its `LINENR` that is never reset (`KineticNCBeamicon2_legacy_post.py:124,315`). Mitigation: override line-number formatting inside the new post, and pin the reference state with Q3. (2) Header timestamps make byte-identity impossible on an unfrozen clock. Mitigation: the harness freezes the clock (Q4).
Entry criteria:
- [x] Every Phase-1 open question in §7 (Q1, Q3, Q4, Q5, Q6, Q7, Q8) is ticked by the approver — *note (transform, 2026-10-14): all seven are ticked in §7.*
- [x] The 27.1-dev `FreeCADCmd` (`src-freecad/.pixi/envs/default/bin/FreeCADCmd`) runs `TestKineticNCBeamicon2LegacyPost`, `TestLinuxCNCPost`, `TestGrblPost` and `TestPostProcessor` with zero errors from a missing `Path.Command.Annotations`/`addAnnotations`, and the result is recorded in `analysis/freecad-cam/BASELINE.md` — *note: all four green on 27.1-dev, 0 annotation errors; BASELINE.md §1.*
- [x] The golden harness is described in `analysis/freecad-cam/BASELINE.md`: frozen clock and version, a freshly loaded legacy module for every export, the fixture list (from `CAMTests/*.FCStd`), and the per-post option matrix — *note: BASELINE.md §2.*
- [x] SHA-256 of all 22 `Path/Post/scripts/*_legacy_post.py`, of `Path/Post/Processor.py`, `PostList.py`, `Utils.py`, `UtilsArguments.py`, `UtilsExport.py`, `UtilsParse.py`, and of `CMakeLists.txt`, recorded in `analysis/freecad-cam/BASELINE.md` — *note: 29 hashes in BASELINE.md §3.*
- [x] Goldens for `KineticNCBeamicon2_legacy`, covering every fixture × option-matrix row, are recorded on 27.1-dev and listed in `analysis/freecad-cam/BASELINE.md`, and recording them twice gives identical bytes — *note: 98 goldens (7 fixtures × 14 rows), recorded twice, byte-identical; BASELINE.md §4.*
Exit criteria:
- [x] `KineticNCBeamicon2_post.py` defines `class Kineticncbeamicon2(PostProcessor)` and does not import or modify any off-limits file beyond normal use of the framework's public classes — *note: uses the protected members `_job`, `_buildPostList()`, `_operations_to_post()` from the subclass, and the Postable `data["placed"]` handshake; imports no private names; listed in TRANSFORMATION_NOTES.md.*
- [x] On the 27.1-dev `FreeCADCmd`, the new post's output is byte-identical to every `KineticNCBeamicon2_legacy` golden listed in `BASELINE.md` — *note: 98/98 byte-identical (`EQUIVALENCE.json`, no masks, no tolerances).*
- [x] RULE-002, RULE-007 (Kinetic branch) and RULE-047 each have a named test in the new `CAMTests/TestKineticNCBeamicon2Post.py`, and those tests pass — *note: the tests pass at `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/src/test/TestKineticNCBeamicon2Post.py`; copying it into `CAMTests/` is the landing step (Q8), not yet authorized.*
- [x] Contract test passes: `get_post_processor(job, "KineticNCBeamicon2_legacy")` returns a `WrapperPost`, and `get_post_processor(job, "KineticNCBeamicon2")` returns a `Kineticncbeamicon2` instance — *note: `TestContract`, passing.*
- [x] Every SHA-256 recorded in `BASELINE.md` still matches, except `CMakeLists.txt`, whose diff only adds lines for the new post and test — *note: all 29 match; `CMakeLists.txt` untouched (the additive lines are in `CMakeLists.patch.proposed`).*
- [x] The full CAMTests suite on 27.1-dev reports no new failures compared with the run recorded in `BASELINE.md` — *note: 2033 ran, OK (skipped=13, expected failures=4), the same as the baseline.*
- [x] The recipe used, any quirk that could not go through overrides, and any difference left for a human decision are written to `analysis/freecad-cam/PORT_PLAYBOOK.md` — *note: `analysis/freecad-cam/PORT_PLAYBOOK.md`.*
- [x] Anything the pilot found that changes later phases is either added to this brief as `Proposed revision:` lines or applied by regenerating the brief — *note: the `Proposed revision:` lines below.*

Proposed revision: (from the Phase 1 pilot, 2026-10-14) Replace "based on `linuxcnc_post.py`" / "based on `grbl_post.py`" in §2 and in Phases 2 and 4 with "subclasses `PostProcessor` directly, following `analysis/freecad-cam/PORT_PLAYBOOK.md`". The machine-based `Linuxcnc` and `Grbl` classes target `export2()` and cannot express a legacy dialect through overrides.
Proposed revision: Phase 3 and 4 entry criteria name `CAMTests/Drilling_1.FCStd`, `test_holes00.fcstd` and `test_adaptive.fcstd` as fixtures, but none of them contains a Job. Change them to "synthetic drill/tap/Adaptive paths on the boxtest Job, plus those files' geometry if a job is built from it in the harness".
Proposed revision: Add to every phase's entry criteria: "run CAMTests with `LC_ALL=en_US.UTF-8 PYTHONIOENCODING=utf-8`". Under the default ASCII locale, `TestCAMApp` crashes with a `UnicodeEncodeError`.
Proposed revision: Add one open question that gates Phases 2 to 5. Decide once, for all ports, the five non-G-code or identity differences the pilot listed: the header names `<name>_legacy_post`, the help and tooltip text, the tilted-plane error text, the console prints, and second-export drift. Also decide whether class posts that only support the legacy flow should refuse `export2()` (PORT_PLAYBOOK.md).
Proposed revision: Rules whose branch is unreachable through `WrapperPost` should be pinned as they behave today, not as their card describes. Examples: per-job `MachineUnits` (RULE-063), because `findParentJob(postable)` returns `None`, and lower-case `"message"` (RULE-085), because `Path.Command` upper-cases names. Re-check the cards for UCCNC (RULE-085), dynapath and the other posts that call `findParentJob`.

#### Phase 2 — linuxcnc family: dynapath, fablin, jtech, wedm
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.dynapath_legacy_post, Path.Post.scripts.fablin_legacy_post, Path.Post.scripts.jtech_legacy_post, Path.Post.scripts.wedm_legacy_post
Scale: M
Risk: Medium. (1) None of these four has output tests, so the goldens are the only spec. Mitigation: the option matrix covers every argparse flag of each script, and each P0 rule gets a targeted fixture. (2) The wedm incremental mode resets its position on every `parse()` call (RULE-008), and jtech's power-on delay defaults to `'255'` (RULE-049). Both are preserve-quirks that a cleaner override would silently "fix". Mitigation: named tests for each quirk.
Entry criteria:
- [ ] Every Phase 1 exit criterion is ticked
- [ ] `analysis/freecad-cam/PORT_PLAYBOOK.md` exists
- [ ] The first slice is `dynapath`; `dynapath_post.py` passes all of its goldens before the other three posts in this phase are started
- [ ] Goldens for `dynapath_legacy`, `fablin_legacy`, `jtech_legacy` and `wedm_legacy` are recorded and listed in `BASELINE.md`
Exit criteria:
- [ ] For each of the four posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md`
- [ ] RULE-008 (wedm, including the multi-operation position reset) and RULE-049 (jtech, including the 255 ms default and no laser-on for a path that starts with a cut) each have a named passing test
- [ ] Contract test passes for all four `<name>_legacy` / `<name>` pairs
- [ ] Every SHA-256 recorded in `BASELINE.md` still matches, except the additive `CMakeLists.txt` lines
- [ ] Full CAMTests on 27.1-dev: no new failures compared with `BASELINE.md`

#### Phase 3 — Heavy-parse linuxcnc forks: dynapath_4060, fangling
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.dynapath_4060_legacy_post, Path.Post.scripts.fangling_legacy_post
Scale: M
Risk: High. These two scripts change more of `parse()` than the rest of the family. (1) dynapath_4060 uses `UNITS='G71'`, which `PostUtils.fmt` treats as inch (RULE-001, RULE-004). It also renames user document objects during export (RULE-064, preserve-quirk). Mitigation: call the unchanged `Path.Post.Utils.fmt` from the new post rather than the framework's formatter, and test the document mutation. (2) The FangLing torch state machine (RULE-048) interacts with the Adaptive rapid-to-G1 rewrite (RULE-071). Mitigation: a dedicated Adaptive fixture (`CAMTests/test_adaptive.fcstd`) in the option matrix.
Entry criteria:
- [ ] Every Phase 2 exit criterion is ticked
- [ ] The first slice is `dynapath_4060`; it passes all of its goldens before `fangling` is started
- [ ] Goldens for `dynapath_4060_legacy` and `fangling_legacy` are recorded and listed in `BASELINE.md`, including at least one tapping (G84/G74), one arc and one Adaptive fixture
Exit criteria:
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md`
- [ ] RULE-001, RULE-003, RULE-004 and RULE-047 (dynapath_4060) and RULE-048 (fangling) each have a named passing test
- [ ] A test shows that `dynapath_4060` renames `obj.Label` G54–G59 to E01–E06 exactly as the legacy script does (RULE-064)
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures

#### Phase 4 — grbl-derived pair: estlcam, rrf
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.estlcam_legacy_post, Path.Post.scripts.rrf_legacy_post
Scale: M
Risk: High. (1) Both expand canned drill cycles into G0/G1 moves with legacy quirks: `command in ("G90")` means G91 never matches, `CURRENT_Z` is not updated after a cycle, and the drill feed is always formatted `.2f` (RULE-005, RULE-033). The framework's own `DrillCycleExpander` will not match them byte for byte. Mitigation: reproduce the expansion inside each new post, and do not reuse the framework expander unless the goldens prove it equal. (2) In rrf, `SUPPRESS_COMMANDS` grows on every export and `CURRENT_Z` can be `None` (RULE-033). Mitigation: Q3 decides the reference state, and a test covers a cycle that comes before any motion.
Entry criteria:
- [ ] Every Phase 1 exit criterion is ticked
- [ ] The first slice is `estlcam`; it passes all of its goldens before `rrf` is started
- [ ] Goldens for `estlcam_legacy` and `rrf_legacy` are recorded and listed in `BASELINE.md`, using `CAMTests/Drilling_1.FCStd` and `test_holes00.fcstd` with G81, G82 and G83, both G98 and G99, and one R-below-Z case
Exit criteria:
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md`
- [ ] RULE-005, RULE-006, RULE-033 and RULE-047 each have a named passing test
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures

#### Phase 5 — Bespoke G-code dialects: uccnc, philips
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.uccnc_legacy_post, Path.Post.scripts.philips_legacy_post
Scale: L
Risk: High. (1) philips is fully bespoke: block numbering that skips blanks, G2/G3 and Y/Z swaps, the R-arc decision (RULE-021, RULE-074, RULE-090), and `PostUtils.fmt` rounding (RULE-022). Mitigation: keep the formatting in a self-contained override, and use arc fixtures with diagonal chords. (2) uccnc leaves I/J/K unconverted in inch mode, converts A/B/C as lengths (RULE-007), and drops D and P (RULE-079). Mitigation: the `--inches` rows in the option matrix plus named quirk tests.
Entry criteria:
- [ ] Every Phase 3 and Phase 4 exit criterion is ticked
- [ ] The first slice is `uccnc`; it passes all of its goldens before `philips` is started
- [ ] Goldens for `uccnc_legacy` and `philips_legacy` are recorded and listed in `BASELINE.md`, including `--inches` rows and arc fixtures
Exit criteria:
- [ ] For both posts, on 27.1-dev, output is byte-identical to every golden listed for it in `BASELINE.md`
- [ ] RULE-002 and RULE-007 (UCCNC branch), RULE-047 (uccnc) and RULE-001 (philips) each have a named passing test
- [ ] Contract test passes for both pairs; SHA-256 check as in Phase 1; full CAMTests: no new failures

#### Phase 6 — Non-G-code outputs: nccad, rml
Command: /code-modernization:modernize-transform
Modules: Path.Post.scripts.nccad_legacy_post, Path.Post.scripts.rml_legacy_post
Scale: S
Risk: High. (1) Under `WrapperPost` today, nccad returns the filename `-` instead of its output (`nccad_legacy_post.py:136`), and rml writes a file literally named `-` and returns `None` (`rml_legacy_post.py:53-55`). Both were marked preserve-quirk, but neither has a rule card, and it is unclear what "byte-identical" means for a post whose output is the string `-`. Mitigation: this phase stays **blocked** until Q2 is ticked. (2) nccad freezes `FileName` at import time (`nccad_legacy_post.py:67-76`), and rml truncates to device units (RULE-026). Mitigation: fresh module per export in the harness, plus named tests.
Entry criteria:
- [ ] Q2 in §7 is ticked with a decision for each of nccad and rml: port with the quirk preserved, port with an approved deviation, or stay legacy-only
- [ ] Rule cards for "nccad returns the filename" and "rml writes a file named `-`" exist in `BASELINE.md` or `BUSINESS_RULES.md` (re-run `/code-modernization:modernize-extract-rules freecad-cam`)
- [ ] Every Phase 1 exit criterion is ticked
- [ ] The first slice is `nccad`; it passes all of its goldens before `rml` is started
- [ ] For each post being ported, goldens are recorded and listed in `BASELINE.md`, including the file side effect (name, bytes) as well as the returned value
Exit criteria:
- [ ] For each post ported, on 27.1-dev, both the returned value and any written file are byte-identical to the goldens listed in `BASELINE.md`
- [ ] RULE-020 (nccad) and RULE-024 through RULE-027 (rml) each have a named passing test
- [ ] Contract test passes for each ported pair; SHA-256 check as in Phase 1; full CAMTests: no new failures

## 4. Business Walkthroughs

Only one of the four persona flows in `topology.json` passes through the code this plan touches, and in that flow only step 4 changes. The other three flows are listed so approvers can see they are untouched.

**Export G-code for the machine** (persona: CNC machine operator)

| Step | What happens, in business terms | Legacy modules | Replaced by |
|---|---|---|---|
| 1 | The operator starts Post Process on a finished job | `Path.Post.Command`, `Path.Post.Gui.DlgPostProcess` | Unchanged |
| 2 | The system finds the post the operator (or the job, or the machine file) named | `Path.Post.Processor`, `Path.Preferences`, `Machine.models.machine` | Unchanged. `<name>_legacy` resolves as today; the new name `<name>` resolves to the new post |
| 3 | Operations and tool changes are put in cutting order | `Path.Post.PostList`, `Path.Base.MachineState` | Unchanged |
| 4 | The post writes the job in the dialect the machine understands | `Path.Post.scripts.<name>_legacy_post` (13 scripts), `Path.Post.UtilsExport`, `Path.Post.UtilsArguments` | A new `<name>_post.py` **beside** each legacy script: Kinetic in Phase 1; dynapath, fablin, jtech, wedm in Phase 2; dynapath_4060, fangling in Phase 3; estlcam, rrf in Phase 4; uccnc, philips in Phase 5; nccad, rml in Phase 6. The bytes are identical to the legacy output |
| 5 | The G-code file is saved for the machine | `Path.Post.Utils`, G-code files | Unchanged |

The operator sees no difference. A job saved with `uccnc_legacy` produces the same file it always did. A job that picks `uccnc` gets the same bytes from the maintainable version.

| Flow (persona) | What happens | Legacy modules | Replaced by |
|---|---|---|---|
| Set up a machining job (CNC machinist) | Create the job from a template, add stock and a setup sheet, pick tools | `Path.Main.Gui.JobCmd`, `Path.Main.Job`, `Path.Main.Stock`, `Path.Tool.Controller`, … | Not in scope (unchanged) |
| Generate a toolpath (CNC machinist) | Add a pocket or profile; the area engine computes the path; a dressup is applied | `Path.Op.Pocket`, `App/Area`, `libarea/clipper`, `Path.Dressup.Tags`, … | Not in scope (unchanged) |
| Check a job before cutting (shop supervisor) | Simulate material removal, run the sanity report | `Path.Main.Gui.SimulatorGL`, `Path.Main.Sanity.Sanity`, … | Not in scope (unchanged) |

## 5. Behavior Contract

**Contract, in one line:** for every post in scope, every fixture and every option-matrix row recorded in `analysis/freecad-cam/BASELINE.md`, the new post's output on 27.1-dev equals the legacy script's output on 27.1-dev **byte for byte**, with a frozen clock and a freshly loaded legacy module. The goldens are the regression suite. Every one of the 97 rules is covered through them, and every one of the ~30 confirmed defects is a **preserve-quirk**: it is reproduced now and fixed later in a separate upstream bug (RULE_REVIEWS).

The 12 **P0 rules** below must each also have a named test that passes before their phase ships:

| Rule | What must stay true | Source | Confidence | Phase(s) |
|---|---|---|---|---|
| RULE-001 | `PostUtils.fmt`: only `'G21'` is metric; any other units string divides by 25.4; `%.*f` rounding on binary floats | `Path/Post/Utils.py:311-317` | High | 3 (dynapath_4060), 5 (philips) |
| RULE-002 | F is converted to per-minute and written only on non-rapid moves with F > 0; whether it repeats follows each post's repeat flag | `KineticNCBeamicon2_legacy_post.py:397-414`; `uccnc_legacy_post.py:611-625` | High | 1, 5 |
| RULE-003 | Tapping G84/G74: F = pitch × S from the same command; with no S, the bare pitch is written; S is removed | `dynapath_4060_legacy_post.py:408-434` | Medium, **confirmed by a person** (2026-10-15: "keep current behavior") | 3 |
| RULE-004 | Dynapath I/J become absolute (prev X/Y + offset); K is never written; the G71 → ÷25.4 quirk is kept | `dynapath_4060_legacy_post.py:490-511` | High | 3 |
| RULE-005 | Estlcam expands G81/G82/G83 to G0/G1 moves with the 5%-of-Q re-entry, the `.2f` drill feed, the R<Z error comment, and the G91 branch that can never run | `estlcam_legacy_post.py:499-631` | High | 4 |
| RULE-006 | RRF: F in mm/min at the set precision, dropped on rapids and when ≤ 0; fixed word order X Y Z A B C U V W I J K F S T Q R L P | `rrf_legacy_post.py:544-567` | High | 4 |
| RULE-007 | Lengths converted and rounded; Kinetic `--inches` forces 4 decimals; UCCNC I/J/K not converted; A/B/C converted as lengths | `uccnc_legacy_post.py:609-643`; `KineticNCBeamicon2_legacy_post.py:423-434` | High | 1, 5 |
| RULE-008 | wedm relative mode: deltas from the tracked position, which resets to 0,0,0 on every `parse()`; zero deltas dropped for G0/G1 only | `wedm_legacy_post.py:504-532` | High | 2 |
| RULE-033 | RRF drill: R<Z is rejected with a comment; retract to the start Z under G98 when it is above R; `SUPPRESS_COMMANDS` grows across exports (see Q3) | `rrf_legacy_post.py:692-723` | High | 4 |
| RULE-047 | `cannedCycleTerminator`: G80 is inserted on any non-XY parameter change, a retract-mode change, a non-drill command, or the end of the path | `Path/Post/Utils.py:382-482` | High | 1, 2 (dynapath), 3 (dynapath_4060), 4, 5 (uccnc) |
| RULE-048 | FangLing: M07 + G4 P1 on rapid→cut, M08 on cut→rapid; the transition state resets per operation; Adaptive rewrites hide relights | `fangling_legacy_post.py:378-392` | High | 3 |
| RULE-049 | JTech: M03 + `G4 P0.255` (the `'255'` ms default) on rapid→cut, M05 on cut→rapid; no M03 for a path that starts with a cut | `jtech_legacy_post.py:307-313` | High | 2 |

**Blockers from confidence:** none remain. RULE-003 is the only P0 rule below High confidence, and its SME question was answered by a person in `RULE_REVIEWS.md`. All 36 reviewed rules are `confirmed`. None is marked `wrong` or `discuss`.

**Not yet pinnable (blocks Phase 6):** the two defects the reviewer named without a rule card, "nccad returns the filename" (`nccad_legacy_post.py:136`) and "rml writes a file named `-`" (`rml_legacy_post.py:53`). See Q2.

## 6. Validation Strategy

| Technique | What it proves | Phases |
|---|---|---|
| **Dual-execution diff** (primary) | The legacy script and the new post run on the same 27.1-dev `FreeCADCmd`, with the same job fixture, the same arguments and a frozen clock, and their outputs are compared byte for byte. The legacy side is always freshly loaded (Q3). Goldens recorded on 1.1.4 are kept only as a cross-check (Q6) | 1–6 |
| **Characterization tests** | The goldens are committed as `CAMTests/Test<Name>Post.py` unit tests in the style of upstream `TestGrblPost`/`TestLinuxCNCPost`, so CI keeps enforcing equivalence after this pass. Each P0 rule and each named quirk gets its own test | 1–6 |
| **Contract tests** | (a) Factory: `<name>_legacy` → `WrapperPost` over the unchanged script, and `<name>` → `<name>.title()` instance. (b) SHA-256 of every off-limits file still matches `BASELINE.md`. (c) The `CMakeLists.txt` diff only adds lines. (d) The new post loads under `Path.Preferences` post classification (`Preferences.py`) | 1–6 |
| **Property-based tests** (seeded random, so no new dependency) | Number formatting matches: for thousands of random values × units × precisions, the new post's formatter equals the legacy one (`PostUtils.fmt`, `format()`, `str(round(v,5))`, RML truncation). This is where the earlier upstream ports broke (PREFLIGHT Answer 4) | 1, 3, 5, 6 |
| **Two-exports-in-a-row test** | Records what the legacy script emits on a second export in the same session (`LINENR`, `SUPPRESS_COMMANDS`, one-way flags) and checks the new post against the reference state chosen in Q3 | 1, 2, 4 |
| **Manual UAT** (optional, per Q8) | A machine owner dry-runs one new-post file on the real controller. Byte equality already proves equivalence, so UAT only adds confidence for the posts with no prior tests and unusual output (philips, nccad, rml) | 5, 6 |

The harness runs outside the source tree (`modernized/freecad-cam/`). New files enter `src/Mod/CAM` only as additions.

## 7. Open Questions

Tick each box to record a decision. Q1, Q3, Q4, Q5, Q6, Q7 and Q8 gate Phase 1. Q2 gates Phase 6.

- [x] **Q1 — Scope is 13, not 14.** `snapmaker_legacy_post.py` is already a `PostProcessor` subclass with an alias (`:239,860`). *Recommendation:* exclude it from this pass, and do not add a `snapmaker_post.py`. **Decision (approver, 2026-10-14):** Accepted: exclude snapmaker.
- [x] **Q2 — nccad and rml (gates Phase 6).** Under `WrapperPost` today, nccad's output is the string `-`, and rml writes a file named `-` and returns `None`. The reviewer chose preserve-quirk, but neither defect has a rule card. Decide for each post: (a) port and reproduce the defect, including the stray file; (b) port with the defect fixed, recorded as an approved deviation (this conflicts with "byte-identical, quirks included", so it needs your explicit sign-off); or (c) leave it legacy-only for this pass. *Recommendation:* (c) for both, because a byte-identical copy of a post that emits no usable output adds nothing. Either way, re-run `extract-rules` so the two defects get cards. **Decision (approver, 2026-10-14):** (c) legacy-only for both this pass.
- [x] **Q3 — Which legacy run is the reference?** `WrapperPost` loads a script once, so `LINENR`, `SUPPRESS_COMMANDS` and one-way flags carry over between exports and between sections. *Recommendation:* the reference is the **first export from a freshly loaded module**. Second-export drift is recorded in `BASELINE.md` as a known legacy behavior that the new post does not reproduce. **Decision (approver, 2026-10-14):** Accepted: first export from a freshly loaded module.
- [x] **Q4 — Timestamps and versions in headers.** *Recommendation:* the harness freezes the clock and the reported version for both sides, so the contract stays fully byte-identical with **no** "equal except header" exclusion. If some header line cannot be frozen, it comes back to you as a named exclusion. **Decision (approver, 2026-10-14):** Accepted: freeze clock and version.
- [x] **Q5 — The one shared-file edit.** Each phase adds lines to `src/Mod/CAM/CMakeLists.txt` (install list and `Tests_SRCS`). This is a CMake list edit, not C++ and not the framework. Confirm it is allowed. **Decision (approver, 2026-10-14):** Allowed.
- [x] **Q6 — Golden runtime.** PREFLIGHT planned goldens on 1.1.4 with the verdict on 27.1-dev. The 27.1-dev `FreeCADCmd` now exists in `src-freecad/.pixi/envs/default/bin/`; its test run is still a Phase 1 entry criterion. *Recommendation:* record the goldens on 27.1-dev with the legacy scripts, so both sides run on the same core, and keep 1.1.4 output only as a cross-check. **Decision (approver, 2026-10-14):** Accepted: goldens on 27.1-dev.
- [x] **Q7 — Selectable names.** Each port appears in the post chooser as `<name>` beside `<name>_legacy` (for example `uccnc` and `uccnc_legacy`, or `KineticNCBeamicon2` with class `Kineticncbeamicon2`). Confirm the naming, and confirm that defaults and blacklists stay unchanged. **Decision (approver, 2026-10-14):** Confirmed; defaults and blacklists unchanged.
- [x] **Q8 — What "shipped" means.** In this plan a phase ships when its new files are ready under `modernized/` with all exit criteria ticked. Confirm whether landing them in `src/Mod/CAM` (and any upstream pull request) is a separate step you will authorize, and whether manual UAT on a real machine is required for any post. **Decision (approver, 2026-10-14):** Shipped = ready under modernized/; landing in src/Mod/CAM is a separate step I will authorize; no machine UAT for the pilot.
- [x] **Q9 — Follow-up upstream bugs (does not gate).** About 30 confirmed defects are preserved by design. Confirm they are filed upstream after the port, and are not fixed in this pass. **Decision (approver, 2026-10-14):** Confirmed.
- [x] **Q10 — Out-of-scope security findings (does not gate).** SEC-001 and SEC-002 (path-handling issues in post-processor loading, to be reported upstream; detail withheld in this public copy) live in the off-limits factory. *Recommendation:* send them to `/code-modernization:modernize-harden freecad-cam` as a separate upstream fix. **Decision (approver, 2026-10-14):** Confirmed.

## 8. Approval Block

```
Approved by: Evaluation tester (acting as approver)  Date: 2026-10-14
Approval covers: Phase 1 only
```

After approval, the next step is Phase 1: `/code-modernization:modernize-transform freecad-cam` for `Path.Post.scripts.KineticNCBeamicon2_legacy_post`.
