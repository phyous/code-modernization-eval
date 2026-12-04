# Intent — freecad-cam

Recorded: 2026-10-14 (headless run; answers supplied up front, word for word)

## Goal
**transform** — rewrite piece by piece while the old system keeps running.

> Q1 What do you want to do with it? -> 'Rewrite it in a different technology, one piece at a time, while the old system keeps running: specifically, port the remaining legacy CAM post-processors (Path/Post/scripts/*_legacy_post.py that have no refactored counterpart, e.g. uccnc, rrf, snapmaker, estlcam) onto the refactored post-processor framework that grbl_post.py, linuxcnc_post.py and fanuc_post.py already use.'

## From → To
- **From:** legacy FreeCAD CAM post-processor scripts (`Path/Post/scripts/*_legacy_post.py`, module-level globals + `export()` function)
- **To:** FreeCAD refactored CAM post-processor framework (Python 3.10+, Path.Post.Processor)

> Pop-up 2 What should it become? -> 'FreeCAD refactored CAM post-processor framework (Python 3.10+, Path.Post.Processor)'

## What must stay true
> Q2 What must stay true? -> 'The old system keeps running during the move' and 'Behavior must match exactly, including known quirks' (the G-code emitted for the same job must be byte-identical).

- The legacy `*_legacy_post.py` scripts stay in place and selectable while new ones are added.
- Byte-identical G-code for the same job and same options, quirks included.

## Scope (found 2026-10-14)
Legacy post-processors with no refactored counterpart (14, ≈7,200 lines):
KineticNCBeamicon2 (477), dynapath_4060 (591), dynapath (387), estlcam (634), fablin (323), fangling (489),
jtech (391), nccad (136), philips (601), rml (274), rrf (775), snapmaker (860), uccnc (677), wedm (588).
Reference refactored posts: `grbl_post.py`, `linuxcnc_post.py`, `fanuc_post.py` (also mach3_mach4, centroid, heidenhain, marlin, opensbp, masso_g3, smoothie).

## Context
- Source is a slice of the FreeCAD repo: `~/workspace/modernization-eval/src-freecad/src/Mod/CAM`; full repo at `~/workspace/modernization-eval/src-freecad`.
- Runtime available: FreeCAD 1.1.4 at `/Applications/FreeCAD.app` (`Contents/Resources/bin/freecadcmd`) — enables dual-run of legacy vs new post on the same job.

## Open items
- None. The five preflight questions were answered on 2026-10-14 (see PREFLIGHT.md → Answers). Key constraints from them: legacy post names keep working, nothing is changed in `*_legacy_post.py`, the `Path.Post.Processor` framework or the C++.
