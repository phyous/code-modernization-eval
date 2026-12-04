# Preflight — freecad-cam

Run: 2026-10-14 (headless). Refreshed 2026-10-14 with the human's answers.
Target stack: FreeCAD refactored CAM post-processor framework (Python 3.10+, Path.Post.Processor), from INTENT.md.

**Where the code lives:** `legacy/freecad-cam` → `~/workspace/modernization-eval/src-freecad/src/Mod/CAM` (symlink, created by the human).

## Answers

1. **Scope**: Is this code the complete system or a slice? Who outside depends on it, and may they break?
   > 'A slice of the FreeCAD monorepo. Inbound: the CAM job export loads a post by name, and saved job files and user preferences store names like uccnc_legacy. Those names must keep working.'
2. **Build & test locally**: Can this environment build and run the tests? How long does CI take?
   > 'I am building FreeCAD 27.1-dev from this repo with pixi right now (pixi run configure-release / build-release / install-release in ~/workspace/modernization-eval/src-freecad; it takes roughly an hour; the log is ~/workspace/modernization-eval/logs/freecad-build.log). Until it finishes, use the 1.1.4 runtime only to record what the legacy posts emit. CI on GitHub Actions takes about an hour.'
3. **Bespoke build infrastructure**: Any org-specific build machinery?
   > 'pixi plus CMake, and the generated CAMTests test-module list. Nothing else.'
4. **Prior attempts**: Has anyone tried this before? What went wrong?
   > 'Upstream has already ported 9 posts this way. The usual trouble is small formatting differences: number precision, line numbering, header comments that hold dates or versions. Follow the existing ports.'
5. **Off limits**: Anything that must not change in this pass?
   > 'Every *_legacy_post.py stays unchanged, the Path.Post.Processor framework itself is not to be modified in this pass, and no C++.'

**What the answers mean for later commands**
- **Names (1):** every `<name>_legacy` post name must keep resolving to its unchanged legacy script. Each port is added **alongside** it, under a new name: `<name>_post.py` with a class `<Name>`, following the factory rule in `Path/Post/Processor.py`. Nothing is renamed or removed.
- **Proof runtime (2):** until the 27.1-dev build is installed, the 1.1.4 runtime is used **only** to record legacy output as golden files. Pass/fail of a port is judged only on the 27.1-dev build.
- **Known risk areas (4):** number precision, line numbering, and header comments holding dates or versions. `extract-rules` and `verify` must pin these; comments with dates or versions need a fixed clock or version in the harness, or a documented exclusion that the human accepts.
- **Constraint on the port (5):** if a legacy quirk can't be reproduced through the framework's existing extension points (subclass overrides, options, hooks), the quirk must be handled inside the new post script, never by patching `Path/Post/Processor.py`, `Utils*.py` or C++. If even that can't reproduce it, it becomes a difference for the human to decide on, not a framework change.

## Check 6: Scope boundary (slice of a monorepo; confirmed by Answer 1)

`src/Mod/CAM` is one module of the FreeCAD repository (root `~/workspace/modernization-eval/src-freecad`).

- **Outbound** (CAM depends on code outside it; the map won't see these): `freecad.deprecation` (`src/Ext/freecad/deprecation.py`), imported by `Path/Log.py` and `Path/Base/Language.py`. The compiled `Path` core (`src/Mod/CAM/App`, C++), with `Path.Command.Annotations`/`addAnnotations` and `tsp_solver`, which the framework needs. FreeCAD core (`FreeCAD`, `Part`, `FreeCADGui`). The CMake-generated `CAMTests/cam_test_modules.py`.
- **Inbound** (outside things that depend on CAM): no source outside `src/Mod/CAM` imports `Path.Post` or a post script. The consumers are the job export loading posts **by name**, saved `.FCStd` jobs (`Job.PostProcessor`), and user preferences (default post, blacklist, `PostProcessorArgs`).
  **Decision (Answer 1):** these names must keep working. Each `<name>_legacy` stays as it is and the new post is added beside it. `brief` carries this decision for every post.
- **New installed files:** each new `<name>_post.py`, and each new test file, must be listed in `src/Mod/CAM/CMakeLists.txt` (install list and `Tests_SRCS`, which generates `cam_test_modules.py`). That is a CMake list edit, not C++. It sits outside the framework restriction in Answer 5, but because it touches a shared build file, `brief` should name it explicitly.

## Results

| # | Check | Status | Found | Fix |
|---|---|---|---|---|
| 0 | Human answers | ✅ | All five answered (above) | — |
| 1 | Stack | ✅ | Python 506 files / 128k code lines; C++ 73 .cpp + 57 .h / 32k; 159 SVG, 67 .ui, 41 .ts, 23 .fcstd fixtures. Build: CMake + pixi. **Scope of work:** 14 legacy posts with no refactored version, 7,203 lines: KineticNCBeamicon2 477, dynapath_4060 591, dynapath 387, estlcam 634, fablin 323, fangling 489, jtech 391, nccad 136, philips 601, rml 274, rrf 775, snapmaker 860, uccnc 677, wedm 588. Only 2 have tests: `TestKineticNCBeamicon2LegacyPost`, and `TestSnapmakerPost` (which targets snapmaker_legacy). 9 earlier ports exist to copy (Answer 4) | — |
| 2 | Analysis tools | ✅ / ⚠️ | scc 4.1.0 ✅, python3 3.14.7 ✅, lizard ❌ | `pipx install lizard` (needed only for portfolio mode) |
| 3a | Build definition | ✅ | `.github/workflows/sub_buildPixi.yml` (pixi), `sub_buildUbuntu.yml` (CMake; tests via `FreeCADCmd -t 0`). Pinned Python in `pixi.toml`: `>=3.13,<3.14`; dependencies come from conda-forge via `pixi.lock`. Bespoke: only the generated CAMTests test-module list (Answer 3 confirms nothing else). CI takes about 1 h (Answer 2) | — |
| 3b | Legacy toolchain smoke test | ⚠️ (in progress) | Source is **FreeCAD 27.1-dev**; the installed runtime is **1.1.4** (Python 3.11). On 1.1.4 with four scratch shims (`freecad.deprecation` loaded from `src/Ext`, a `cam_test_modules` stub, an import-only `tsp_solver` stand-in, and the source scripts dir first in `searchPathsPost()`): TestGrblLegacyPost 8/8, TestKineticNCBeamicon2LegacyPost 4/4, TestSnapmakerPost 16/16, TestGrblPost 11/11 ✅. TestLinuxCNCLegacyPost 21/25, TestFanucLegacyPost 9/12, TestPostProcessor 72/75, TestLinuxCNCPost 3/30, TestFanucPost 7/58. Every error comes from the missing `Path.Command.Annotations`/`addAnnotations` (C++ API in 27.1-dev only). **27.1-dev build started by the human** (pixi installed at `/opt/homebrew/bin/pixi`; at refresh time the log `logs/freecad-build.log` showed the git submodule clone step, still early) | Wait for `install-release`, then re-run the CAM post suites on the 27.1-dev `FreeCADCmd`. Use 1.1.4 only to record legacy output (Answer 2) |
| 3c | Target stack smoke test | ⚠️ (in progress) | The target framework is in this same tree. On 1.1.4 it can export simple posts (grbl and snapmaker suites pass), but annotation-dependent paths can't run (as-is lines, line numbering, tapping, fanuc prefix). Proof waits on the 27.1-dev build | Same as 3b |
| 4 | Source completeness | ⚠️ | All Python imports resolve except the generated `cam_test_modules.py`, the C++ `tsp_solver`, and the sibling `freecad.deprecation`. The 27.1-dev build supplies all three. Fixtures (e.g. `CAMTests/boxtest.fcstd`) are opened via `FreeCAD.getHomePath()`; on 1.1.4 that points at the **installed** copies | On 27.1-dev, `getHomePath()` will be the build's install dir; check that its fixtures match the source |
| 5 | Optional context | ⚠️ | No telemetry (desktop app). Git is a **shallow clone with 1 commit** (`3843147`, 2026-10-14) | `git -C src-freecad fetch --unshallow` (optional) |
| 6 | Scope boundary | ✅ (decided) | A monorepo slice; the inbound names must keep working (Answer 1). The add-alongside rule is recorded above | `brief` carries the decision for each post |
| 7 | Source protected from edits | ✅ | `ws-freecad-cam/.claude/settings.json` `permissions.deny`: `Edit(/legacy/**)`, `Edit(/~/workspace/modernization-eval/src-freecad/src/Mod/CAM/**)`. Both the link and its real target are covered | A permission rule covers Claude's file tools and the shell commands it recognises, not a script that opens files itself. The hard guarantee is a read-only mount or a sandbox |

Off limits (Answer 5), enforced from here on: every `Path/Post/scripts/*_legacy_post.py`, the `Path.Post.Processor` framework (`Path/Post/Processor.py`, `PostList.py`, `Utils*.py` and friends), and all C++. The Check 7 deny rule already covers the whole CAM tree. The port's own files are written under `modernized/` first, and they land in the tree only as new files.

## Readiness

| Command | Verdict | Why |
|---|---|---|
| `assess`, `map`, `extract-rules` | **Ready** | Tools are present, the link exists, and outbound dependencies are known and listed |
| `brief` | **Ready** (after discovery) | The inbound name decision and the off-limits list are recorded |
| `transform` | **Ready-with-gaps** | Until the 27.1-dev build is installed, only legacy golden capture on 1.1.4 is possible. Equivalence for annotation-dependent paths can't be proved yet |
| `verify` | **Not ready** until the 27.1-dev build | The byte-identical proof must run old and new on the same 27.1-dev core |
| `harden` | **Ready-with-gaps** | No Python SAST tool found (`bandit`, `semgrep`); Claude-only review |
| `reimagine`, `uplift` | n/a | Not the chosen goal |

**Most important open item:** the 27.1-dev build (in progress, started by the human). Discovery can go ahead in the meantime.

**Next:** `/code-modernization:modernize-assess freecad-cam`

---
Scratch harness for 1.1.4 (shims, outside the source): `$TMPDIR/tmp.XXXXXX/run.py`
