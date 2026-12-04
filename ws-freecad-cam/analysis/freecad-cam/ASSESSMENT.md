# Assessment — freecad-cam

Assessed: 2026-10-14 · Source: `legacy/freecad-cam` → `~/workspace/modernization-eval/src-freecad/src/Mod/CAM` (FreeCAD 27.1-dev, shallow clone `3843147`)
Tools: scc 4.1.0 (inventory, complexity), Python `ast` (doc coverage), three analysis subagents (structure, debt, security), spot-checked by hand.

## Executive Summary

`freecad-cam` is the FreeCAD CAM workbench. It is a desktop Python/C++ module that turns 3D models into machining toolpaths and post-processes them into machine-specific G-code. It holds **162.8K lines of logic code** (128K Python, 33K C++/C, plus CMake), not counting about 600K lines of translations, icons and data, and has a substantial test suite (133 test modules, about 2,100 test methods). Overall risk is **moderate**. The workbench is actively maintained upstream, but its post-processor layer carries heavy copy-paste debt: 28% of the lines in the 14 target legacy posts are repeated across three or more scripts, mutable module globals leak state between exports, and 8 of the 14 targets have no output tests. Recommendation: **Refactor** the legacy posts onto the existing `Path.Post.Processor` framework one post at a time, through `transform`. **Capture golden G-code before any port**, because the framework's line-numbering, precision and header conventions differ from every legacy script.

## System Inventory

| Language | Files | Code lines | scc complexity |
|---|---|---|---|
| Python | 506 | 128,296 | 23,566 |
| C++ | 73 | 28,278 | 6,337 |
| C++ / C headers | 61 | 4,668 | 87 |
| CMake | 7 | 1,549 | 30 |
| **Logic subtotal** | **647** | **162,791** | **30,020** |
| Qt translations (.ts) | 41 | 552,362 | — |
| SVG icons, CSV, XML, JSON, Markdown | 199 | 56,544 | — |
| **All (scc)** | **887** | **771,697** | |

**Most complex files (scc):**

| File | Lines | Complexity |
|---|---|---|
| `libarea/clipper.cpp` (vendored Clipper) | 5,176 | 1,624 |
| `App/Area.cpp` | 4,316 | 826 |
| `libarea/Adaptive.cpp` | 4,626 | 730 |
| `Path/Post/Processor.py` | 4,055 | 617 |
| `Path/Op/SurfaceSupport.py` | 2,747 | 495 |
| `Path/Op/Flute.py` | 2,324 | 469 |
| `Path/Main/Gui/Job.py` | 2,182 | 447 |
| `Path/Op/Surface.py` | 2,585 | 417 |
| `Path/Op/Waterline.py` | 2,483 | 392 |
| `Machine/ui/editor/machine_editor.py` | 2,457 | 386 |

**Technology fingerprint**

- **Runtime and frameworks:** Python `>=3.13,<3.14`, Qt 6.11 / PySide6, OpenCASCADE 8.0 (`src-freecad/pixi.toml:47,58,59,61`). pybind11 modules `tsp_solver` and `surface_generator` (`App/CMakeLists.txt:140-171`). Optional externals are OpenCamLib (`ocl`) and CAMotics.
- **Build:** CMake ≥ 3.22 driven by pixi (conda-forge, `pixi.lock`). Module build file `src/Mod/CAM/CMakeLists.txt` holds the install lists and `Tests_SRCS`, which generates `CAMTests/cam_test_modules.py`. CI runs on GitHub Actions (`sub_buildPixi.yml`, `sub_buildUbuntu.yml`) and takes about 1 h.
- **Data stores:** no database. State lives in FreeCAD documents (`.FCStd`, zipped XML with Python proxy state). The rest is files:
  - ToolBits and libraries: `.fctb`/`.fctl` JSON and YAML under `Tools/`, plus the asset store in `Path/Tool/assets`
  - Machine configs: `.fcm` JSON, loaded by `MachineFactory` (`Machine/models/machine.py:1809`)
  - User preferences: default post, blacklist, `PostProcessorArgs`
- **Integration points:**
  - **Post-processors are loaded by name** from `*_post.py` on a search path (`Path/Preferences.py`; `Path/Post/Processor.py`).
  - G-code importers: `gcode_pre.py`, `opensbp_pre.py`, `slic3r_pre.py`.
  - MTConnect HTTP import (`Machine/ui/mtconnect_import_dialog.py`).
  - Smoothie TCP upload (`smoothie_post.py`).
  - CAMotics subprocess.
- **Tests:** 133 `Test*.py` files with about 2,098 `def test` methods, 33 of them post-related.
  - Among the 14 target legacy posts, only KineticNCBeamicon2 and snapmaker have dedicated tests. Five more appear only in `TestLegacyPostRetractMode.py`.
  - dynapath_4060, fablin, fangling, jtech, nccad, philips, rml and wedm have **no output tests**.
- **Documentation:** 113 of 493 Python files (22.9%) have a module docstring. Architecture docs exist: `Roadmap/` with ADRs and epics, including `Roadmap/Epics/ImprovePostprocessors.md`, which describes exactly this migration.

## Architecture at a Glance

The domain diagram is in `ARCHITECTURE.mmd` (Mermaid, 40 edges).

| # | Domain | Main files | Responsibility |
|---|---|---|---|
| 1 | C++ App core + libarea | `App/*`, `libarea/*` | `Path.Command`/`Path.Path` types, toolpath features, `Path.Area` offsetting, Voronoi, Clipper/Adaptive, `tsp_solver` |
| 2 | PathSimulator | `PathSimulator/App`, `PathSimulator/AppGL` | Voxel and OpenGL cutting simulation |
| 3 | C++ Gui | `Gui/*` | View providers, processor chooser, `.ui` resources |
| 4 | Bootstrap & Python core | `Init*.py`, `Path/{__init__,Log,Geom,Preferences,GuiInit}.py`, `PathScripts/*` | Workbench registration, post search paths and classification, legacy `PathUtils` helpers |
| 5 | Base & Generators | `Path/Base/*`, `Path/Base/Generator/*` | Pure command generators (drill, helix, tapping, toolchange, surface_*), `MachineState`, SetupSheet |
| 6 | Main | `Path/Main/*` | Job, Stock, Workplane, Sanity report, simulator UIs |
| 7 | Operations | `Path/Op/*` | `ObjectOp` and about 25 strategies (Profile, Pocket, Adaptive, Surface, Waterline, ...) |
| 8 | Dressups | `Path/Dressup/*` | Path rewriters (Tags, Dogbone, Boundary, LeadInOut, ...) |
| 9 | Tool | `Path/Tool/*`, `Tools/*` | ToolController, ToolBit/shape model, asset store, library, feeds and speeds |
| 10 | **Post** | `Path/Post/*`, `Path/Post/scripts/*` | Job → G-code. Includes the factory, `PostList` ordering, `export()` (args) and `export2()` (machine) pipelines, and the `WrapperPost` adapter for legacy scripts |
| 11 | Machine | `Machine/models/*`, `Machine/ui/*` | Machine kinematics/output dataclasses, machine editor, MTConnect import |
| 12 | Tests | `CAMTests/*`, `TestCAM*.py` | Unit and regression tests, `.FCStd` fixtures |

**How a post plugs in.** `PostProcessorFactory.get_post_processor(job, name)` (`Processor.py`) loads `{name}_post.py` from the search paths and looks for a class named `name.title()`. If it finds one, it returns an instance of that `PostProcessor` subclass, which is how refactored posts such as `grbl_post.py` are built. If not, it wraps the module in `WrapperPost` (`:3963`), which calls the script's module-level `export(objects, "-", args)` once per output section.

**Three cycles.** Main↔Post (`Job.py:25` / `Processor.py:2150`), Machine↔Post (`machine_editor.py:42` / `Processor.py:55`), and the refactored posts↔framework.

**`Path/Post/Utils.py:28,32` imports GUI modules at module level.** As a result, every legacy post carries a Qt dependency.

**Dangling references (outside the slice):** `freecad.deprecation` (`Path/Log.py:25`), the CMake-generated `CAMTests.cam_test_modules`, the compiled modules `PathApp`, `PathGui`, `PathSimulator`, `CAMSimulator`, `area`, `tsp_solver` and `surface_generator`, `lazy_loader`, the optional `ocl` and `camotics`, and other FreeCAD workbenches (Part, Draft, Mesh). Also, 12 legacy-post `TOOLTIP` texts give usage examples under module names that don't exist (e.g. `UCCNC_post`, `FangLing_post`, `delta_4060_post`).

**Scope correction.** `snapmaker_legacy_post.py:239` already defines `class Snapmaker(PostProcessor)` with a `Snapmaker_Legacy` alias (`:860`). It is a class-based post with a "legacy" name, so the true port scope is **13 scripts**, not 14.

## Production Runtime Profile

**No telemetry available.** This is a desktop application with no APM, batch logs or runtime exports. The nearest substitute is dual-run timing of legacy and ported posts during `verify`. That needs the 27.1-dev build, which the human started (see PREFLIGHT.md).

## Technical Debt (top 10 by remediation value)

| # | Debt | Evidence | Impact | Remediation |
|---|---|---|---|---|
| 1 | **Legacy posts are copy-paste forks.** A linuxcnc family of 7 (KineticNC, jtech, wedm, fangling, dynapath, dynapath_4060, fablin) and a grbl pair (estlcam, rrf) | `export()` similarity to `linuxcnc_legacy_post.py`: 0.59–0.81. `processArguments()` 0.82–0.92 in 6 scripts (e.g. `KineticNCBeamicon2_legacy_post.py:148-192`). 2,053 of 7,203 lines (28%) appear in at least 3 scripts | Every fix is made 7–11 times, and the copies have drifted | Port each family as thin `PostProcessor` subclasses overriding `init_values`/`init_argument_defaults`, as in `grbl_post.py:58-185` |
| 2 | **Module globals leak between exports and between sections.** `WrapperPost` loads the script once despite its "Dynamically reload" docstring | `Processor.py:3973-3977,3991,3998-4002`. `LINENR` is never reset (`KineticNCBeamicon2_legacy_post.py:124,315`). One-way flags (`:164-182`). 247 `global` statements in 11 scripts. Tests hide this with `reload()` (`TestKineticNCBeamicon2LegacyPost.py:67`) | Output depends on session history, so a golden from a fresh module ≠ what users get on the 2nd export | SME decides which behaviour is the reference (fresh per export is recommended). Record goldens from a reloaded module and add a two-exports-in-a-row test |
| 3 | **Non-deterministic or import-frozen headers** | `now` computed at import in 8 scripts (e.g. `uccnc_legacy_post.py:291`, `wedm_legacy_post.py:62`). nccad freezes `FileName` at import (`nccad_legacy_post.py:67-76`). Different date formats (`philips_legacy_post.py:251` vs `Processor.py:1330`). Hard-coded `VERSION = "0.0.4"` (`uccnc_legacy_post.py:49`) | Byte-identical headers are impossible without a fixed clock | Freeze or mask the clock in the harness. Agree an "equal except timestamp line" rule up front |
| 4 | **Line-numbering rules differ per script** | Pre-increment from N110 (`KineticNCBeamicon2:315`). `N%04d` with no space (`dynapath_4060:325`). `LINEINCR` (`estlcam:86`, `rrf:80`). `N{:03d}` (`uccnc:545-552`). philips numbers blocks and skips blanks (`philips:335-360`). Framework uses a single `itertools.count` (`Processor.py:1360-1405`) | The main source of byte diffs | Override line-number formatting **inside each new post** (the framework is off-limits in this pass, per PREFLIGHT Answer 5) |
| 5 | **Precision and number formatting are inconsistent** | One `PRECISION` covers axes and feed (`dynapath_4060:345,430`). `--inches` forces 4 decimals (`KineticNC:182`). nccad uses `str(round(v,5))`, F×10, and no unit conversion (`nccad_legacy_post.py:111-116`). Framework splits axis, feed and spindle (`Processor.py:721-750`) | Feed values diverge | Map legacy precision to all three framework precisions for each post. nccad needs a custom formatter |
| 6 | **Broken output contract under WrapperPost** | nccad returns `filename` ("-") instead of G-code (`nccad_legacy_post.py:136`). rml opens `filename` for writing and returns None (`rml_legacy_post.py:53-55`). dynapath_4060 renames user document objects during export (`:252-253`) | Wrong output or data mutation today. Byte-identical porting would preserve the bugs | SME decides. Fix in the port and record each one as an approved deviation |
| 7 | **Swallowed or broad exceptions** | Bare `except` (`KineticNCBeamicon2_legacy_post.py:189`, `Processor.py:1544`). 307 `except Exception` and 16 `except: pass` workbench-wide, the worst in `Path/Main/Gui/Job.py` (e.g. `:430`). Debug `print("here")` (`KineticNC:186`, `wedm:235`) | Bad post arguments silently give empty output | Use the framework's argument handling. Narrow the handlers in the hotspots |
| 8 | **`Processor.py` is a god class** | `PostProcessor` spans `:397-3960` with 104 methods, 54 stringly-typed `self.values[...]` keys. The `.title()` naming rule forces alias hacks (`snapmaker_legacy_post.py:858-860`). Empty `remote_post` hook | Every post is coupled to a 4K-line base | Later: typed config, pipeline stages, explicit registry. **Out of scope this pass** |
| 9 | **Duplicate surface implementations** | `PlanarSurface.py:27` says it replaces Surface and Waterline, which (with SurfaceSupport, about 7.8K lines) are still registered (`InitGui.py:251-255`). About 467 duplicated lines between Surface and Waterline | Superseded code is still maintained | Add document migration to PlanarSurface, then remove the old ops |
| 10 | **Legacy shims and GUI god classes** | `PathScripts/` labels itself legacy (`PathScripts/README.md`) but is imported 87 times. Job TaskPanel `Path/Main/Gui/Job.py:822-2156` (60 methods). `MachineEditorDialog` `machine_editor.py:332-2457` (54 methods). Commented-out code in 3 legacy posts | Ownership is confusing and the GUI is hard to test | Move users to `Path.Base.Util`. Split the panels by tab |

**Port-difficulty grouping (13 scripts):**

| Group | Scripts | Port approach |
|---|---|---|
| linuxcnc-like family | KineticNC, jtech, wedm, fangling, dynapath, dynapath_4060, fablin | Mostly config overrides on the base (dynapath_4060 and fangling have heavier `parse()` changes) |
| grbl-derived pair | estlcam, rrf | Translate drill cycles, track current X/Y/Z |
| Moderately bespoke | uccnc | |
| Fully bespoke | philips | Block numbering, Y/Z swap, radius arcs |
| Fully bespoke, non-G-code | nccad, rml | HPGL-like output |

## Security Findings

No credentials were found, so there is no `SECRETS.local.md`. Every finding was confirmed by reading the code. Threat model: a user opens an untrusted `.FCStd`, toolbit, machine file or G-code file.

> **Redacted in this public copy.** The original table listed 13 findings (SEC-001 to SEC-013) with CWE numbers, descriptions and `file:line` pointers: 2 rated High, 3 Medium, 7 Low and 1 Info. None has been reported upstream yet, so the table is withheld. The highest-rated one is a path-handling issue in post-processor loading, to be reported upstream.

Checked and not vulnerable:
- The post blacklist is `json`/`literal_eval`, not `eval`.
- Every `subprocess` call uses an argument list (no shell).
- YAML is always loaded with `safe_load`.
- There is no pickle.

Dependencies cannot be audited: there is no manifest, and packages come unpinned from the FreeCAD bundle (`pixi.lock` at repo level).

**Relevance to the port.** The two High findings live in the post-processor factory, which the port depends on but which is off-limits this pass. Route them to `/code-modernization:modernize-harden freecad-cam` as a separate upstream fix. New post scripts add no attack surface beyond what `grbl_post.py` already has.

## Documentation Gaps (top 5)

1. **How to write or port a post on the refactored framework.** `Roadmap/Epics/ImprovePostprocessors.md` itself names this missing: which `PostProcessor` methods to override, `init_values` vs `init_argument_defaults`, the `name.title()` class rule and its alias workaround.
2. **The two export pipelines.** `export()` (args-driven, `Processor.py:2930`) and `export2()` (machine-driven, `:2835`) are selected implicitly by whether the Job has a `Machine` (`Path/Post/Command.py:213-281`). Their stage order is documented only in code comments, and `POST_TYPE` defaulting to `"legacy"` (`Preferences.py`) misclassifies class-based posts such as grbl.
3. **Legacy-post state semantics.** Nothing documents that `WrapperPost` calls `export()` once per section on a module loaded once, so line numbers and flags carry over (debt #2). Tests mask it with `reload()`.
4. **The per-post output dialect.** For each legacy post, nothing records line-number format, precision rules, header contents and machine quirks such as philips's Y/Z swap and radius arcs, nccad/rml's non-G-code output, and the dynapath_4060 renaming. `GCode-description.md` covers only the generic command set, with "???" entries, and the `TOOLTIP` usage examples cite module names that don't exist.
5. **Postable/PostList placement contract.** `Postable.__getattr__` returns an identity Placement once a path is placed (`PostList.py:91-142`), which is what stops legacy `getPathWithPlacement` calls from applying placement twice. That is invisible, critical behaviour for any port.

## Relative Scale

| Measure | Value |
|---|---|
| KSLOC (logic code: Python, C/C++, CMake) | 162.8 |
| Complexity index (2.94 × KSLOC^1.10) | **≈ 796** |
| Complexity per KSLOC (scc) | 184 |
| Port scope (13 legacy posts) | 6,343 physical lines (7,203 incl. snapmaker) |

The index is a **relative size measure for ranking this system against others**. It is **not a timeline or a cost**: it assumes human-team productivity and does not apply to agentic modernization. The scc schedule and dollar lines were ignored on purpose. The work actually in scope is a small slice: 13 scripts, about 4% of the logic code.

## Recommended Modernization Pattern

**Refactor** → `/code-modernization:modernize-transform freecad-cam` (one post per run).

The workbench as a whole is healthy, actively developed upstream, and already on a current stack (Python 3.13, Qt 6, OCCT 8). Neither a platform move (uplift) nor a rebuild (reimagine) is warranted. The debt that matters for this goal is concentrated in 13 self-contained `*_legacy_post.py` scripts, and the target framework already exists in the same tree with nine worked examples.

That makes this a piece-by-piece rewrite of each script into a thin `PostProcessor` subclass. Each new `<name>_post.py` sits **alongside** its untouched legacy script, so saved jobs and preferences that reference `<name>_legacy` keep working. Every quirk the framework doesn't support is handled inside the new post script, never in `Processor.py`.

Suggested order:
1. **First port: KineticNCBeamicon2.** It is closest to linuxcnc (0.81 similarity) and already has tests.
2. Then the rest of the linuxcnc family.
3. Then estlcam and rrf, off `grbl_post.py`.
4. uccnc and philips last.
5. nccad and rml (non-G-code) go to the human: either a bespoke override or remain legacy-only.

**Before transforming:**
- Run `/code-modernization:modernize-map freecad-cam` (next).
- Run `/code-modernization:modernize-extract-rules freecad-cam` to pin each post's output dialect.
- Record golden G-code on the 1.1.4 runtime from freshly reloaded modules with a fixed clock.

**Decisions for the human:**
- Whether to preserve the global-state leakage, the nccad and rml output bugs, and the dynapath_4060 renaming (debt #2 and #6).
- Whether the port counts as equal when only the timestamp line differs (debt #3).

---

## Confidence & Gaps

- **Spot-checked by hand:**
  - The factory's `.title()` naming rule, and two pointers behind the withheld security findings (redacted in this public copy)
  - snapmaker being class-based (`:239,860`)
  - nccad returning `filename` (`:136`)
  - `WrapperPost` loading the script once (`Processor.py:3973-4002`)
- **Not verified:**
  - Similarity ratios and duplication percentages come from an `ast`/difflib pass by a subagent (±5%).
  - No post was executed in this step.
  - libarea and the AppGL simulator were not audited line by line.
  - CAMTests coverage was counted, not measured.
