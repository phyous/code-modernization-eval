# Baseline — freecad-cam, Phase 1 (KineticNCBeamicon2)

Recorded: 2026-10-14 by `/code-modernization:modernize-transform` (headless). Runtime: FreeCAD **27.1.0-dev** `FreeCADCmd`
(`src-freecad/.pixi/envs/default/bin/FreeCADCmd`, build `20261015 (Git shallow)`, git `3843147`), Python 3.13.15.
The installed `Mod/CAM` the runtime loads was compared with `src/Mod/CAM`: the Kinetic legacy script, `Processor.py`,
`PostList.py`, `Utils.py`, `Path/Base/Util.py` and `PathScripts/PathUtils.py` are byte-identical in both.

## 1. Entry suites on 27.1-dev (brief §3 Phase 1, entry criterion 2)

| Suite | Result | Errors from missing `Path.Command.Annotations` / `addAnnotations` |
|---|---|---|
| `CAMTests.TestKineticNCBeamicon2LegacyPost` | Ran 4, OK | 0 |
| `CAMTests.TestLinuxCNCPost` | Ran 30, OK | 0 |
| `CAMTests.TestGrblPost` | Ran 11, OK | 0 |
| `CAMTests.TestPostProcessor` | Ran 75, OK (skipped=1) | 0 |

Command: `FreeCADCmd -t CAMTests.<Suite>`. `Path.Command().addAnnotations` exists on this build.

**Full CAMTests (`FreeCADCmd -t TestCAMApp`)**: Ran **2033** tests in 25.2 s, **OK** (skipped=13, expected failures=4).
Log: `analysis/freecad-cam/equivalence/camtests_baseline.log`. Runtime fact the brief did not record: the suite crashes in
`unittest` with `UnicodeEncodeError` under the default ASCII locale (a test docstring contains an em dash); it must be run with
`LC_ALL=en_US.UTF-8 PYTHONIOENCODING=utf-8`.

## 2. Golden harness (entry criterion 3)

- **Where:** `modernized/freecad-cam/KineticNCBeamicon2_legacy_post/tools/record_goldens.py` with fixtures and option matrix in
  `src/test/kinetic_cases.py`. Runs inside `FreeCADCmd`; writes nothing under `src/Mod/CAM`.
- **Path through the code:** the real user path — `PostProcessorFactory.get_post_processor(job, "KineticNCBeamicon2_legacy")`
  returns a `WrapperPost`, whose `export()` builds the postables and calls the script once per section.
- **Fresh module per export (Q3):** every export goes through a new `WrapperPost`, which loads the script anew, so `LINENR`, `UNITS` and the one-way flags start from their module defaults. The reference is the
  first export of a fresh module. Within that one export the module state *does* carry across sections (line numbers continue
  from section to section); that is part of the golden.
- **Frozen clock and version (Q4):** after loading, the harness sets the module's `now` to `2026-01-02 03:04:05.678901`; the new post gets
  the same instant through its `clock` attribute. The script prints no version, so nothing else needs freezing. No exclusion.
- **Fixtures** (from `CAMTests/*.FCStd`; only `boxtest.fcstd` and `dressuptest.FCStd` contain jobs — `Drilling_1.FCStd`,
  `test_adaptive.fcstd`, `test_geomop.fcstd`, `test_holes00.fcstd`, `test_profile.fcstd` have none):

  | Fixture id | Source | What it adds |
  |---|---|---|
  | `box_job` | boxtest `Job` | one Profile op, arcs |
  | `box_job001` | boxtest `Job001` | five ops, two tool controllers |
  | `box_job001_split_tool` | `Job001`, SplitOutput, order by Tool, `FourthOp` inactive | by-tool ordering, inactive op skipped (framework puts all in one `T1` section) |
  | `box_job001_imperial_split` | `Job001`, SplitOutput, order by Operation, `MachineUnits='Imperial'`, `MachineName` added | 5 sections: line numbers continue across sections; shows the job's `MachineUnits` is **not** seen through `WrapperPost` (see §5) |
  | `dressup_job` | dressuptest `Job` | dressups over a profile |
  | `synth_drilling` | boxtest `Job`, Profile op relabelled `Drilling`, coolant Flood, synthetic path | RULE-012, RULE-036, RULE-047 (G81/G82/G83/G85, G98/G99, G0 without Z) |
  | `synth_misc` | boxtest `Job`, coolant Mist, synthetic path | RULE-002, 007, 011, 057, 079, 080, 084, 085 (comments), F on G0, F0, A axis, K dropped, H/D/S truncation, rounding of ±0.0005 |

- **Option matrix** (`job.PostProcessorArgs`), every argparse flag of the script:

  | Row | Arguments |
  |---|---|
  | `default` | `` |
  | `no_show_editor` | `--no-show-editor` |
  | `no_header` | `--no-header --no-show-editor` |
  | `no_comments` | `--no-comments --no-show-editor` |
  | `line_numbers` | `--line-numbers --no-show-editor` |
  | `precision5` | `--precision 5 --no-show-editor` |
  | `inches` | `--inches --no-show-editor` |
  | `inches_precision2` | `--inches --precision 2 --no-show-editor` |
  | `modal` | `--modal --no-show-editor` |
  | `axis_modal` | `--axis-modal --no-show-editor` |
  | `modal_axis_lines_nocomments` | `--modal --axis-modal --line-numbers --no-comments --no-header` |
  | `pre_postamble` | `--no-header --preamble='G18 G55' --postamble='G0 Z50\nM2'` |
  | `lines_inches_noheader` | `--no-header --line-numbers --inches` |
  | `invalid_arg` | `--no-such-flag` |

## 3. SHA-256 of the off-limits files (entry criterion 4)

| File (relative to `src/Mod/CAM`) | SHA-256 |
|---|---|
| `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py` | `a77cf8bffc05e47eea66aecf892e209a48208e01bf183d20abf0ab8b97548c4c` |
| `Path/Post/scripts/centroid_legacy_post.py` | `afb7458cb8e9e6d61a260ac7c187bfd3b306d71c35a546a3c5b361fa4229590c` |
| `Path/Post/scripts/dynapath_4060_legacy_post.py` | `d18747bb34b5f5bb40d2ecfbdc32eefe6c302a4cf680c5c43654278e5eb9ac5c` |
| `Path/Post/scripts/dynapath_legacy_post.py` | `081169ec38539bbe97df5c42ac15672de35474853d157c42f35089d52a99c6fc` |
| `Path/Post/scripts/estlcam_legacy_post.py` | `55ec591d1b65f37d62a75404d06bde8bfa3078087fd14b8969389c4d19122928` |
| `Path/Post/scripts/fablin_legacy_post.py` | `d166cde270ea570024c65d8ce549d5f003f01f75121cf51e7dfb4f8dc282a9ea` |
| `Path/Post/scripts/fangling_legacy_post.py` | `d06f290e163a7636b3b282985e9574c47e2686a9e5b362c7bd1fcabc9bafef2c` |
| `Path/Post/scripts/fanuc_legacy_post.py` | `61cf6316cdb7624b25d43b9f2e4f0572b2159a0155f7a67ef804e74e8c6a571f` |
| `Path/Post/scripts/grbl_legacy_post.py` | `0e2ec81e3d5391cc10eab8a20adf235cd560e86ab9400a405839003972617e46` |
| `Path/Post/scripts/heidenhain_legacy_post.py` | `69f4e5f873edf26b035d7897439da466e381dabd1f36bf9d2dfe0c12d6b07e37` |
| `Path/Post/scripts/jtech_legacy_post.py` | `1784915d55257a0776c827af10a958644c81cbb0e9edb44d75251df3d1e7579b` |
| `Path/Post/scripts/linuxcnc_legacy_post.py` | `f6e56752ee2a1b1e38b119fa88097e4c03532e599b0381509641853e74c060d6` |
| `Path/Post/scripts/mach3_mach4_legacy_post.py` | `846a95ec539673f6d2dc9396aabcced364d2f65e07cddf4643cc24c740b113ff` |
| `Path/Post/scripts/marlin_legacy_post.py` | `95a490ee9e68d927bf91fb5ef43d9e629680e46d21ab86c0ad95ab3552de8cf9` |
| `Path/Post/scripts/nccad_legacy_post.py` | `27888a7b3d6f1bdbb9cfa4bf443887d35b97ca04793a036a25ef4147644cc104` |
| `Path/Post/scripts/opensbp_legacy_post.py` | `2ba53bda498adf48a15226bc284c8900c5fa86a2dab5ccd7b0fd06be80516dd1` |
| `Path/Post/scripts/philips_legacy_post.py` | `530a9917e8df673289ec1bd4f3f9a088351ff38d723f6d55db30f5d281faf9eb` |
| `Path/Post/scripts/rml_legacy_post.py` | `e314805cf3ee62d2180ce6cff04fd3094cf9a47fed97fead9372456dac48cd72` |
| `Path/Post/scripts/rrf_legacy_post.py` | `3779b7a384e322cfdeb45f33129b4aaca0443b2f4b57a34a54ebdcf723c2f198` |
| `Path/Post/scripts/snapmaker_legacy_post.py` | `439f72e1e3c6ff82bc6b3b30f3b5a68f213f336d4bf5cbe17c50292dddbd3f01` |
| `Path/Post/scripts/uccnc_legacy_post.py` | `a5c7ed71f8f696d3e68cbbb19813993420f8d37a29d913e71424f580c8e8b15b` |
| `Path/Post/scripts/wedm_legacy_post.py` | `2e015c657ab3a23fa4323763b0210d27f2fe7fd172d1497e74b02fe5f2b6922d` |
| `Path/Post/Processor.py` | `441ad3b6c8fb9fa2058272eef2c69f44779c570ae9bde2117b6f335d64b531ec` |
| `Path/Post/PostList.py` | `7d3b2cecef7ab2c1966050fe3d5e76cb1b19a6c19f8c257d4df6cf98a24f4892` |
| `Path/Post/Utils.py` | `358c00a4d5ec3d6a873a4c3f0fa602941a736fddd3508f8613e8901d8d5a7f86` |
| `Path/Post/UtilsArguments.py` | `44119f7c49338fbd704f125f329b793a69d7e37b935ea702569adab4c3546376` |
| `Path/Post/UtilsExport.py` | `d766678612aa87db404aa8ac9f28e3d2fb3fa72004599e019859eaa71e21d39f` |
| `Path/Post/UtilsParse.py` | `14612f8ea37ad347f5d3aee1e751d86f19ddb4e1652baced9831ddab1f2f9c19` |
| `CMakeLists.txt` | `9c3b59d4e35458eb1a717e4d85d4a5a9a8d0fb840503c9b4000e4652e771b48b` |

## 4. Goldens for `KineticNCBeamicon2_legacy` (entry criterion 5)

7 fixtures × 14 option rows = **98 goldens**, recorded on 27.1-dev into
`modernized/freecad-cam/KineticNCBeamicon2_legacy_post/src/test/goldens/` (and a copy in `analysis/freecad-cam/equivalence/legacy/`).
**Recorded twice in the same run, each from a freshly loaded module: all 98 byte-identical (unstable = []).**
Format: each export section is framed by `=== section: <name> ===`, and a section whose G-code is `None` (argument error)
is written as `=== section: <name> (None) ===`.

| Case | Bytes | SHA-256 (prefix) |
|---|---|---|
| `box_job001__axis_modal` | 2520 | `c4f2f98847606998…` |
| `box_job001__default` | 3162 | `581dc473dc373a2c…` |
| `box_job001__inches` | 3292 | `9deb66e001c1eb7f…` |
| `box_job001__inches_precision2` | 3292 | `9deb66e001c1eb7f…` |
| `box_job001__invalid_arg` | 33 | `7511b8bcca8bb295…` |
| `box_job001__line_numbers` | 3893 | `00f3f68818f088a3…` |
| `box_job001__lines_inches_noheader` | 3893 | `92d9a40e57326d94…` |
| `box_job001__modal` | 3117 | `580602e90412878b…` |
| `box_job001__modal_axis_lines_nocomments` | 1917 | `5b2a33134c538fa1…` |
| `box_job001__no_comments` | 2239 | `84b87a69c0775f97…` |
| `box_job001__no_header` | 3050 | `0a67d65fc616e82d…` |
| `box_job001__no_show_editor` | 3162 | `581dc473dc373a2c…` |
| `box_job001__pre_postamble` | 3014 | `403547646b4d5466…` |
| `box_job001__precision5` | 3622 | `3ee6b4a973f38c16…` |
| `box_job001_imperial_split__axis_modal` | 4172 | `8652fa27df1c1eb5…` |
| `box_job001_imperial_split__default` | 4814 | `2f5e2ae4055f3210…` |
| `box_job001_imperial_split__inches` | 4944 | `0414a07a26c36acd…` |
| `box_job001_imperial_split__inches_precision2` | 4944 | `0414a07a26c36acd…` |
| `box_job001_imperial_split__invalid_arg` | 185 | `0223621b64d4b681…` |
| `box_job001_imperial_split__line_numbers` | 6085 | `c00d11c4b2d7aade…` |
| `box_job001_imperial_split__lines_inches_noheader` | 5565 | `f787d081ceb6bc67…` |
| `box_job001_imperial_split__modal` | 4769 | `3951a0262f81eb9b…` |
| `box_job001_imperial_split__modal_axis_lines_nocomments` | 2609 | `174766b3658ede00…` |
| `box_job001_imperial_split__no_comments` | 3115 | `6eecb355108ba943…` |
| `box_job001_imperial_split__no_header` | 4254 | `a93a87ea8de10b0b…` |
| `box_job001_imperial_split__no_show_editor` | 4814 | `2f5e2ae4055f3210…` |
| `box_job001_imperial_split__pre_postamble` | 4074 | `e6c9d39829a8d873…` |
| `box_job001_imperial_split__precision5` | 5274 | `a9b1c8df70349307…` |
| `box_job001_split_tool__axis_modal` | 2091 | `a93ec66608d8b1e7…` |
| `box_job001_split_tool__default` | 2605 | `3b68726379699343…` |
| `box_job001_split_tool__inches` | 2707 | `13904cb00b396968…` |
| `box_job001_split_tool__inches_precision2` | 2707 | `13904cb00b396968…` |
| `box_job001_split_tool__invalid_arg` | 27 | `f371f09554f44217…` |
| `box_job001_split_tool__line_numbers` | 3199 | `d671e0153f93ecb9…` |
| `box_job001_split_tool__lines_inches_noheader` | 3171 | `2ed50a2895494b78…` |
| `box_job001_split_tool__modal` | 2569 | `1e392c278e9739f8…` |
| `box_job001_split_tool__modal_axis_lines_nocomments` | 1561 | `27b56ff8b8c6b77c…` |
| `box_job001_split_tool__no_comments` | 1830 | `fc51a90144fefbb3…` |
| `box_job001_split_tool__no_header` | 2493 | `a5072c2a435034de…` |
| `box_job001_split_tool__no_show_editor` | 2605 | `3b68726379699343…` |
| `box_job001_split_tool__pre_postamble` | 2457 | `2081e0e23082dc0a…` |
| `box_job001_split_tool__precision5` | 2973 | `de8a931d8c466663…` |
| `box_job__axis_modal` | 1294 | `6bd0b8f94ea33a85…` |
| `box_job__default` | 1644 | `d1f73531d129649b…` |
| `box_job__inches` | 1728 | `c758ecf7d454adab…` |
| `box_job__inches_precision2` | 1728 | `c758ecf7d454adab…` |
| `box_job__invalid_arg` | 33 | `7511b8bcca8bb295…` |
| `box_job__line_numbers` | 1994 | `31bd57622f96cbeb…` |
| `box_job__lines_inches_noheader` | 1951 | `b3e69dfc57a99181…` |
| `box_job__modal` | 1635 | `e3268a89f46bc864…` |
| `box_job__modal_axis_lines_nocomments` | 1067 | `e178ada243f7aec0…` |
| `box_job__no_comments` | 1277 | `15289cb73ac03bb3…` |
| `box_job__no_header` | 1532 | `0beb8be98e818184…` |
| `box_job__no_show_editor` | 1644 | `d1f73531d129649b…` |
| `box_job__pre_postamble` | 1496 | `b463a65f707648a5…` |
| `box_job__precision5` | 1896 | `9a644804b05218e5…` |
| `dressup_job__axis_modal` | 2606 | `290005f3b0a18ca0…` |
| `dressup_job__default` | 3126 | `ab7456a234f78519…` |
| `dressup_job__inches` | 3250 | `7d848b2c670354b5…` |
| `dressup_job__inches_precision2` | 3250 | `7d848b2c670354b5…` |
| `dressup_job__invalid_arg` | 33 | `7511b8bcca8bb295…` |
| `dressup_job__line_numbers` | 3901 | `727b86e64f34efa6…` |
| `dressup_job__lines_inches_noheader` | 3895 | `f84b232148f3f760…` |
| `dressup_job__modal` | 3090 | `dcb02663b5eb6e45…` |
| `dressup_job__modal_axis_lines_nocomments` | 1897 | `5e94d19c1d3a76a3…` |
| `dressup_job__no_comments` | 2064 | `30a6cbdabaf04369…` |
| `dressup_job__no_header` | 3014 | `2a492f72fe86702c…` |
| `dressup_job__no_show_editor` | 3126 | `ab7456a234f78519…` |
| `dressup_job__pre_postamble` | 2978 | `6bbf9bac77367b2f…` |
| `dressup_job__precision5` | 3540 | `a0320dcfb8952c3a…` |
| `synth_drilling__axis_modal` | 1014 | `22b0a11fc3a3c471…` |
| `synth_drilling__default` | 1162 | `58ccb84d7532ead0…` |
| `synth_drilling__inches` | 1173 | `66165e440a55c6e4…` |
| `synth_drilling__inches_precision2` | 1173 | `66165e440a55c6e4…` |
| `synth_drilling__invalid_arg` | 33 | `7511b8bcca8bb295…` |
| `synth_drilling__line_numbers` | 1425 | `5ec90281bae23faa…` |
| `synth_drilling__lines_inches_noheader` | 1309 | `d7c8ff8df898aaf3…` |
| `synth_drilling__modal` | 1152 | `590ef93d45661ecc…` |
| `synth_drilling__modal_axis_lines_nocomments` | 683 | `aeb73c0f0449fd66…` |
| `synth_drilling__no_comments` | 786 | `21529c05ea5c410f…` |
| `synth_drilling__no_header` | 1050 | `9ebacdab9b366ab3…` |
| `synth_drilling__no_show_editor` | 1162 | `58ccb84d7532ead0…` |
| `synth_drilling__pre_postamble` | 1014 | `591fbc16b1e94ef4…` |
| `synth_drilling__precision5` | 1236 | `c7d3d17404469e73…` |
| `synth_misc__axis_modal` | 977 | `7420910e00c24c29…` |
| `synth_misc__default` | 1040 | `73806d12c97fee93…` |
| `synth_misc__inches` | 1062 | `629b41da4b426007…` |
| `synth_misc__inches_precision2` | 1062 | `629b41da4b426007…` |
| `synth_misc__invalid_arg` | 33 | `7511b8bcca8bb295…` |
| `synth_misc__line_numbers` | 1335 | `640e382b31012ff9…` |
| `synth_misc__lines_inches_noheader` | 1230 | `22fb6dc6f30ecb9b…` |
| `synth_misc__modal` | 1014 | `35224df924b83d36…` |
| `synth_misc__modal_axis_lines_nocomments` | 647 | `a640b4578ba0d6c8…` |
| `synth_misc__no_comments` | 644 | `044d8a79e4525db9…` |
| `synth_misc__no_header` | 928 | `2581cb2c11a159d8…` |
| `synth_misc__no_show_editor` | 1040 | `73806d12c97fee93…` |
| `synth_misc__pre_postamble` | 892 | `88df6b9af250cc73…` |
| `synth_misc__precision5` | 1116 | `a48540631f1b884e…` |

## 5. Known legacy behaviours recorded here (not exclusions)

- **Second export in the same session drifts (Q3).** `LINENR` is never reset, so a second export from the same loaded module
  numbers from where the first stopped. The reference is the first export; the new post restarts numbering on every export.
- **`MachineUnits` / `MachineName` are unreachable through `WrapperPost`.** `PathUtils.findParentJob()` is given a `Postable`,
  not the document object, and returns `None`, so RULE-063's per-job unit override never fires in the real flow and the header
  always reads `machine: not set`. It does fire when the script is called directly with document objects (as the legacy
  CAMTests do).
- **The `message` branch (RULE-085, `out = []`) is unreachable on 27.1-dev.** `Path.Command` upper-cases command names (`Path.Command('message')` is rejected; `c.Name = 'message'` becomes `MESSAGE`), so `c.Name == "message"` never matches and a `MESSAGE` command is written like any other word. Pinned by `test_rule085_message_branch_unreachable_name_is_uppercased`.
- `--precision abc` makes the export raise `ValueError` (the bad spec reaches `format()`); under `--axis-modal` an F on a G0 is not printed but becomes the remembered feed. Both pinned by tests.
- Console prints (`Show editor = 1`, `postprocessing...`, `here`) go to stdout, not to the G-code.

## 6. After Phase 1 (2026-10-14)

- Full CAMTests on 27.1-dev after the port: Ran **2033**, **OK** (skipped=13, expected failures=4). This is the same as §1, so there are no new failures. Log: `analysis/freecad-cam/equivalence/camtests_after_phase1.log`.
- All 29 SHA-256 values in §3 still match (`TestContract.test_off_limits_files_sha256_unchanged`).
- The new post against the 98 goldens: 98 same (`analysis/freecad-cam/EQUIVALENCE.json`).
