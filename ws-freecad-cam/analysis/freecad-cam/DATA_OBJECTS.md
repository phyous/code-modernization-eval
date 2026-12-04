# Data Objects — freecad-cam

## Path::Command (Path.Command)
Source: `legacy/freecad-cam/App/Command.h:107`

| Field | Type | Note |
|---|---|---|
| Name | std::string | G/M word such as G0, G1, G2, G81, M6, M3, or a '(comment)' text; upper-cased by setFromGCode (App/Command.cpp:201-203) |
| Parameters | std::map<std::string,double> | Address words X Y Z A B C I J K F S T R Q P L H D O. Internal units are mm and mm/s; posts convert them |
| Annotations | std::map<std::string, std::variant<std::string,double>> | Out-of-band metadata. The 'RetractMode' and 'operation' keys are read by cannedCycleTerminator (Path/Post/Utils.py:389-428). Text after '; ' in G-code is parse… |
| getPlacement()/getCenter()/toGCode(precision,padzero)/scaleBy(factor) | methods | Derived views: XYZABC becomes a placement, IJK becomes the arc centre, plus text rendering and unit scaling (App/Command.h:58-77) |

Used by: Axis, offset and arc-centre values converted to the output unit and rounded to…, Feed rate output rule, Integer words truncated (tool, spindle speed, offsets), Suppression of repeated axis values, Modal G/M command suppression, KineticNC unsupported drilling codes removed, KineticNC drilling rapid moves forced to retract height, Coolant on/off around each operation, Tool change sequence and tool length offset, Line numbering, Comment and message handling, UCCNC parameter whitelist omits D and P, RRF feed rate conversion and suppression, RRF drill-cycle validation and retract height, RRF peck drilling (G83) depth sequence, RRF spindle spin-up wait, RRF tool change rendering, RRF comment/message handling, nccad feed rate scaling and number rounding, nccad manual tool change and spindle prompt, Estlcam canned drill cycle expansion (G81/G82/G83 to G0/G1 moves), Estlcam drill retract mode and motion mode tracking, Estlcam suppression of retract/cancel codes when translating drill cycles, Estlcam unit conversion and numeric precision, Estlcam tool change handling, Machine-specific command pass-through comment, Message commands wipe accumulated output when comments are off, Fablin rapid feed injection, Fablin command filtering (no comments, suppressed codes, tool changes), JTech laser on/off around feed moves, JTech modal and duplicate-value suppression, Arc centers converted from incremental to absolute (Delta 40/50/60), Rigid tapping feed = thread pitch x spindle speed, Output units and coordinate precision, Feed rate conversion and suppression of zero feeds, Spindle speed and tool number written as whole numbers, Spindle warm-up dwell scaled by RPM, Canned drilling cycle translation for Dynapath, Suppression of words after a canned cycle, Clearance-height rapid forced to X0 Y0, Fixture offset renaming G54-G59 to E01-E06, Redundant G98/G99 and modal or duplicate output suppression, Plasma torch on/off and pierce delay inferred from motion transitions (FangLing), Adaptive operation rapids converted to feed moves (FangLing), Unsupported commands removed for 2-axis plasma (FangLing), Tool change and message commands suppressed (FangLing), Output units, unit conversion and precision (FangLing), Parameter output policy: feed never emitted, duplicate axis suppression (FangLi…, Arc output as radius R when sweep is at most 180 degrees (Philips/Maho), Arc center converted from relative to absolute (Philips/Maho), Maho dialect mapping: G2/G3 swap, Y/Z axis swap and code translation (Philips/M…, Modal suppression of repeated commands and unchanged parameters (Philips/Maho), Feed, spindle and tool number formatting (Philips/Maho), Rapid moves converted to cutting feed moves, Z axis ignored and resulting empty moves dropped, Incremental (relative) coordinate calculation, Coordinate scaling, unit conversion and number format, Feed rate conversion and output, Modal suppression of repeated commands and axis values, Tool change sequence with tool length offset, Canned drill cycle termination (G80 insertion), Retract mode (G98/G99) selection and insertion for drill cycles, Arc discretization into linear moves

## Path::Toolpath (Path.Path)
Source: `legacy/freecad-cam/App/Path.h:98`

| Field | Type | Note |
|---|---|---|
| vpcCommands (Python: Commands) | std::vector<Command> | Ordered toolpath. Legacy posts iterate pathobj.Path.Commands, or PathUtils.getPathWithPlacement(obj).Commands (Path/Base/Util.py:393) |
| center | Base::Vector3d | Toolpath centre (App/Path.h:89-99) |

Used by: Export eligibility of selected objects, RRF operation selection and non-path abort, Export requires only path objects; message handling with comments off, Operation selection and path-object validation, Arc discretization into linear moves, Canned drill cycle termination (G80 insertion), Retract mode (G98/G99) selection and insertion for drill cycles, nccad feed rate scaling and number rounding

## G-code line word dict (stringsplit result)
Source: `legacy/freecad-cam/Path/Post/Utils.py:283`

| Field | Type | Note |
|---|---|---|
| command | str / None | First word of the line. Set to 'message' when the line starts with '(' (Utils.py:300-302) |
| X, Y, Z, A, B | str / None | Raw text after the address letter. Not converted to numbers |
| F, T, S | str / None |  |
| I, J, K | str / None | Arc centre offsets |
| txt | str / None | Comment text, but only the first space-delimited token (Utils.py:302) |
| <any other letter> | str | Any other address letter is added as a dynamic key (Utils.py:305-306) |

Used by: G-code line word parsing, RML motion translation (rapid, linear, drill), RML arc approximation by line segments, RML speed commands with change detection, RML program framing and unsupported commands

## RML machine state dict
Source: `legacy/freecad-cam/Path/Post/scripts/rml_legacy_post.py:237`

| Field | Type | Note |
|---|---|---|
| X | float | Last commanded position, initialised to 0.0. Updated in feed() and jog() (rml_legacy_post.py:94-132) |
| Y | float |  |
| Z | float |  |
| XYspeed | float | Starts at -1.0. speed() writes a new value only when it is > 0 and differs from the stored one (rml_legacy_post.py:167-169) |
| Zspeed | float | Starts at -1.0 (rml_legacy_post.py:172-174) |

Used by: RML coordinate conversion to Roland device units, RML motion translation (rapid, linear, drill), RML arc approximation by line segments, RML speed commands with change detection, RML program framing and unsupported commands

## CAM Job (Path::FeaturePython, Job proxy)
Source: `legacy/freecad-cam/Path/Main/Job.py:292`

| Field | Type | Note |
|---|---|---|
| PostProcessorOutputFile | App::PropertyFile | Output path template that may contain % tokens (Job.py:292) |
| PostProcessor | App::PropertyEnumeration | Job.py:298 |
| PostProcessorArgs | App::PropertyString | Command-line style argument string that is passed to processArguments (Job.py:304) |
| LastPostProcessDate / LastPostProcessOutput | App::PropertyString | Job.py:313, 320 |
| Description | App::PropertyString | Job.py:328 |
| Stock | App::PropertyLink | Job.py:351 |
| Operations | App::PropertyLink | Group of operations (Job.py:357) |
| SplitOutput | App::PropertyBool | Job.py:375. Consumed at PostList.py:410 |
| OrderOutputBy | App::PropertyEnumeration | Fixture, Tool or Operation (Job.py:381, PostList.py:396-403) |
| Fixtures | App::PropertyStringList | Work offsets such as G54 (Job.py:387) |
| Machine | App::PropertyString | Job.py:393 |
| PostProcessorPropertyOverrides | App::PropertyString | Job.py:399 |
| Tools / SetupSheet / Model / Workplanes | App::PropertyLink | Job.py:587, 538, 559, 502 |
| Label, Document.Label, Document.FileName | str | Sources for the %j, %d and %D substitutions (Post/Utils.py:64-67) |
| MachineUnits / MachineName (undeclared) | str (duck-typed) | Read only behind hasattr guards (KineticNCBeamicon2_legacy_post.py:235-244, fangling_legacy_post.py:233-243). No property of this name is declared in Job.py, s… |

Used by: KineticNC output units chosen per job overriding command line, Output units, unit conversion and precision (FangLing), Fablin machine units detection and fixed program frame, Output units and coordinate precision, Output file location and extension defaults, Allowed substitution tokens in output path and filename, Output path token substitution, Split-output filename numbering and section naming, Output units selection

## CAM Operation (ObjectOp document object)
Source: `legacy/freecad-cam/Path/Op/Base.py:281`

| Field | Type | Note |
|---|---|---|
| Active | App::PropertyBool | Read through PathUtil.activeForOp, which defaults to True (Base.py:281, Path/Base/Util.py:152-156) |
| CoolantMode | App::PropertyEnumeration | Read through coolantModeForOp, which defaults to 'None' (Base.py:351, Util.py:145-149) |
| ToolController | App::PropertyLink | Base.py:339 |
| Path | Path::PropertyPath (Toolpath) |  |
| Label / Name | str | Estlcam skips an op whose Label is 'G54' (estlcam_legacy_post.py:269). FangLing tests whether 'Adaptive' appears in Name (fangling_legacy_post.py:345) |
| ClearanceHeight / SafeHeight | App::PropertyDistance | Base.py:406, 415. Dynapath captures ClearanceHeight.Value (dynapath_4060_legacy_post.py:249) |
| StartDepth / FinalDepth / StepDown | App::PropertyDistance | Base.py:359-398 |
| Comment / UserLabel / BlockDelete / CycleTime | String/Bool | Base.py:289-309 |
| Group (compounds) | list | Legacy parse() recurses into it when present (fangling_legacy_post.py:323-327) |

Used by: Export eligibility of selected objects, Coolant on/off around each operation, RRF operation selection and non-path abort, Estlcam operation eligibility (skip G54 and inactive operations), Estlcam coolant on/off per operation, Operation filtering and per-operation coolant, Clearance-height rapid forced to X0 Y0, Adaptive operation rapids converted to feed moves (FangLing), Operation selection and path-object validation, Export requires only path objects; message handling with comments off, Program framing: preamble, header and postamble

## ToolController
Source: `legacy/freecad-cam/Path/Tool/Controller.py:141`

| Field | Type | Note |
|---|---|---|
| ToolNumber | App::PropertyIntegerConstraint | Controller.py:141 |
| SpindleSpeed | App::PropertyFloat | Controller.py:148 |
| SpindleDir | App::PropertyEnumeration | Controller.py:154 |
| VertFeed / HorizFeed | App::PropertySpeed | Controller.py:160, 166 |
| VertRapid / HorizRapid | App::PropertySpeed | Controller.py:172, 178. FangLing uses them to turn Adaptive rapids into feed moves (fangling_legacy_post.py:347-365) |
| RampFeed / NoEngagementFeed / LeadInFeed / LeadOutFeed | App::PropertySpeed | Controller.py:185-211 |
| Tool | App::PropertyLink | Toolbit (Controller.py:460) |

Used by: Adaptive operation rapids converted to feed moves (FangLing), Tool change sequence and tool length offset, RRF tool change rendering, Estlcam tool change handling, Tool change sequence with tool length offset, Spindle warm-up dwell scaled by RPM

## Postable (post pipeline item wrapper)
Source: `legacy/freecad-cam/Path/Post/PostList.py:51`

| Field | Type | Note |
|---|---|---|
| item_type | str | One of operation, tool_controller, fixture, rotation or command |
| label | str | Exposed through the Label property |
| path | Path.Path | A copy of the source path. Exposed through the Path property |
| source | Optional[object] | The original document object. __getattr__ forwards unknown attributes such as ToolNumber and CoolantMode to it (PostList.py:91) |
| data | dict | Keys: 'tool_controller' (Postable) and 'tool_number' |

Used by: Export eligibility of selected objects, Coolant on/off around each operation, Split-output filename numbering and section naming

## Post list sections
Source: `legacy/freecad-cam/Path/Post/PostList.py:381`

| Field | Type | Note |
|---|---|---|
| section_name | str | Fixture, tool or operation name. Collapses to 'allitems' when SplitOutput is false (PostList.py:410-413) |
| items | List[Postable] |  |

Used by: Split-output filename numbering and section naming

## FilenameGenerator
Source: `legacy/freecad-cam/Path/Post/Utils.py:76`

| Field | Type | Note |
|---|---|---|
| job | Job document object |  |
| _file_extension_override | str / None | Takes precedence over the extension from the template. Falls back to '.nc' (Utils.py:118-125) |
| subpartname | str | Section name that fills %T, %t, %W and %O. Otherwise appended as '-name' (Utils.py:163-202) |
| sequencenumber | int | Fills %S, or is appended as '-n' when non-zero (Utils.py:183-200) |
| _warned_about_subpart | bool |  |
| qualified_path | str | Output directory with %D, %d, %j and %M substituted (Utils.py:55-73) |
| filename_template | str | Allowed tokens: j d T t W O S. Any other % token is stripped with a warning (Utils.py:97, 135-141) |
| extension | str |  |

Used by: Output file location and extension defaults, Allowed substitution tokens in output path and filename, Output path token substitution, Split-output filename numbering and section naming

## GCodeEditorDialog result
Source: `legacy/freecad-cam/Path/Post/Utils.py:216`

| Field | Type | Note |
|---|---|---|
| editor text | str | Edited G-code. editor() returns it only when the result is accepted (Utils.py:320-329) |
| result code | int | done(0) Cancel, done(1) Ok, done(2) Discard (Utils.py:265-272) |
| posX, posY, width, height | int | Saved under User parameter:BaseApp/Values/Mod/CAM/GCodeEditor/ (Utils.py:247, 274-279) |

Used by: G-code review editor outcomes, Editor preview size limit and output destination, nccad manual tool change and spindle prompt

## Post-processor shared Values dict
Source: `legacy/freecad-cam/Path/Post/UtilsArguments.py:486`

| Field | Type | Note |
|---|---|---|
| AXIS_PRECISION / FEED_PRECISION / SPINDLE_DECIMALS | int | Defaults 3 / 3 / 0 (UtilsArguments.py:491, 550, 733) |
| UNITS / UNIT_FORMAT / UNIT_SPEED_FORMAT | str | G21 / mm / mm/min (UtilsArguments.py:767-769, 811-821) |
| COMMENT_SYMBOL | str | '(' (UtilsArguments.py:506) |
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / OUTPUT_DOUBLES / MODAL | bool | UtilsArguments.py:577-634 |
| line_number / LINE_INCREMENT | int | 100 / 10 (UtilsArguments.py:559-563) |
| PREAMBLE / POSTAMBLE / PRE_OPERATION / POST_OPERATION / TOOL_CHANGE | str | UtilsArguments.py:683-753 |
| USE_TLO / ENABLE_COOLANT / ENABLE_MACHINE_SPECIFIC_COMMANDS / SHOW_EDITOR | bool | UtilsArguments.py:533, 538, 716, 773 |
| TRANSLATE_DRILL_CYCLES / DRILL_CYCLES_TO_TRANSLATE | bool / list[str] | UtilsArguments.py:528, 762 |
| SUPPRESS_COMMANDS / MOTION_COMMANDS / PARAMETER_ORDER / PARAMETER_FUNCTIONS | list / dict | UtilsArguments.py:581, 650-655, 748 |
| SPINDLE_WAIT / RETURN_TO / CHIPBREAKING_AMOUNT | float / list[int] / None / Quantity | UtilsArguments.py:496, 706, 738 |

Used by: Coolant on/off around each operation, Program framing: preamble, header and postamble, Line numbering, Comment and message handling, Machine-specific command pass-through comment

## RRF legacy post module configuration and state
Source: `legacy/freecad-cam/Path/Post/scripts/rrf_legacy_post.py:62`

| Field | Type | Note |
|---|---|---|
| MOTION_MODE / WORK_PLANE / UNITS | str | Fixed to G90 / G17 / G21 (rrf_legacy_post.py:62-64) |
| PRECISION | int | 3 |
| DRILL_RETRACT_MODE | str | G98 or G99. Updated during parse (rrf_legacy_post.py:72, 582) |
| TRANSLATE_DRILL_CYCLES | bool | rrf_legacy_post.py:74 |
| RETURN_TO | None / coords | rrf_legacy_post.py:76 |
| SPINDLE_WAIT | int seconds | 3 (rrf_legacy_post.py:77) |
| LINENR / LINEINCR | int | 100 / 10 |
| OUTPUT_RRF_CONFIG / OUTPUT_COMMENTS / OUTPUT_LINE_NUMBERS / OUTPUT_TOOL_CHANGE | bool | rrf_legacy_post.py:92-101 |
| RAPID_MOVES / SUPPRESS_COMMANDS | list[str] | rrf_legacy_post.py:212-213 |
| CURRENT_X / CURRENT_Y / CURRENT_Z | float / None | Tracked position used for drill expansion (rrf_legacy_post.py:216-218) |

Used by: RRF fixed machine modes: absolute, metric, XY plane, RRF operation selection and non-path abort, RRF feed rate conversion and suppression, RRF drill-cycle validation and retract height, RRF peck drilling (G83) depth sequence, RRF spindle spin-up wait, RRF tool change rendering, RRF comment/message handling, RRF end-of-program return position and config note, RRF line numbering

## Estlcam legacy post module configuration and state
Source: `legacy/freecad-cam/Path/Post/scripts/estlcam_legacy_post.py:62`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / OUTPUT_TOOL_CHANGE | bool |  |
| TOOL_CHANGE_USE_ALTCMD / TOOL_CHANGE_ALTERNATIVE_CMD / TOOL_CHANGE | bool / str | estlcam_legacy_post.py:67, 98, 101 |
| PRECISION | int | 3 |
| TRANSLATE_DRILL_CYCLES | bool | A comment says it must be True (estlcam_legacy_post.py:71) |
| DRILL_RETRACT_MODE / MOTION_MODE | str | Updated during parse (estlcam_legacy_post.py:89, 93, 451) |
| UNITS / UNIT_FORMAT / UNIT_SPEED_FORMAT | str |  |
| SUPPRESS_COMMANDS | list[str] | Set to G99, G98, G80 when drill cycles are translated (estlcam_legacy_post.py:238) |
| CURRENT_X / CURRENT_Y / CURRENT_Z | float | estlcam_legacy_post.py:157-159 |

Used by: Estlcam canned drill cycle expansion (G81/G82/G83 to G0/G1 moves), Estlcam drill retract mode and motion mode tracking, Estlcam suppression of retract/cancel codes when translating drill cycles, Estlcam operation eligibility (skip G54 and inactive operations), Estlcam coolant on/off per operation, Estlcam unit conversion and numeric precision, Estlcam tool change handling

## Dynapath Delta 40/50/60 legacy post configuration and state
Source: `legacy/freecad-cam/Path/Post/scripts/dynapath_4060_legacy_post.py:112`

| Field | Type | Note |
|---|---|---|
| LINENR | int | Starts at 0 (dynapath_4060_legacy_post.py:119) |
| COMMAND_SPACE | str | Empty string |
| DWELL_TIME | int seconds | Spindle warm-up (dynapath_4060_legacy_post.py:120) |
| RETRACT_MODE | bool | dynapath_4060_legacy_post.py:121 |
| QCYCLE_RANGE | tuple[str] | Canned-cycle codes (dynapath_4060_legacy_post.py:122) |
| SPINDLE_SPEED | number | Last S value, used for the rigid tapping feed (dynapath_4060_legacy_post.py:129, 410-434) |
| UNITS | str | G71 metric or G70 inch (dynapath_4060_legacy_post.py:131) |
| PRECISION | int | 3 |
| ABSOLUTE_CIRCLE_CENTER | bool | dynapath_4060_legacy_post.py:138 |
| GCODE_MAP | dict[str,str] | Maps G54-G59 to E01-E06 (dynapath_4060_legacy_post.py:145) |
| clearanceHeight | float / None | Global set from the operation's ClearanceHeight (dynapath_4060_legacy_post.py:155, 249) |

Used by: Line numbering scheme, Arc centers converted from incremental to absolute (Delta 40/50/60), Rigid tapping feed = thread pitch x spindle speed, Output units and coordinate precision, Feed rate conversion and suppression of zero feeds, Spindle speed and tool number written as whole numbers, Spindle warm-up dwell scaled by RPM, Canned drilling cycle translation for Dynapath, Suppression of words after a canned cycle, Clearance-height rapid forced to X0 Y0, Fixture offset renaming G54-G59 to E01-E06, Operation filtering and per-operation coolant, Redundant G98/G99 and modal or duplicate output suppression, Export requires only path objects; message handling with comments off

## Philips/Maho legacy post configuration
Source: `legacy/freecad-cam/Path/Post/scripts/philips_legacy_post.py:50`

| Field | Type | Note |
|---|---|---|
| MACHINE_NAME / CORNER_MIN / CORNER_MAX | str / dict | Maho 600E (philips_legacy_post.py:52-54) |
| UNITS / UNITS_INCLUDED | str / bool | philips_legacy_post.py:56, 62 |
| LINENUMBERS / STARTLINENR / LINENUMBER_INCREMENT / linenr | bool / int | philips_legacy_post.py:85-98, 291 |
| MODAL / MODALPARAMS | bool / list[str] | X Y Z S F (philips_legacy_post.py:104, 114) |
| SWAP_G2_G3 / SWAP_Y_Z | bool | philips_legacy_post.py:125, 132 |
| ABSOLUTE_CIRCLE_CENTER / USE_RADIUS_IF_POSSIBLE / RADIUS_COMMENT | bool | philips_legacy_post.py:141-159 |
| GCODE_MAP | dict[str,str] | Dialect translation (philips_legacy_post.py:167) |
| AXIS_DECIMALS / FEED_DECIMALS / SPINDLE_DECIMALS / SUPPRESS_ZERO_FEED | int / bool | 3 / 2 / 0 / True (philips_legacy_post.py:183-195) |
| GCODE_HEADER / GCODE_FOOTER | str | philips_legacy_post.py:274, 282 |

Used by: Arc output as radius R when sweep is at most 180 degrees (Philips/Maho), Arc center converted from relative to absolute (Philips/Maho), Maho dialect mapping: G2/G3 swap, Y/Z axis swap and code translation (Philips/M…, Modal suppression of repeated commands and unchanged parameters (Philips/Maho), Feed, spindle and tool number formatting (Philips/Maho), Program framing, numbering and output sanitizing (Philips/Maho)

## UCCNC legacy post configuration
Source: `legacy/freecad-cam/Path/Post/scripts/uccnc_legacy_post.py:124`

| Field | Type | Note |
|---|---|---|
| GCODE_PROCESSOR / PROG_NAME | str | UC-CNC / prog1 |
| PREAMBLE / POSTAMBLE (+ _DEFAULT / _NO_COMMENT variants) | str | uccnc_legacy_post.py:71-183 |
| OUTPUT_HEADER / OUTPUT_COMMENTS / OUTPUT_LINE_NUMBERS | bool |  |
| LINE_NUMBER_START / LINE_NUMBER_STEP / LINENR | int | 0 / 1 / 0 |
| MODAL / REPEAT_ARGUMENTS / USE_TLO | bool | uccnc_legacy_post.py:190-204 |
| PRECISION | int | 3 |
| UNITS / UNIT_FORMAT / UNIT_SPEED_FORMAT / UNIT_DEFAULT_CHANGED | str / bool | uccnc_legacy_post.py:220-244, 295 |
| params | tuple[str] | X Y Z A B C I J K R F S T H L Q. D and P are absent (uccnc_legacy_post.py:573) |
| warnings_count / problems_count | int | uccnc_legacy_post.py:299-300 |

Used by: UCCNC unit selection with profile warning, UCCNC parameter whitelist omits D and P, Program framing: preamble, header and postamble, Line numbering, Tool change sequence and tool length offset, Comment and message handling, Coolant on/off around each operation

## KineticNC/Beamicon2 legacy post configuration
Source: `legacy/freecad-cam/Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:117`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / SHOW_EDITOR / MODAL / O… | bool | KineticNCBeamicon2_legacy_post.py:117-122 |
| LINENR | int | 100 |
| UNITS / UNIT_SPEED_FORMAT / UNIT_FORMAT | str | Overwritten for each job from job.MachineUnits (KineticNCBeamicon2_legacy_post.py:127-129, 238-244) |
| MACHINE_NAME / CORNER_MIN / CORNER_MAX | str / dict | KineticNCBeamicon2_legacy_post.py:131-133 |
| PRECISION | int | 3 |
| PREAMBLE / POSTAMBLE / PRE_OPERATION / POST_OPERATION / TOOL_CHANGE | str | KineticNCBeamicon2_legacy_post.py:64-143 |

Used by: KineticNC unsupported drilling codes removed, KineticNC drilling rapid moves forced to retract height, KineticNC output units chosen per job overriding command line, Axis, offset and arc-centre values converted to the output unit and rounded to…, Feed rate output rule, Integer words truncated (tool, spindle speed, offsets), Suppression of repeated axis values, Modal G/M command suppression, Program framing: preamble, header and postamble, Line numbering, Comment and message handling, Tool change sequence and tool length offset, Coolant on/off around each operation

## FangLing legacy post configuration and parse state
Source: `legacy/freecad-cam/Path/Post/scripts/fangling_legacy_post.py:108`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / MODAL / USE_TLO / OUTPU… | bool | fangling_legacy_post.py:108-114 |
| UNITS / UNIT_SPEED_FORMAT / UNIT_FORMAT / PRECISION | str / int | fangling_legacy_post.py:119-126 |
| PREAMBLE / POSTAMBLE | str | Framing that includes G92 X0 Y0 (fangling_legacy_post.py:63-67, 224) |
| params | list[str] | Z is excluded (fangling_legacy_post.py:305-322) |
| currLocation | dict[str,float] | Seeded from G0 X-1 Y-1 Z-1 F0 (fangling_legacy_post.py:323-324) |
| lastcommand | str / None |  |

Used by: Plasma torch on/off and pierce delay inferred from motion transitions (FangLing), Adaptive operation rapids converted to feed moves (FangLing), Unsupported commands removed for 2-axis plasma (FangLing), Tool change and message commands suppressed (FangLing), Output units, unit conversion and precision (FangLing), Parameter output policy: feed never emitted, duplicate axis suppression (FangLi…, Program framing and work origin (FangLing)

## Wire EDM legacy post configuration and parse state
Source: `legacy/freecad-cam/Path/Post/scripts/wedm_legacy_post.py:135`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / COMMENT_CHAR / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / SHOW_EDI… | bool / str | wedm_legacy_post.py:135-141 |
| MODAL / USE_TLO / OUTPUT_DOUBLES | bool | wedm_legacy_post.py:142-144 |
| LINENR | int | 100 |
| USE_RAPIDS / OMIT_UNITS / RELATIVE_GCODE / TWO_DIGIT_CODES / FORCE_SIGN | bool | wedm_legacy_post.py:146-150 |
| UNITS / UNIT_SPEED_FORMAT / UNIT_FORMAT / PRECISION | str / int | wedm_legacy_post.py:153-160 |
| PREAMBLE / POSTAMBLE / PRE_OPERATION / POST_OPERATION / TOOL_CHANGE | str | wedm_legacy_post.py:52-169 |
| currLocation | dict[str,float] | Used to compute incremental deltas (wedm_legacy_post.py:400, 499-539) |
| editor size threshold | int literal | 100000 characters (wedm_legacy_post.py:359) |

Used by: Rapid moves converted to cutting feed moves, Z axis ignored and resulting empty moves dropped, Incremental (relative) coordinate calculation, Coordinate scaling, unit conversion and number format, Feed rate conversion and output, Modal suppression of repeated commands and axis values, Operation selection and path-object validation, Output units selection, Tool change sequence with tool length offset, Program framing: preamble, postamble and line numbering, Comment and message handling, Editor preview size limit and output destination

## JTech laser legacy post configuration and parse state
Source: `legacy/freecad-cam/Path/Post/scripts/jtech_legacy_post.py:100`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_LINE_NUMBERS / MODAL / OUTPUT_DOUBLES | bool | jtech_legacy_post.py:100-105 |
| UNITS / UNIT_SPEED_FORMAT / UNIT_FORMAT / PRECISION | str / int | jtech_legacy_post.py:110-115 |
| PRE_FEED / POST_FEED | str | Laser M03 / M05 blocks (jtech_legacy_post.py:117, 121) |
| POWER_ON_DELAY | int ms | jtech_legacy_post.py:133 |
| currLocation / lastcommand | dict / str | jtech_legacy_post.py:264-266 |

Used by: JTech laser on/off around feed moves, JTech modal and duplicate-value suppression

## Fablin legacy post configuration
Source: `legacy/freecad-cam/Path/Post/scripts/fablin_legacy_post.py:57`

| Field | Type | Note |
|---|---|---|
| OUTPUT_COMMENTS / OUTPUT_HEADER / OUTPUT_TOOL_CHANGE | bool | All False (fablin_legacy_post.py:57-60) |
| UNITS | str | Empty. Later set from a 'Machine' child object's MachineUnits (fablin_legacy_post.py:68, 145-158) |
| RAPID_MOVES / RAPID_FEEDRATE | list[str] / int | G0 and G00 / 10000 (fablin_legacy_post.py:73-75) |
| SUPPRESS_COMMANDS | list[str] | G98, G80, M6, G17 (fablin_legacy_post.py:88) |
| PREAMBLE / POSTAMBLE | str | fablin_legacy_post.py:78-82 |

Used by: Fablin rapid feed injection, Fablin command filtering (no comments, suppressed codes, tool changes), Fablin machine units detection and fixed program frame

## nccad legacy post templates
Source: `legacy/freecad-cam/Path/Post/scripts/nccad_legacy_post.py:49`

| Field | Type | Note |
|---|---|---|
| MACHINE_NAME | str | nccad_legacy_post.py:49 |
| TOOL_CHANGE | str | G77 release-position template with a 'TOOL' placeholder (nccad_legacy_post.py:53, 96) |
| POSTAMBLE / HEADER | str | nccad_legacy_post.py:61, 72 |
| F scale / rounding | literal | F is multiplied by 10 and all values are rounded to 5 decimals (nccad_legacy_post.py:112-116) |

Used by: nccad feed rate scaling and number rounding, nccad manual tool change and spindle prompt

## Legacy utility helpers' data contracts (fmt / fcoms / splitArcs / cannedCycleTerminator)
Source: `legacy/freecad-cam/Path/Post/Utils.py:311`

| Field | Type | Note |
|---|---|---|
| fmt(num, dec, units) | (float,int,str) -> str | Divides by 25.4 unless units == 'G21' (Utils.py:311-317) |
| fcoms(string, commentsym) | (str,str) -> str | Swaps '(' for a single-character symbol and drops ')' (Utils.py:332-339) |
| splitArcs(path, deflection) | Path.Path -> Path.Path | Replaces G2/G3 with G1 segments (Utils.py:342) |
| cannedCycleTerminator state | cycle_active bool, last_cycle_params dict, last_cycle_annot… | Utils.py:400-407. Defaults RetractMode to G98 (Utils.py:426-428) |

Used by: Metric/inch conversion of output coordinates and feeds, Comment delimiter rewriting, Arc discretization into linear moves, Canned drill cycle termination (G80 insertion), Retract mode (G98/G99) selection and insertion for drill cycles
