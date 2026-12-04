# Port playbook: legacy post script → class-based post (from the Phase 1 pilot)

Pilot: `KineticNCBeamicon2_legacy_post` → `KineticNCBeamicon2_post.Kineticncbeamicon2`. Written 2026-10-14. The evidence is in `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/TRANSFORMATION_NOTES.md`.

## Recipe that worked

1. **Run on 27.1-dev with a UTF-8 locale.** Use `LC_ALL=en_US.UTF-8 PYTHONIOENCODING=utf-8 FreeCADCmd …`. Under the default ASCII locale, the full `TestCAMApp` run dies with a `UnicodeEncodeError`.
2. **Record the goldens through the real user path.** Call `PostProcessorFactory.get_post_processor(job, "<name>_legacy")`, which returns a fresh `WrapperPost`, so the module is freshly loaded (Q3). Set the module's clock global (`now` in Kinetic) to a frozen instant (Q4), then call `export()`. Serialise every section with a `=== section: <name> ===` frame, and write a `(None)` marker for a `None` section. Record twice and require identical bytes.
3. **Fixtures.**
   - Only `boxtest.fcstd` (jobs `Job`, `Job001`) and `dressuptest.FCStd` (`Job`) contain jobs. `Drilling_1.FCStd`, `test_holes00.fcstd`, `test_adaptive.fcstd`, `test_geomop.fcstd` and `test_profile.fcstd` contain **no Job**.
   - For the branches the stock fixtures never reach, replace the boxtest `Profile` operation's `Path` with a synthetic command list, and set `Label` and `CoolantMode`. Add one variant with `SplitOutput` and order by `Operation` to get several sections.
   - `FreeCAD.openDocument` returns the document that is already open for the same file, so open one fixture at a time.
4. **Option matrix.** One row per argparse flag, plus the combinations a rule names, plus one invalid-argument row (each section returns `None`).
5. **The new post.**
   - Subclass `PostProcessor` directly. The machine-based posts (`Linuxcnc`, `Grbl`) target `export2()` and cannot express a legacy dialect through overrides.
   - Override `init_arguments` (return the dialect's parser) and `export()`.
   - In `export()`, keep the `WrapperPost` order: tilt refusal → `_buildPostList()` → placement (with the `item.data["placed"]` handshake) → parse arguments → one writer per export, called once per section.
   - Reuse the framework helpers the legacy called (`cannedCycleTerminator`, `activeForOp`, `coolantModeForOp`, `getPathWithPlacement`, `findParentJob`, FreeCAD `Units`) rather than re-deriving the numbers.
6. **Carry the state the legacy kept across sections within one export** (line numbers, unit mode), and nothing across exports.
7. **Tests.** Every golden is replayed against the new post, and each test fails when a golden or the oracle is missing. Add named rule tests that run against both the legacy oracle and the new post (a mixin), dual-run tests for placement, tilt and blank commands, factory contract tests, a SHA-256 check of the off-limits files, and a seeded number-format property test. Finish with a canary.
8. **Decide with `compare.py`** over `analysis/freecad-cam/equivalence/cases.json`.

## Runtime facts the brief did not have (they apply to every remaining port)

- **`findParentJob(postable)` returns `None`.** The `Postable` is not in its group's `.Group`, so any legacy branch keyed on the job (`MachineUnits`, `MachineName`, and so on) is unreachable through `WrapperPost`. Port the branch anyway, call the same helper, and pin it with a test that patches the lookup.
- **`Path.Command` upper-cases command names.** A branch on a lower-case name (`"message"`) is dead. Pin what actually happens, not what the source says.
- **`WrapperPost.export2()` ignores the script.** Jobs with a `Machine` never reach any legacy post. See follow-up F3 in the Kinetic notes.
- **The whole-buffer `out.strip()` idiom matters.** A block made only of blank words takes back the previous newline. Keep the whole-buffer strip; do not use a per-line `rstrip`.

## Quirks that could not go through overrides

None. Every Kinetic quirk is reproduced inside the new post. Nothing in the framework had to change.

## Differences left for a human decision (from the pilot)

The list is in the Kinetic `TRANSFORMATION_NOTES.md`, "Differences … for the approver to decide":
- the header names the legacy script
- the help and tooltip text
- the tilted-plane error text
- console prints
- second-export drift

Expect the same five for every port. Consider deciding them once for all 13.
