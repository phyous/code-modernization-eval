# Business Rules — freecad-cam

At extraction: 97 confirmed rules (12 P0); later steps may add or correct rules below. Each citation was checked by a second agent that read the cited lines; 1 candidate rules were refuted and left out.

| ID | Name | Category | Priority | Source | Confidence |
|---|---|---|---|---|---|
| RULE-001 | Metric/inch conversion of output coordinates and feeds | Calculation | P0 | `Path/Post/Utils.py:311-317` | High |
| RULE-002 | Feed rate output rule | Calculation | P0 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:397-414` | High |
| RULE-003 | Rigid tapping feed = thread pitch x spindle speed | Calculation | P0 | `Path/Post/scripts/dynapath_4060_legacy_post.py:408-434` | Medium |
| RULE-004 | Arc centers converted from incremental to absolute (Delta 40/50/60) | Calculation | P0 | `Path/Post/scripts/dynapath_4060_legacy_post.py:490-511` | High |
| RULE-005 | Estlcam canned drill cycle expansion (G81/G82/G83 to G0/G1 moves) | Calculation | P0 | `Path/Post/scripts/estlcam_legacy_post.py:499-631` | High |
| RULE-006 | RRF feed rate conversion and suppression | Calculation | P0 | `Path/Post/scripts/rrf_legacy_post.py:544-567` | High |
| RULE-007 | Axis, offset and arc-centre values converted to the output unit and rounded to… | Calculation | P0 | `Path/Post/scripts/uccnc_legacy_post.py:609-643` | High |
| RULE-008 | Incremental (relative) coordinate calculation | Calculation | P0 | `Path/Post/scripts/wedm_legacy_post.py:504-532` | High |
| RULE-009 | Split-output filename numbering and section naming | Calculation | P1 | `Path/Post/Utils.py:176-213` | High |
| RULE-010 | Arc discretization into linear moves | Calculation | P1 | `Path/Post/Utils.py:342-379` | High |
| RULE-011 | Integer words truncated (tool, spindle speed, offsets) | Calculation | P1 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:415-422` | High |
| RULE-012 | KineticNC drilling rapid moves forced to retract height | Calculation | P1 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:436-448` | Medium |
| RULE-013 | Feed rate conversion and suppression of zero feeds | Calculation | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:438-449` | High |
| RULE-014 | Canned drilling cycle translation for Dynapath | Calculation | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:512-535` | High |
| RULE-015 | Spindle warm-up dwell scaled by RPM | Calculation | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:584-589` | High |
| RULE-016 | Estlcam unit conversion and numeric precision | Calculation | P1 | `Path/Post/scripts/estlcam_legacy_post.py:413-436` | High |
| RULE-017 | Fablin rapid feed injection | Calculation | P1 | `Path/Post/scripts/fablin_legacy_post.py:274-286` | Medium |
| RULE-018 | Output units, unit conversion and precision (FangLing) | Calculation | P1 | `Path/Post/scripts/fangling_legacy_post.py:233-244` | High |
| RULE-019 | JTech modal and duplicate-value suppression | Calculation | P1 | `Path/Post/scripts/jtech_legacy_post.py:317-366` | High |
| RULE-020 | nccad feed rate scaling and number rounding | Calculation | P1 | `Path/Post/scripts/nccad_legacy_post.py:104-116` | Medium |
| RULE-021 | Arc output as radius R when sweep is at most 180 degrees (Philips/Maho) | Calculation | P1 | `Path/Post/scripts/philips_legacy_post.py:294-319` | Medium |
| RULE-022 | Feed, spindle and tool number formatting (Philips/Maho) | Calculation | P1 | `Path/Post/scripts/philips_legacy_post.py:438-457` | Medium |
| RULE-023 | Arc center converted from relative to absolute (Philips/Maho) | Calculation | P1 | `Path/Post/scripts/philips_legacy_post.py:477-515` | High |
| RULE-024 | RML arc approximation by line segments | Calculation | P1 | `Path/Post/scripts/rml_legacy_post.py:137-203` | Medium |
| RULE-025 | RML speed commands with change detection | Calculation | P1 | `Path/Post/scripts/rml_legacy_post.py:160-175` | Medium |
| RULE-026 | RML coordinate conversion to Roland device units | Calculation | P1 | `Path/Post/scripts/rml_legacy_post.py:89-91` | Medium |
| RULE-027 | RML motion translation (rapid, linear, drill) | Calculation | P1 | `Path/Post/scripts/rml_legacy_post.py:94-223` | Medium |
| RULE-028 | RRF peck drilling (G83) depth sequence | Calculation | P1 | `Path/Post/scripts/rrf_legacy_post.py:742-766` | Medium |
| RULE-029 | Feed rate conversion and output | Calculation | P1 | `Path/Post/scripts/wedm_legacy_post.py:467-484` | High |
| RULE-030 | Coordinate scaling, unit conversion and number format | Calculation | P1 | `Path/Post/scripts/wedm_legacy_post.py:515-537` | High |
| RULE-031 | Comment delimiter rewriting | Calculation | P2 | `Path/Post/Utils.py:332-339` | High |
| RULE-032 | Output path token substitution | Calculation | P2 | `Path/Post/Utils.py:55-73` | Medium |
| RULE-033 | RRF drill-cycle validation and retract height | Validation | P0 | `Path/Post/scripts/rrf_legacy_post.py:692-723` | High |
| RULE-034 | Allowed substitution tokens in output path and filename | Validation | P1 | `Path/Post/Utils.py:96-147` | High |
| RULE-035 | Export eligibility of selected objects | Validation | P1 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:202-228` | High |
| RULE-036 | KineticNC unsupported drilling codes removed | Validation | P1 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:376-382` | Medium |
| RULE-037 | Suppression of words after a canned cycle | Validation | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:476-480` | Medium |
| RULE-038 | Export requires only path objects; message handling with comments off | Validation | P1 | `Path/Post/scripts/dynapath_legacy_post.py:209-214` | High |
| RULE-039 | Estlcam operation eligibility (skip G54 and inactive operations) | Validation | P1 | `Path/Post/scripts/estlcam_legacy_post.py:257-274` | High |
| RULE-040 | Message commands wipe accumulated output when comments are off | Validation | P1 | `Path/Post/scripts/estlcam_legacy_post.py:476-480` | Medium |
| RULE-041 | Unsupported commands removed for 2-axis plasma (FangLing) | Validation | P1 | `Path/Post/scripts/fangling_legacy_post.py:400-411` | High |
| RULE-042 | RRF operation selection and non-path abort | Validation | P1 | `Path/Post/scripts/rrf_legacy_post.py:355-368` | High |
| RULE-043 | UCCNC unit selection with profile warning | Validation | P1 | `Path/Post/scripts/uccnc_legacy_post.py:361-373` | High |
| RULE-044 | Operation selection and path-object validation | Validation | P1 | `Path/Post/scripts/wedm_legacy_post.py:262-312` | High |
| RULE-045 | G-code line word parsing | Validation | P2 | `Path/Post/Utils.py:283-308` | Medium |
| RULE-046 | Redundant G98/G99 and modal or duplicate output suppression | Validation | P2 | `Path/Post/scripts/dynapath_4060_legacy_post.py:570-572` | High |
| RULE-047 | Canned drill cycle termination (G80 insertion) | Lifecycle | P0 | `Path/Post/Utils.py:382-482` | High |
| RULE-048 | Plasma torch on/off and pierce delay inferred from motion transitions (FangLing) | Lifecycle | P0 | `Path/Post/scripts/fangling_legacy_post.py:378-392` | High |
| RULE-049 | JTech laser on/off around feed moves | Lifecycle | P0 | `Path/Post/scripts/jtech_legacy_post.py:307-313` | High |
| RULE-050 | Operation filtering and per-operation coolant | Lifecycle | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:242-289` | High |
| RULE-051 | Estlcam drill retract mode and motion mode tracking | Lifecycle | P1 | `Path/Post/scripts/estlcam_legacy_post.py:441-454` | High |
| RULE-052 | Program framing and work origin (FangLing) | Lifecycle | P1 | `Path/Post/scripts/fangling_legacy_post.py:199-259` | High |
| RULE-053 | nccad manual tool change and spindle prompt | Lifecycle | P1 | `Path/Post/scripts/nccad_legacy_post.py:51-103` | High |
| RULE-054 | RML program framing and unsupported commands | Lifecycle | P1 | `Path/Post/scripts/rml_legacy_post.py:204-271` | High |
| RULE-055 | RRF end-of-program return position and config note | Lifecycle | P1 | `Path/Post/scripts/rrf_legacy_post.py:417-438` | High |
| RULE-056 | Coolant on/off around each operation | Lifecycle | P1 | `Path/Post/scripts/uccnc_legacy_post.py:473-502` | High |
| RULE-057 | Tool change sequence and tool length offset | Lifecycle | P1 | `Path/Post/scripts/uccnc_legacy_post.py:649-657` | High |
| RULE-058 | Program framing: preamble, postamble and line numbering | Lifecycle | P1 | `Path/Post/scripts/wedm_legacy_post.py:272-285` | High |
| RULE-059 | G-code review editor outcomes | Lifecycle | P2 | `Path/Post/Utils.py:216-272` | High |
| RULE-060 | Tool change sequence with tool length offset | Lifecycle | P2 | `Path/Post/scripts/wedm_legacy_post.py:541-551` | Medium |
| RULE-061 | Retract mode (G98/G99) selection and insertion for drill cycles | Policy | P1 | `Path/Post/Utils.py:435-467` | High |
| RULE-062 | Output file location and extension defaults | Policy | P1 | `Path/Post/Utils.py:91-130` | High |
| RULE-063 | KineticNC output units chosen per job overriding command line | Policy | P1 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:223-246` | Medium |
| RULE-064 | Fixture offset renaming G54-G59 to E01-E06 | Policy | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:144-152` | High |
| RULE-065 | Output units and coordinate precision | Policy | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:183-193` | High |
| RULE-066 | Clearance-height rapid forced to X0 Y0 | Policy | P1 | `Path/Post/scripts/dynapath_4060_legacy_post.py:450-465` | Medium |
| RULE-067 | Estlcam suppression of retract/cancel codes when translating drill cycles | Policy | P1 | `Path/Post/scripts/estlcam_legacy_post.py:235-240` | High |
| RULE-068 | Estlcam coolant on/off per operation | Policy | P1 | `Path/Post/scripts/estlcam_legacy_post.py:282-310` | High |
| RULE-069 | Estlcam tool change handling | Policy | P1 | `Path/Post/scripts/estlcam_legacy_post.py:462-474` | High |
| RULE-070 | Fablin command filtering (no comments, suppressed codes, tool changes) | Policy | P1 | `Path/Post/scripts/fablin_legacy_post.py:262-308` | High |
| RULE-071 | Adaptive operation rapids converted to feed moves (FangLing) | Policy | P1 | `Path/Post/scripts/fangling_legacy_post.py:341-398` | Medium |
| RULE-072 | Parameter output policy: feed never emitted, duplicate axis suppression (FangLi… | Policy | P1 | `Path/Post/scripts/fangling_legacy_post.py:422-442` | High |
| RULE-073 | Tool change and message commands suppressed (FangLing) | Policy | P1 | `Path/Post/scripts/fangling_legacy_post.py:444-466` | High |
| RULE-074 | Maho dialect mapping: G2/G3 swap, Y/Z axis swap and code translation (Philips/M… | Policy | P1 | `Path/Post/scripts/philips_legacy_post.py:322-332` | Medium |
| RULE-075 | Modal suppression of repeated commands and unchanged parameters (Philips/Maho) | Policy | P1 | `Path/Post/scripts/philips_legacy_post.py:416-437` | High |
| RULE-076 | RRF fixed machine modes: absolute, metric, XY plane | Policy | P1 | `Path/Post/scripts/rrf_legacy_post.py:347-353` | High |
| RULE-077 | RRF spindle spin-up wait | Policy | P1 | `Path/Post/scripts/rrf_legacy_post.py:590-597` | High |
| RULE-078 | RRF tool change rendering | Policy | P1 | `Path/Post/scripts/rrf_legacy_post.py:599-617` | Medium |
| RULE-079 | UCCNC parameter whitelist omits D and P | Policy | P1 | `Path/Post/scripts/uccnc_legacy_post.py:563-573` | Medium |
| RULE-080 | Suppression of repeated axis values | Policy | P1 | `Path/Post/scripts/uccnc_legacy_post.py:632-647` | High |
| RULE-081 | Output units selection | Policy | P1 | `Path/Post/scripts/wedm_legacy_post.py:299-308` | High |
| RULE-082 | Rapid moves converted to cutting feed moves | Policy | P1 | `Path/Post/scripts/wedm_legacy_post.py:446-450` | Medium |
| RULE-083 | Z axis ignored and resulting empty moves dropped | Policy | P1 | `Path/Post/scripts/wedm_legacy_post.py:493-495` | Medium |
| RULE-084 | Modal G/M command suppression | Policy | P2 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:386-389` | High |
| RULE-085 | Comment and message handling | Policy | P2 | `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:391-465` | High |
| RULE-086 | Spindle speed and tool number written as whole numbers | Policy | P2 | `Path/Post/scripts/dynapath_4060_legacy_post.py:481-489` | High |
| RULE-087 | Line numbering scheme | Policy | P2 | `Path/Post/scripts/estlcam_legacy_post.py:339-346` | High |
| RULE-088 | Machine-specific command pass-through comment | Policy | P2 | `Path/Post/scripts/estlcam_legacy_post.py:490-494` | High |
| RULE-089 | Fablin machine units detection and fixed program frame | Policy | P2 | `Path/Post/scripts/fablin_legacy_post.py:143-158` | Medium |
| RULE-090 | Program framing, numbering and output sanitizing (Philips/Maho) | Policy | P2 | `Path/Post/scripts/philips_legacy_post.py:247-271` | Medium |
| RULE-091 | RRF line numbering | Policy | P2 | `Path/Post/scripts/rrf_legacy_post.py:463-469` | High |
| RULE-092 | RRF comment/message handling | Policy | P2 | `Path/Post/scripts/rrf_legacy_post.py:619-646` | High |
| RULE-093 | Program framing: preamble, header and postamble | Policy | P2 | `Path/Post/scripts/uccnc_legacy_post.py:347-359` | High |
| RULE-094 | Line numbering | Policy | P2 | `Path/Post/scripts/uccnc_legacy_post.py:545-554` | High |
| RULE-095 | Editor preview size limit and output destination | Policy | P2 | `Path/Post/scripts/wedm_legacy_post.py:357-375` | High |
| RULE-096 | Modal suppression of repeated commands and axis values | Policy | P2 | `Path/Post/scripts/wedm_legacy_post.py:452-502` | High |
| RULE-097 | Comment and message handling | Policy | P2 | `Path/Post/scripts/wedm_legacy_post.py:457-461` | High |

## Calculation

### RULE-001: Metric/inch conversion of output coordinates and feeds
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/Utils.py:311-317`
**Plain English:** Values are stored in millimetres. With G21 they are written unchanged. With any other units code they are divided by 25.4 to give inches. In both cases they are formatted to the requested number of decimal places.
**Specification:**
  Given num = 50.8 mm, dec = 3
  When  fmt is called with units 'G20' (or any value other than 'G21')
  Then  The result is '2.000' (50.8 / 25.4). With units 'G21' the result is '50.800'.
**Parameters:** Conversion factor = 25.4 mm per inch. Metric code = 'G21'.
**Edge cases handled:** Any units string other than exactly 'G21' is treated as inch, including typos or an empty string.; Rounding uses Python %-formatting, which rounds the binary float value (round half to even at exact ties).
**Suspected defect:** Inch is the fall-through default, so an unrecognized units value silently scales all output by 1/25.4 instead of raising an error.
**Confidence:** High

### RULE-002: Feed rate output rule
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:397-414`
**Plain English:** Feed (F) is converted to mm/min or in/min and only written on non-rapid moves with a positive feed, and (unless repeat mode) only when it differs from the previous feed.
**Specification:**
  Given Metric output, previous F 0, a G1 with F=10 mm/s (internal velocity)
  When  The command is post-processed
  Then  F600.000 is appended; a following G1 with the same feed omits F unless doubles/repeat are enabled; a G0 with F never outputs F; F<=0 is never output
**Parameters:** Speed unit 'mm/min' or 'in/min'; initial remembered feed F=0.0; Kinetic repeat flag OUTPUT_DOUBLES default True (so F repeats by default); UCCNC REPEAT_ARGUMENTS default False. UCCNC same logic at uccnc_legacy_post.py:611-625.
**Edge cases handled:** Kinetic default OUTPUT_DOUBLES=True means F is printed on every feed move unless --axis-modal; Rapid G0/G00 excluded because the controller uses machine rapid rates; Feed equal to remembered value is still remembered even when not printed
**Confidence:** High

### RULE-003: Rigid tapping feed = thread pitch x spindle speed
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:408-434`
**Plain English:** For G84/G74 tapping cycles, the F value on the command is read as the thread pitch, and the feed output is pitch times spindle RPM. Pitch is converted to inches first if the program is imperial.
**Specification:**
  Given a G84 tapping command with F=1.25 (pitch, mm) and S=400 in a metric (G71) program
  When  the command is post-processed
  Then  the output is F500.000 (1.25 x 400), and the original F and S are removed from the command
**Parameters:** 25.4 mm/in conversion when UNITS=='G70'; commands G84 and G74; output precision = PRECISION (default 3)
**Edge cases handled:** If no S is on the same command, the pitch itself is output as F; S is removed from the command, so spindle speed is not output on the tapping line; Imperial: pitch 1.25 mm -> 0.0492 in x 400 = F19.685
**Suspected defect:** Only an S on the same command is used. The comment says 'or last known value', but no last-known spindle speed is used, so most tapping lines will output the bare pitch as F.
**Confidence:** Medium — Does the upstream tapping operation always put S on each G84/G74 command? If not, should the last active spindle speed be used to compute the feed?

### RULE-004: Arc centers converted from incremental to absolute (Delta 40/50/60)
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:490-511`
**Plain English:** Because Dynapath controls need absolute arc centers, the I and J offsets on G2/G3 arcs are turned into absolute positions by adding the X and Y of the previous point.
**Specification:**
  Given ABSOLUTE_CIRCLE_CENTER = True, the previous move ended at X=50 mm, Y=20 mm, and the output is in inches (G70)
  When  a G2 arc with I=10, J=-5 is post-processed
  Then  the output is I2.362 J0.591: (10+50)/25.4 and (-5+20)/25.4, with 3 decimals
**Parameters:** ABSOLUTE_CIRCLE_CENTER=True (line 138); lastX/lastY/lastZ start at 0 for each operation (lines 340-342) and are updated after each command (lines 549-554); values are formatted by PostUtils.fmt(value, PRECISION, UNITS), which leaves a value unchanged only when UNITS=='G21' and otherwise divides it by 25.4 (Path/Post/Utils.py:311-317)
**Edge cases handled:** If ABSOLUTE_CIRCLE_CENTER is False, I and J are dropped from the output entirely. They are not output as incremental values.; lastX/lastY reset to 0 at the start of every operation, so if an operation starts with an arc before any X/Y move, the center is computed from 0,0; K on arcs: the check 'command == ("G18" or "G19")' reduces to command == 'G18', and command is G2/G3 at that point, so K is never output
**Suspected defect:** In metric mode this post uses UNITS='G71', but PostUtils.fmt only treats 'G21' as metric. Metric absolute arc centers are therefore divided by 25.4, which gives wrong I/J in mm programs. K on arcs is silently dropped because the G18/G19 check is always false.
**Confidence:** High

### RULE-005: Estlcam canned drill cycle expansion (G81/G82/G83 to G0/G1 moves)
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:499-631`
**Plain English:** Because the Estlcam controller has no canned drilling cycles, every G81 (simple drill), G82 (drill with dwell) and G83 (peck drill) is rewritten into explicit rapid and feed moves: get to retract height, rapid to the hole XY, feed to depth (G83 does it in pecks of Q), dwell if G82, then rapid back to retract height.
**Specification:**
  Given Metric output at precision 3, current Z = 5.000 mm, retract mode G99, and a G83 command with X=10, Y=20, Z=-3, R=2, Q=1, F=100 mm/min
  When  The command is post-processed
  Then  Output is: G0 X10.000 Y20.000; G1 Z2.000 F100.00 (current Z is above R, so it feeds down instead of rapiding); G1 Z1.000 F100.00; G0 Z2.000; G0 Z1.050; G1 Z0.000; G0 Z2.000; G0 Z0.050; G1 Z-1.000; G0 Z2.000; ... ending with G1 Z-3.000 F100.00 and G0 Z2.000. Each peck goes Q deeper than the last stop, and the rapid re-entry stops at last depth + 5% of Q.
**Parameters:** Peck re-entry clearance = 5% of Q (0.05 × Q, per NIST 3.5.16.4); TRANSLATE_DRILL_CYCLES = True (fixed); default DRILL_RETRACT_MODE = G98; drill feed format .2f
**Edge cases handled:** If R is below Z the cycle is not drilled. Only the comment '(drill cycle error: R less than Z )' is written; Retract plane: in G98 mode, if current Z >= R, the retract height becomes the current Z. In G99 mode (or when current Z < R) the retract height is R; If current Z < retract height, a G0 to the retract height is written first. If current Z > retract height, a G1 feed move (not a rapid) to the retract height is written after the XY rapid, because th…; G82 adds 'G4 P<dwell>' at the bottom using the P value as given; G83 with Q = 0 writes only the approach moves and no drilling moves; The feed rate in translated drill moves always uses 2 decimals, whatever the precision setting; When comments are on, the original cycle line is kept as a comment; G91 relative handling (offsets added to current XYZ) is in the code but cannot run (see suspected defect); Only XY-plane (G17) Z-axis drilling is supported. G18/G19 are not handled; Any exception during the move generation is ignored, which can leave a partly translated cycle
**Suspected defect:** Line 453 uses `command in ("G90")`, which is a substring test on a string and not a tuple test. G91 never matches, so MOTION_MODE is always G90 and the G91 relative-coordinate drill branch (lines 530-534) cannot run. Relative-mode programs would be drilled at the wrong absolute locations. Also, CURRENT_Z is not updated after a translated cycle, so the next cycle's retract decision uses the Z from before that cycle. Exceptions are silently swallowed (628-629).
**Confidence:** High

### RULE-006: RRF feed rate conversion and suppression
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/rrf_legacy_post.py:544-567`
**Plain English:** Feed rates are converted from FreeCAD's internal velocity to mm/min and written with the configured precision. They are left out on rapid moves and when zero. Lengths are converted to mm.
**Specification:**
  Given A G1 command with internal feed 10 mm/s and PRECISION 3
  When  The command is formatted
  Then  F600.000 is written (10 mm/s x 60 = 600 mm/min)
**Parameters:** UNIT_FEED_FORMAT=mm/min; PRECISION default 3 (--precision); RAPID_MOVES=[G0,G00]
**Edge cases handled:** G0/G00 with F: the F word is dropped; F <= 0: no F word; T is written as an integer; S, P, L as raw values; A/B/C formatted without unit conversion; X/Y/Z/U/V/W/I/J/K/R/Q converted to mm; Output parameter order is fixed: X Y Z A B C U V W I J K F S T Q R L P
**Confidence:** High

### RULE-007: Axis, offset and arc-centre values converted to the output unit and rounded to the set precision
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:609-643`
**Plain English:** Every length word (X,Y,Z,A,B,C,R,L,Q and in Kinetic I,J,P) is converted from FreeCAD's internal millimetres to the output unit (mm or inch) and printed with a fixed number of decimal places.
**Specification:**
  Given Output units metric, precision 3, a G1 command with X=12.34567 mm
  When  The command is post-processed
  Then  The line contains X12.346; with --inches (UCCNC precision stays 3 unless set, Kinetic switches to 4) X=25.4 mm prints X1.000 (UCCNC) / X1.0000 (Kinetic)
**Parameters:** PRECISION default 3 (both, --precision N); Kinetic --inches forces 4 (KineticNCBeamicon2_legacy_post.py:182). Length unit 'mm' or 'in'. Kinetic same logic at KineticNCBeamicon2_legacy_post.py:423-434.
**Edge cases handled:** UCCNC: I, J, K are formatted with precision but NOT unit-converted (uccnc_legacy_post.py:628-631) - in inch mode arc centres stay in mm; Rotary axes A/B/C are run through Length conversion too, so in inch mode degrees would be divided by 25.4; Rounding is Python format() (round-half-even on binary float)
**Suspected defect:** UCCNC emits I/J/K without unit conversion, producing wrong arc centres when --inches is used; A/B/C angles are unit-converted as if lengths.
**Confidence:** High

### RULE-008: Incremental (relative) coordinate calculation
**Category:** Calculation
**Priority:** P0
**Source:** `Path/Post/scripts/wedm_legacy_post.py:504-532`
**Plain English:** In relative mode each axis value is output as the distance from the previous position (new minus current) rather than the absolute position, and axes with no movement are left out; arc centre offsets I/J are always output as given.
**Specification:**
  Given Relative mode (--relative), current tracked X=10.000, and a command G1 X12.5 Y0 where current Y=0
  When  The command is translated
  Then  Output is 'G1 X2.500' (12.5-10 = 2.5); Y is omitted because its delta is 0; G91 is appended to the preamble
**Parameters:** Preamble gets '\nG91' appended (line 239); starting position X=0,Y=0,Z=0,F=0 (lines 423-424); I and J excluded from delta computation (line 504)
**Edge cases handled:** Deltas that are non-zero but round to zero at the output precision are dropped, but only for G0/G00/G1/G01 (lines 527-532); for arcs (G2/G3) a '-0.000' style word can be emitted; Each delta is rounded independently, so cumulative rounding drift can accumulate over many moves; Axes A/B/C/R/Q/L/P not yet seen have no tracked position, so their first appearance in relative mode raises a KeyError; Preamble still contains G90 before the appended G91; the later G91 wins on the machine; Postamble returns the machine to G90
**Suspected defect:** The tracked position is reset to X0 Y0 Z0 at the start of every parse() call (lines 400, 423-424), i.e. for every operation and every child of a compound, so the first incremental move of the second and later operations is computed from the origin rather than from where the previous operation ended. The global LOCATION set at line 240 is never used. This can produce wrong wire positions in multi-operation jobs.
**Confidence:** High

### RULE-009: Split-output filename numbering and section naming
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/Utils.py:176-213`
**Plain English:** Each output file is named template + '-<section>' + '-<sequence>' + extension. %S puts the sequence number in place, and %T/%t/%W/%O put the section name in place; when a token is used, the matching suffix is not appended. The first file (sequence 0) gets no sequence suffix, and a leading dash is trimmed.
**Specification:**
  Given Template 'Bracket', extension '.nc', and section names T1 then T2 set before each file
  When  two filenames are generated
  Then  The files are 'Bracket-T1.nc' (sequence 0, so no suffix) and 'Bracket-T2-1.nc'
**Parameters:** Sequence starts at 0 and increases by 1 for each file. Section tokens: %T (tool number), %t (tool controller label), %W (fixture), %O (operation). All four resolve to the same subpart name.
**Edge cases handled:** With %S in the template the number is always inserted, including 0, and no '-n' suffix is added.; Section tokens used when the output is not split give an empty string and a single warning.; An empty template that starts the name with '-' has the leading dash removed.
**Confidence:** High

### RULE-010: Arc discretization into linear moves
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/Utils.py:342-379`
**Plain English:** For controllers that cannot do arcs, each G2/G3 move is replaced by a chain of G1 moves along the arc. The chord deviation stays within a tolerance taken from the CAM preference LibAreaCurveAccuracy, defaulting to 0.01 mm.
**Specification:**
  Given A path containing G2 with feed F200 and no deflection argument, with the preference unset
  When  splitArcs runs
  Then  The arc is discretized with deflection 0.01. Each point after the start becomes G1 X/Y/Z F200. Non-arc commands pass through unchanged.
**Parameters:** Default deflection = 0.01 (preference 'User parameter:BaseApp/Preferences/Mod/CAM' / LibAreaCurveAccuracy). Arc commands = Path.Geom.CmdMoveArc.
**Edge cases handled:** The input must be a Path object, otherwise a TypeError is raised.; The first discretized point is skipped because the tool is already there.; The F word is carried onto each G1 only if the arc had one.; A deflection argument of 0 or a preference value of 0 falls back to 0.01.
**Confidence:** High

### RULE-011: Integer words truncated (tool, spindle speed, offsets)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:415-422`
**Plain English:** Tool number T, spindle speed S, and offset registers H and D are always printed as whole numbers by truncation, regardless of repeat settings.
**Specification:**
  Given A spindle command S=12000.7 and tool T=3.0
  When  Post-processed
  Then  Output is S12000 and T3 (int() truncation, no rounding, always emitted)
**Parameters:** UCCNC equivalent mandatoryParamInt = D,H,S,T (uccnc_legacy_post.py:567, 626-627)
**Edge cases handled:** Fractional spindle speeds are truncated down, not rounded; UCCNC lists D as mandatory but D is not in its parameter order list, so D is never output
**Confidence:** High

### RULE-012: KineticNC drilling rapid moves forced to retract height
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:436-448`
**Plain English:** In a Drilling operation, a rapid G0 without Z after a cycle has set R gets an explicit Z equal to the retract height R, so the machine travels at the safe plane.
**Specification:**
  Given Operation labelled 'Drilling', last R=3 mm, then 'G0 X50 Y20' with no Z
  When  Post-processed with default (OUTPUT_DOUBLES True)
  Then  Output 'G0 X50.000 Y20.000 Z3.000'
**Parameters:** Condition: command G0, no Z, Label=='Drilling', R previously seen
**Edge cases handled:** With --axis-modal (OUTPUT_DOUBLES False) the whole G0 line is dropped and the last command/position is not updated
**Suspected defect:** With --axis-modal the XY rapid repositioning between holes is silently discarded, which could drill subsequent holes at the wrong position.
**Confidence:** Medium — Was dropping the whole G0 in axis-modal mode intended, or should the XY move still be output?

### RULE-013: Feed rate conversion and suppression of zero feeds
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:438-449`
**Plain English:** Feed rates are converted from FreeCAD's internal velocity to mm/min or in/min and output only when greater than zero. In the Delta post, a feed equal to the previous one can be suppressed when axis-modal output is on.
**Specification:**
  Given internal feed 25 mm/s in a metric program
  When  a G1 with F=25 is post-processed
  Then  the output is F1500.000 (mm/min). An F of 0 is never output.
**Parameters:** UNIT_SPEED_FORMAT 'mm/min' or 'in/min'; positive-feed threshold > 0.0; doubles suppression via OUTPUT_DOUBLES=False (--axis-modal). Same conversion in dynapath_legacy_post.py:338-347, which has no doubles suppression.
**Edge cases handled:** Delta: with OUTPUT_DOUBLES True (default), every F is output even if unchanged; Dynapath 20: feed is printed with the coordinate precision (e.g. F1500.000), although its tooltip says feed is limited to whole numbers
**Suspected defect:** Dynapath 20 tooltip claims feed and speed are whole numbers, but the code formats them with 3 decimals (dynapath_legacy_post.py:56-58 vs 338-351).
**Confidence:** High

### RULE-014: Canned drilling cycle translation for Dynapath
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:512-535`
**Plain English:** Canned cycles are rewritten for Dynapath: peck depth Q becomes K, dwell P becomes L in seconds, and each G81-G85 cycle gets a second reference plane O equal to the operation's clearance height in addition to R (the safe height).
**Specification:**
  Given a G83 cycle with R=5 mm, Q=2 mm, in an operation with ClearanceHeight 20 mm, metric
  When  post-processed
  Then  the output contains K2.000, O20.000 and R5.000. A dwell P=0.5 becomes L0.5.
**Parameters:** QCYCLE_RANGE = G81, G82, G83, G84, G85; the O plane is inserted at list position 6; P is formatted to 1 decimal
**Edge cases handled:** O overrides R on the control. Operators can raise O manually to clear obstacles.; Q->K and P->L apply to any command, not only cycles; X/Y on cycle commands are always output, even when axis-modal suppression is on
**Confidence:** High

### RULE-015: Spindle warm-up dwell scaled by RPM
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:584-589`
**Plain English:** After every spindle start (M3/M4), a dwell is inserted so the spindle can reach speed. Its length in seconds is RPM / 1000.
**Specification:**
  Given the spindle speed last seen in this operation is S3000
  When  an M3 command is output
  Then  a dwell line L3.0 is added right after it
**Parameters:** DWELL_TIME initial 1 (enables the feature); formula (SPINDLE_SPEED/100)/10; commands M3, M03, M4, M04; 1 decimal
**Edge cases handled:** DWELL_TIME is a global that is overwritten by the result. If any computed dwell is 0 (e.g. S0), all later dwells are disabled for the rest of the session.; SPINDLE_SPEED is assigned inside parse without a global declaration (line 482), so it is a local variable. If M3/M4 comes before any S in the operation, it raises an unbound-variable error.; S on the same command as M3 is processed before the dwell check, so 'M3 S3000' works
**Suspected defect:** The local/global mix-up of SPINDLE_SPEED can crash post-processing. The persistent DWELL_TIME overwrite can permanently disable warm-up dwells after one zero-RPM start.
**Confidence:** High

### RULE-016: Estlcam unit conversion and numeric precision
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:413-436`
**Plain English:** Linear axis values (X, Y, Z, U, V, W, I, J, R, Q) are converted to the output length unit, and feed rates to the output speed unit. Values use 3 decimals in metric and 4 in inches. Feed rate is left off rapid moves and off any move whose feed is not positive. T and S values are written as integers. Rotary axes A/B/C are not converted.
**Specification:**
  Given The --inches option and a G1 command with X = 25.4 mm and F = 254 mm/min
  When  The command is formatted
  Then  The output is 'G1 X1.0000 F10.0000'
**Parameters:** PRECISION metric default = 3; inches = 4; UNITS G21/G20; speed units mm/min or in/min
**Edge cases handled:** If the preamble contains G21 the output is forced to metric, or to inches if it contains G20, but the precision set earlier is kept; When --precision is given it is stored as a string, and --inches overrides it to 4; D, P and L are written as raw values with no formatting; K is not in the parameter list, so K arc offsets are dropped; H appears in the integer branch but not in the parameter list, so it is never written
**Suspected defect:** K is missing from the parameter list (line 371-390), so arcs in the XZ or YZ planes would lose their K offset.
**Confidence:** High

### RULE-017: Fablin rapid feed injection
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/fablin_legacy_post.py:274-286`
**Plain English:** Fablin has no built-in rapid speed, so the first rapid (G0/G00) after any other kind of command gets an explicit feed equal to the configured rapid feed rate. Feed values in paths are written as given (no unit conversion) to 2 decimals, and coordinates to 4 decimals.
**Specification:**
  Given The default rapid feed of 10000 and the sequence G1 X5 F300 then G0 X10 then G0 X20
  When  The path is post-processed
  Then  The output is 'G1 X5.0000 F300.00', 'G0 X10.0000 F10000', 'G0 X20.0000' (no feed on the repeated rapid)
**Parameters:** RAPID_FEEDRATE = 10000 (default); coordinate format .4f; feed format .2f
**Edge cases handled:** --rapids-feedrate=N overrides the value, which is stored as text and written as given; Any F parameter on a rapid move is dropped; T is written as given. All other parameters use 4 decimals; K, C, H, D and P are not in the parameter list and are dropped
**Confidence:** Medium — P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (The rule matches the code. In legacy/freecad-cam/Path/Post/scripts/fablin_legacy_post.py:274-286, any F parameter is left off rapid moves (G0/G00). F is written with format ".2f" and no unit conversion, other axis words with ".4f", and T as a plain string. Then "F" + format(RAPID_FEEDRATE) is added…

### RULE-018: Output units, unit conversion and precision (FangLing)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:233-244`
**Plain English:** Axis values are converted from internal millimetres to the job's machine units (mm or inch) and formatted to a fixed number of decimals: 3 by default, or 4 when --inches is given.
**Specification:**
  Given An internal X of 25.4 mm with job MachineUnits='Imperial' and the --inches argument
  When  The move is output
  Then  The program header says G20 and X is written as X1.0000. With MachineUnits='Metric' and no flags, the header says G21 and X is written as X25.400.
**Parameters:** Default UNITS=G21, UNIT_FORMAT=mm, PRECISION=3; --inches: G20, in, PRECISION 4; --precision overrides the decimals; formatting uses fixed-point 'f' rounding (lines 298, 435-437)
**Edge cases handled:** MachineUnits other than Metric or Imperial aborts the export and returns None; The units word (G20/G21) is written into the header (line 220) before the job's MachineUnits is read, so the header can disagree with how the body values were converted; A job MachineUnits override changes the units but not PRECISION, so an Imperial job without --inches gets 3 decimals; T, H, D and S are converted with int(), which truncates instead of rounding
**Suspected defect:** The header units code is written before the per-job MachineUnits override runs, so a metric default header (G21) can precede inch-converted coordinates.
**Confidence:** High

### RULE-019: JTech modal and duplicate-value suppression
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/jtech_legacy_post.py:317-366`
**Plain English:** With --modal, a G-command that repeats the previous one is written without its command name. With --axis-modal, axis values and feed rates that equal the last known value are left out. Coordinates and feeds are converted to mm or inches with 3 or 4 decimals. T, H, D and S are written as integers.
**Specification:**
  Given --axis-modal is on, and G1 X10 Y5 F600 is followed by G1 X20 Y5 F600
  When  The path is post-processed
  Then  The second line is 'G1 X20.000' (Y and F are left out because they did not change)
**Parameters:** PRECISION default 3 (inches 4); OUTPUT_DOUBLES default True; MODAL default False
**Edge cases handled:** The starting position for comparison is X=-1, Y=-1, Z=-1, F=0, reset for each path object; Feed is never written on rapids or when it is not positive; With --inches the output is G20, in/min and precision 4. G21/G20 is written right after the preamble; With comments off, comment commands are skipped
**Suspected defect:** The output file is opened in binary mode ('wb') and written with a str (line 247-248), which fails under Python 3 for any real filename.
**Confidence:** High

### RULE-020: nccad feed rate scaling and number rounding
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/nccad_legacy_post.py:104-116`
**Plain English:** Feed rates are multiplied by 10 to turn FreeCAD's mm/s into nccad's units of 1/10 mm/s. Every parameter value is rounded to 5 decimals because nccad9 cannot read exponent notation.
**Specification:**
  Given The command 'G1 X10.123456 F5'
  When  It is posted for nccad9
  Then  Output is 'G1 X10.12346 F50'
**Parameters:** Feed multiplier 10; rounding 5 decimal places (Python round, ties to even)
**Edge cases handled:** Parameters are written in the command's own dictionary order, not a fixed order; No unit conversion for lengths: raw internal mm are written; No check for inactive operations or non-path objects
**Confidence:** Medium — P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (I checked this against legacy/freecad-cam/Path/Post/scripts/nccad_legacy_post.py:104-116. The logic is described correctly. For every command except M6 and M3, the code writes the command name, multiplies the F value by 10 (line 113), and writes each value as str(round(value, 5)) (line 116). The con…

### RULE-021: Arc output as radius R when sweep is at most 180 degrees (Philips/Maho)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/philips_legacy_post.py:294-319`
**Plain English:** An arc is output with radius R = sqrt(I squared + J squared) when the center lies on the side of the chord that makes the arc 180 degrees or less. Otherwise it is output with an explicit center.
**Specification:**
  Given Previous point (0,0), and the command G2 X10 Y0 I5 J0
  When  The arc is output with USE_RADIUS_IF_POSSIBLE=True
  Then  centerY = 0 + 0 = 0 and the chord midpoint Y is 0. Since lastX < x and centerY <= midY, the arc qualifies and is written as R5.000 (the word is G3 because of the G2/G3 swap) instead of I/J
**Parameters:** USE_RADIUS_IF_POSSIBLE=True; AXIS_DECIMALS=3; r = sqrt(I^2 + J^2); G2 test: (lastX==x and ((lastY<y and I>=0) or (lastY>y and I<=0))) or (lastX<x and centerY<=midY) or (lastX>x and centerY>=midY); G3 uses the mirrored inequalities (lines 300-319, applied at 458-484)
**Edge cases handled:** The test only compares Y of the center to the Y midpoint of the chord, not the true perpendicular side, so it can misclassify sloped chords; Exactly 180 degrees (center on the chord) qualifies, and R is then ambiguous on many controls; R is always positive; no negative-R convention is used; The test uses the unswapped command name, while the output word is swapped; If I is present without J, or X/Y are missing from the arc, a KeyError is raised; lastX/lastY start at 0 at the start of the export, not the real start position
**Suspected defect:** The 'under 180 degrees' test compares the center Y with the chord's mid-Y instead of testing which side of the chord line the center is on. For diagonal chords this can choose R for arcs larger than 180 degrees, which produces the wrong (complementary) arc on the machine.
**Confidence:** Medium — Has the R-vs-center decision been validated on the Maho for diagonal chords? Should the rewrite use a proper cross-product side test, with an explicit rule for exactly 180 degrees?

### RULE-022: Feed, spindle and tool number formatting (Philips/Maho)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/philips_legacy_post.py:438-457`
**Plain English:** Feed is written with 2 decimals in the program units and left out when it is zero. Spindle speed is written with 0 decimals and no unit conversion. Tool T and offset H are written as integers.
**Specification:**
  Given The parameters F=0, then F=250.5, S=1200.7 and T=3
  When  They are output
  Then  F0 is left out, F250.50 is written, S is written with 0 decimals and no unit conversion (rounding as done by PostUtils.fmt), and T3 is written
**Parameters:** FEED_DECIMALS=2; SPINDLE_DECIMALS=0; AXIS_DECIMALS=3; SUPPRESS_ZERO_FEED=True; UNITS from the selected objects' MachineUnits ('Metric' gives G21, anything else gives G20)
**Edge cases handled:** Any MachineUnits other than 'Metric' is treated as inches; The unit conversion is delegated to PostUtils.fmt
**Confidence:** Medium — Confirm that PostUtils.fmt converts mm to inches for G20 and rounds half-up. Is treating any non-'Metric' unit as inch intended?

### RULE-023: Arc center converted from relative to absolute (Philips/Maho)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/philips_legacy_post.py:477-515`
**Plain English:** When an arc cannot use R, its center is written in absolute coordinates (I + last X, J + last Y). The radius is added as a comment, and J is written as K when the Y and Z axes are swapped.
**Specification:**
  Given Previous point (10,10), and the command G2 X10 Y30 I-5 J10 (taken to be over 180 degrees by the test)
  When  It is output with ABSOLUTE_CIRCLE_CENTER=True, RADIUS_COMMENT=True and SWAP_Y_Z=True
  Then  The words output are (R11.180) I5.000 K20.000
**Parameters:** ABSOLUTE_CIRCLE_CENTER=True; RADIUS_COMMENT=True; SWAP_Y_Z=True; AXIS_DECIMALS=3
**Edge cases handled:** The K branch (lines 516-548) is dead code because K is not in the params list. If it ran, it would output J (not K) and could use unset i/j; lastX/lastY/lastZ are updated only after the whole command has been processed; The radius comment is always in brackets, whatever the COMMENT symbol setting
**Suspected defect:** In the unreachable K branch, the code appends j instead of k (lines 544-548), so arcs in other planes would output the wrong center if the branch were ever enabled.
**Confidence:** High

### RULE-024: RML arc approximation by line segments
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/rml_legacy_post.py:137-203`
**Plain English:** RML has no arc command, so a planar G2/G3 arc is split into 64 straight segments at the current Z height. Helical arcs (X, Y and Z all given) produce no motion.
**Specification:**
  Given Current position (0,0), Z = -1, and 'G2 X10 Y0 I5 J0'
  When  It is converted
  Then  The arc on the 5 mm radius circle centred at (5,0) is cut into 64 points, each output as a 'Z x,y,-40;' 3D move
**Parameters:** steps = 64 (fixed, not based on chord error); center = last point + (I,J); radius = |center - last point|
**Edge cases handled:** G2 and G3 are handled the same way: direction is ignored and the arc always runs counter-clockwise from p0 to p1; Only the XY feed speed (VS) is updated for arcs
**Suspected defect:** Arc direction is ignored, so a clockwise G2 can follow the opposite arc. Parsed parameters are non-empty strings, so any arc line that also has Z (which FreeCAD normally emits) takes the 'helical' branch and outputs no motion at all.
**Confidence:** Medium — Do FreeCAD paths sent to Modela machines include Z on G2/G3 lines? If they do, arcs are silently dropped. Is that a known limitation?

### RULE-025: RML speed commands with change detection
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/rml_legacy_post.py:160-175`
**Plain English:** XY speed (VS) and Z speed (!VZ) are sent only when they are positive and differ from the last value sent. The program starts with XY speed 2.0 and Z speed 1.0.
**Specification:**
  Given Current XY speed 2.0, and a G1 with F2
  When  It is converted
  Then  No VS command is sent (unchanged), and '!VZ2.0;' is sent because the Z speed changes from 1.0
**Parameters:** Initial speeds VS2.0, !VZ1.0 (line 244); one decimal place; the G1 F value is used for both XY and Z speed
**Edge cases handled:** F <= 0 or missing: no speed command; F is used as-is with no unit conversion
**Confidence:** Medium — Which units does the Modela expect for VS/!VZ (mm/s?), and do they match the F units in Path.toGCode() output?

### RULE-026: RML coordinate conversion to Roland device units
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/rml_legacy_post.py:89-91`
**Plain English:** Millimetre positions are turned into Roland Modela device steps at 40 steps per mm (0.025 mm each). The fractional part is cut off, not rounded.
**Specification:**
  Given A target X of 12.34 mm and an X of -0.01 mm
  When  The coordinates are converted
  Then  12.34 mm -> 493 (40 x 12.34 = 493.6, truncated) and -0.01 mm -> 0 (truncates toward zero)
**Parameters:** Resolution factor 40 steps/mm
**Edge cases handled:** Truncation toward zero means negative values move toward the origin
**Suspected defect:** Truncating instead of rounding gives up to 0.025 mm systematic error, biased toward zero.
**Confidence:** Medium — Is 40 steps/mm right for every supported MDX model, and should conversion round to nearest?

### RULE-027: RML motion translation (rapid, linear, drill)
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/rml_legacy_post.py:94-223`
**Plain English:** Rapids become pen-up moves (PU x,y). Linear feeds with X, Y and Z become 3D 'Z x,y,z' moves, and XY-only feeds become pen-down 'PD x,y'. A G81 hole is a pen-up move over the hole, then a feed to depth. G80 lifts the tool (PU;).
**Specification:**
  Given State Z = 1 and the command 'G1 X10 Y5 Z-1 F3'
  When  It is converted
  Then  Output is 'VS3.0;', '!VZ3.0;', 'Z400,200,-40;'
**Parameters:** Device unit factor 40/mm; G81 feed goes to Z speed only
**Edge cases handled:** G0 with only Z: outputs 'PU;' and records Z in state; G1 with only Z (plunge): records Z in state but outputs no motion; G81 ignores R and P and does no retract until G80
**Suspected defect:** A Z-only G1 plunge outputs nothing, so the cutter does not move to depth until the next 3D move. Commands like 'G00'/'G01' are not recognised and are skipped as not implemented.
**Confidence:** Medium — Should Z-only feed moves output a 3D 'Z' command at the current XY?

### RULE-028: RRF peck drilling (G83) depth sequence
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:742-766`
**Plain English:** A peck hole is drilled in steps of Q from R downward. After each peck the drill rapids to R to clear chips, then rapids back to half a peck above the last depth. Any remainder smaller than Q is drilled as a final partial peck.
**Specification:**
  Given R = 2 mm, Z = -5 mm, Q = 2 mm (chip space = 1 mm), G99
  When  A G83 hole is translated
  Then  G1 Z0; G0 Z2; G0 Z1; G1 Z-2; G0 Z2; G0 Z-1; G1 Z-4; G0 Z2; G0 Z-3; G1 Z-5; G0 Z2 (retract)
**Parameters:** chip_Space = 0.5 x Q (hard-coded); first peck depth = R - Q
**Edge cases handled:** Exact multiple: when a peck lands exactly on Z, the loop stops with no extra moves; G82 dwell: after the single-pass feed, 'G4 S<P>' is output, with the P value used as seconds (lines 736-740)
**Suspected defect:** If Q is larger than the depth from R to Z (R - Q < Z, e.g. R=1, Z=0, Q=2), the while loop never runs. The hole is not drilled, but the XY rapid, the move to R and the retract are still output. Separately, G82 passes P straight into 'G4 S', so if P is in milliseconds the dwell is 1000x too long.
**Confidence:** Medium — Does an upstream G82 P value mean seconds or milliseconds? And should a G83 with Q bigger than the hole depth drill the full depth in one pass?

### RULE-029: Feed rate conversion and output
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:467-484`
**Plain English:** The feed rate is converted from the internal velocity unit to mm/min (or in/min) and written only when it is greater than zero and the move is not a rapid; with axis-modal enabled it is written only when it changes.
**Specification:**
  Given A G1 command with internal feed F=10 mm/s, metric units, precision 3
  When  The command is translated
  Then  Output includes 'F600.000' (10 mm/s x 60)
**Parameters:** UNIT_SPEED_FORMAT 'mm/min' default, 'in/min' for inches; initial tracked F = 0.0 (line 423)
**Edge cases handled:** F of 0 or negative is silently omitted; F is not scaled by the --scale factor; With --axis-modal an unchanged F is not repeated
**Confidence:** High

### RULE-030: Coordinate scaling, unit conversion and number format
**Category:** Calculation
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:515-537`
**Plain English:** Each coordinate is multiplied by an integer scale factor, converted to the output unit (mm or inch), rounded to a fixed number of decimals, optionally given an explicit '+' sign and optionally zero-padded to a fixed width.
**Specification:**
  Given Absolute mode, scale 1, metric, precision 3, X = 25.4 mm
  When  The coordinate is written
  Then  Output is 'X25.400'; in inch mode (precision 4) it is 'X1.0000'; with --force-sign it is 'X+25.400'; with --fixed-length 8 it is 'X0025.400'
**Parameters:** SCALE from --scale default 1, parsed with int() (line 212); PRECISION default 3 (line 160), 4 when --inches (line 223); FIXED_LENGTH default 0 (line 214); FORCE_SIGN default False; sign counted outside fixed length (line 535)
**Edge cases handled:** Scale must be an integer; a value like '0.5' fails parsing and the whole export returns None; Zero gets a '+' sign under --force-sign (pos >= 0); Fixed-length pads leading zeros (zfill) although the code comment says 'trailing zeros'; Two-digit codes option rewrites 2-character command words with a 0 (G1 -> G01, M6 -> M06) (lines 565-566); T, H, D and S words are output as integers with no scaling or precision (lines 485-492)
**Confidence:** High

### RULE-031: Comment delimiter rewriting
**Category:** Calculation
**Priority:** P2
**Source:** `Path/Post/Utils.py:332-339`
**Plain English:** When a machine uses a one-character comment symbol, '(' is replaced by that symbol and ')' is removed. Multi-character symbols leave the comment unchanged.
**Specification:**
  Given The comment '(Drill holes)' and comment symbol ';'
  When  fcoms runs
  Then  The result is ';Drill holes'
**Parameters:** Only a one-character symbol triggers rewriting.
**Edge cases handled:** A symbol of length 0 or 2 or more returns the string unchanged.
**Confidence:** High

### RULE-032: Output path token substitution
**Category:** Calculation
**Priority:** P2
**Source:** `Path/Post/Utils.py:55-73`
**Plain English:** In the output folder, %D becomes the folder of the job's document, %d the document label, %j the job label, and %M the user macro folder.
**Specification:**
  Given A document saved at /parts/bracket.FCStd with label 'Bracket' and job 'Job001'
  When  the path '%D/%j' is resolved
  Then  The result is '/parts/Job001'
**Parameters:** %D falls back to '.' when the document is unsaved.
**Edge cases handled:** %M takes os.path.dirname of the macro folder. For a macro folder with a trailing separator this is the folder itself. Without one it is the parent folder.
**Suspected defect:** Applying dirname() to the macro folder can resolve to the macro folder's parent.
**Confidence:** Medium — Should %M be the user macro folder itself or its parent? The dirname() call gives different results depending on whether getUserMacroDir() returns a trailing slash.

## Validation

### RULE-033: RRF drill-cycle validation and retract height
**Category:** Validation
**Priority:** P0
**Source:** `Path/Post/scripts/rrf_legacy_post.py:692-723`
**Plain English:** RRF has no canned drill cycles, so each G81/G82/G83 hole is expanded into G0/G1 moves. A hole whose R plane is below its final depth is rejected. The retract height is the starting Z (G98) when that is above R, otherwise R.
**Specification:**
  Given Retract mode G98, current Z = 10 mm, hole at X5 Y5 with R = 2 mm, Z = -5 mm
  When  A G81 hole is translated
  Then  Output is G0 X5 Y5, G0 Z2, G1 Z-5 F<feed>, G0 Z10 (retract to the initial Z because 10 > 2). With G99, the final retract would be G0 Z2.
**Parameters:** DRILL_RETRACT_MODE default G98, updated by any G98/G99 in the path (lines 581-582); TRANSLATE_DRILL_CYCLES default True; drill feed always formatted to 2 decimals in mm/min
**Edge cases handled:** R < Z: only the comment '(drill cycle error: R less than Z )' is written and the hole is skipped; Current Z below the retract height: a rapid up to the retract height is made before the XY move; With translation on, G80/G98/G99 are written as comments (lines 338-339, 625-627); CURRENT_Z is None if no motion came before the cycle, so the comparison would raise in Python 3
**Suspected defect:** SUPPRESS_COMMANDS is a module global that gets G80/G98/G99 appended on every export call (line 339), so it grows across exports. Also, CURRENT_Z being None before any move makes the retract comparison fail.
**Confidence:** High

### RULE-034: Allowed substitution tokens in output path and filename
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/Utils.py:96-147`
**Plain English:** Only %D, %d, %M and %j may appear in the output folder, and only %j, %d, %T, %t, %W, %O and %S may appear in the filename. Any other %-token is removed with a warning.
**Specification:**
  Given A configured output file '/out/%x/%j_%Q.nc'
  When  the filename generator validates the template
  Then  '%x' is removed from the path and '%Q' from the filename, with a warning for each
**Parameters:** Valid path tokens: D, d, M, j. Valid filename tokens: j, d, T, t, W, O, S.
**Edge cases handled:** The check matches '%' plus any single character, so a literal '%%' or '% ' is also removed.
**Confidence:** High

### RULE-035: Export eligibility of selected objects
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:202-228`
**Plain English:** Export aborts with no output if any selected object is not a path; inactive operations are skipped; compounds are processed recursively and non-path children (e.g. stock) ignored.
**Specification:**
  Given Selection containing a non-path object
  When  Export is invoked
  Then  Message 'the object X is not a path...' and nothing is returned or written
**Parameters:** Same at uccnc_legacy_post.py:416-465 and recursion at 577-590 / Kinetic 356-366
**Edge cases handled:** Invalid arguments also abort export (returns None); filename '-' returns G-code without writing a file
**Confidence:** High

### RULE-036: KineticNC unsupported drilling codes removed
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:376-382`
**Plain English:** Because KineticNC/Beamicon2 does not support them, retract-mode codes G98/G99 in a Drilling operation and the boring cycle G85 anywhere are replaced by a comment instead of being output.
**Specification:**
  Given An operation labelled exactly 'Drilling' containing G98, and any operation containing G85
  When  Post-processed
  Then  Lines '(G98 removed as KineticNC do not support it)' and '(G85 removed ...)' are written instead of the commands, and their parameters are dropped
**Parameters:** Op label match 'Drilling' (exact, case-sensitive); removed codes G98, G99 (Drilling only), G85 (all)
**Edge cases handled:** Drilling ops renamed (e.g. 'Drilling001') keep G98/G99; G85 removal drops the whole boring move including its XY/Z; Removal comment is emitted even when --no-comments
**Suspected defect:** Matching on Label means renamed or second drilling operations ('Drilling001') still emit unsupported G98/G99.
**Confidence:** Medium — Should G98/G99 removal key off operation type rather than the user-editable Label 'Drilling'?

### RULE-037: Suppression of words after a canned cycle
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:476-480`
**Plain English:** To stop extra XY moves appearing between canned-cycle holes, the words built so far on a line are discarded when the previous command was a canned cycle.
**Specification:**
  Given the previous command was G81
  When  the next command has a parameter not handled by an earlier branch, e.g. Z (not at clearance), A or B
  Then  everything collected for that line so far is discarded, and only later parameters (F, S, T, Q, R, P...) survive
**Parameters:** QCYCLE_RANGE G81-G85
**Edge cases handled:** The condition '(param == "X" or "Y")' is always true, so it fires for any parameter that reaches this branch, not just X/Y; A repeated G81 with X, Y, Z, R, F loses its G81, X and Y when Z is processed. The emitted line becomes 'F... O... R...' or similar.
**Suspected defect:** An operator-precedence bug (`param == "X" or "Y"`) makes this wipe the whole line for any later parameter after a cycle. This can drop motion commands such as the retract move after a cycle.
**Confidence:** Medium — What should the output be for the line right after a canned cycle? Which words should be suppressed: only repeated X/Y, or nothing?

### RULE-038: Export requires only path objects; message handling with comments off
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_legacy_post.py:209-214`
**Plain English:** If any selected object is not a toolpath, the export is aborted and no file is written. Inside a compound, non-path members such as stock are skipped silently.
**Specification:**
  Given a selection containing a Stock object without a Path
  When  export is called
  Then  a message tells the user to select only paths and compounds, and nothing is written
**Parameters:** The same check is in dynapath_4060_legacy_post.py:215-220. Non-path group members are skipped at dynapath_legacy_post.py:320-321 and 4060:384-385.
**Edge cases handled:** A 'message' command with comments off sets out = [], which throws away all output built so far for that operation and then causes a type error (legacy 368-372, 4060 565-569); Machine travel limits CORNER_MIN/CORNER_MAX are declared (legacy 145-146, 4060 135-136) but never enforced
**Suspected defect:** The message/comments-off branch replaces the output string with a list, which crashes or loses output. Declared machine travel limits are not checked, and the Dynapath 20 values look wrong (Y max -355 < Y min 0, Z max -150).
**Confidence:** High

### RULE-039: Estlcam operation eligibility (skip G54 and inactive operations)
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:257-274`
**Plain English:** Each selected object must be a path. The export stops with no output at the first object that is not. Operations labelled 'G54' and operations that are not active are skipped.
**Specification:**
  Given A selection containing a fixture operation labelled 'G54', a disabled profile operation and an active pocket
  When  Export runs
  Then  Only the active pocket produces G-code
**Parameters:** Skip label = 'G54'
**Edge cases handled:** A non-path object stops the export and returns None (nothing is written), even if earlier objects were valid; Whether an operation is active is decided by PathUtil.activeForOp
**Suspected defect:** The check for non-path objects happens inside the main loop, after the header and preamble are built. A non-path object anywhere in the list throws away all output.
**Confidence:** High

### RULE-040: Message commands wipe accumulated output when comments are off
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:476-480`
**Plain English:** A 'message' command is meant to be written as a comment-like line without its command name. In all three post processors, when comments are off, the code resets the output buffer to an empty list instead of skipping the line.
**Specification:**
  Given Comments are disabled and a path contains a 'message' command partway through
  When  The path is parsed
  Then  All G-code produced so far for that path is discarded. The buffer becomes a list, and later string appends add single characters to it, so the output is corrupted or the export fails
**Parameters:** none
**Edge cases handled:** The same code exists in fablin_legacy_post.py:301-305 and jtech_legacy_post.py:372-376
**Suspected defect:** `out = []` throws away output and changes the buffer from a string to a list. The intended behaviour was probably to drop only the message line.
**Confidence:** Medium — When comments are disabled, should a 'message' command be dropped silently, or should it still be written in some form?

### RULE-041: Unsupported commands removed for 2-axis plasma (FangLing)
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:400-411`
**Plain English:** Because the FangLing cutter has no Z axis, rapid moves with no X or Y target are dropped, G54 work-offset selections are dropped, and Z values are never output.
**Specification:**
  Given Path commands G0 Z5, G54, G0 X10 and G1 X10 Y5 Z-1
  When  They are post-processed
  Then  G0 Z5 and G54 produce no output line, G0 X10 is output as G0 X10.000, and G1 is output as G1 X10.000 Y5.000 with the Z dropped
**Parameters:** Output parameter whitelist: X Y A B C I J F S T Q R L H D P (no Z, no K)
**Edge cases handled:** The 'vertical move detected' branch only prints a message. The actual removal happens in the later 'no X and no Y' check, which also removes rapids that only carry A/B/C or F; A G1/G2/G3 with only Z is still output as a bare command word; With --modal on, a removed command that matches the previous command makes outstring.pop(0) run on an empty list (IndexError), or remove a different element
**Suspected defect:** In MODAL mode, a filtered command that repeats the previous one calls pop(0) on an empty list, which raises an exception (lines 414-416). For an Adaptive op with unset rapids, it can remove the warning text instead of the command.
**Confidence:** High

### RULE-042: RRF operation selection and non-path abort
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:355-368`
**Plain English:** Only active operations are posted. If any selected object is not a toolpath, the whole export stops and no file is written.
**Specification:**
  Given A selection of [ProfileOp (active), DrillOp (inactive), Stock body (no Path)]
  When  export runs
  Then  ProfileOp is posted and DrillOp is skipped. When the loop reaches Stock, a message is printed and export returns None. No file is written for any operation.
**Parameters:** Activity is decided by PathUtil.activeForOp(obj)
**Edge cases handled:** Inside compounds/groups (parse, lines 514-524), non-path children such as stock are skipped silently and do not abort
**Confidence:** High

### RULE-043: UCCNC unit selection with profile warning
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:361-373`
**Plain English:** UC-CNC ignores G20/G21, so units are only declared in a comment; if --inches or --metric changes the default, a WARNING comment is written telling the operator to check the UC-CNC profile.
**Specification:**
  Given Default metric, export with --inches
  When  Exported
  Then  Output contains '(Units: 'in' and 'in/min')' and '(WARNING: Units default changed, check your UC-CNC profile)', warning count 1; no G20 is emitted
**Parameters:** UNITS_METRIC G21/mm/mm/min default; UNITS_US_IMP G20/in/in/min; warning at uccnc_legacy_post.py:444-447
**Edge cases handled:** If both --inches and --metric are given, metric wins (applied last); Unit globals persist between exports, so a later export with no flag stays in inches and no warning is raised
**Confidence:** High

### RULE-044: Operation selection and path-object validation
**Category:** Validation
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:262-312`
**Plain English:** Export is refused if any selected object is not a path; inactive operations and operations whose label is in the user's ignore list are skipped.
**Specification:**
  Given A selection of three path operations 'Profile', 'Pocket', 'Contour' with --ignore-operations 'Pocket' and 'Contour' marked inactive
  When  Export runs
  Then  Only 'Profile' is posted; if a non-path object (e.g. stock solid) were selected, nothing is exported and None is returned
**Parameters:** IGNORE_OPERATIONS from comma-separated --ignore-operations (line 245); label matching is exact and case-sensitive
**Edge cases handled:** Default empty ignore option yields [''], so an operation with an empty label would be ignored; Machine name/units are read from the job before the ignore check, so an ignored operation can still change the units used by later operations; Inside a compound, children without a Path (e.g. stock) are silently skipped (lines 435-436); Invalid arguments cause export to return None with no output
**Confidence:** High

### RULE-045: G-code line word parsing
**Category:** Validation
**Priority:** P2
**Source:** `Path/Post/Utils.py:283-308`
**Plain English:** A G-code line is split on spaces. The first word is the command, or 'message' if it starts with '('. Each later word is stored by its first letter (the axis or parameter) with the rest as its value.
**Specification:**
  Given The line 'G1 X10 Y5 F300'
  When  stringsplit parses it
  Then  command='G1', X='10', Y='5', F='300', and all other fields are None
**Parameters:** Pre-seeded keys: command, X, Y, Z, A, B, F, T, S, I, J, K, txt.
**Edge cases handled:** For a comment line, only the first space-separated word goes into txt.
**Suspected defect:** Double spaces create an empty word, and word[0] then raises an IndexError. A multi-word comment is cut down to its first word, and the remaining words are parsed as parameters.
**Confidence:** Medium — Are callers expected to pass only single-space-separated lines? Multiple spaces or a comment containing spaces are not handled correctly.

### RULE-046: Redundant G98/G99 and modal or duplicate output suppression
**Category:** Validation
**Priority:** P2
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:570-572`
**Plain English:** G98 is never output because Dynapath does not use it. G99 is dropped inside Drilling operations. Optionally, repeated G-codes (--modal) and unchanged axis values (--axis-modal) are suppressed.
**Specification:**
  Given a Drilling operation path containing G99 then G81, and --axis-modal enabled
  When  post-processed
  Then  the G99 line is omitted, and an axis word equal to its previous value is not repeated
**Parameters:** MODAL default False (line 116, lines 401-404); OUTPUT_DOUBLES default True (line 117, lines 536-542); the initial position is set to X=-1, Y=-1, Z=-1, F=0 so the first move is always output (line 372)
**Edge cases handled:** G99 is only dropped when the operation Label is literally 'Drilling'. Renamed drilling ops keep G99.; The Dynapath 20 post supports MODAL only as a hard-coded constant (False) and has no doubles suppression
**Confidence:** High

## Lifecycle

### RULE-047: Canned drill cycle termination (G80 insertion)
**Category:** Lifecycle
**Priority:** P0
**Source:** `Path/Post/Utils.py:382-482`
**Plain English:** A canned drilling cycle stays active over consecutive drill moves that differ only in X/Y. A G80 cancel is inserted whenever any other parameter changes, the retract mode changes, a non-drill command appears, or the path ends.
**Specification:**
  Given A path with G81 X0 Y0 Z-5 R2 F100, then G81 X10 Y0 Z-5 R2 F100, then G81 X20 Y0 Z-8 R2 F100, then G0 Z10
  When  cannedCycleTerminator processes the path
  Then  Output is G98, G81(X0), G81(X10), G80, G98, G81(X20, Z-8), G80, G0 Z10. The first two drills share one cycle. The Z change ends it and starts a new one. The G0 ends the second cycle.
**Parameters:** States: cycle inactive / cycle active. Drill commands = CmdMoveDrill + GCODE_DRILL_EXTENDED. Parameters compared = all parameters except X and Y (Z, R, F, Q, P, etc.). Inserted G80/G98/G99 carry a copy of the cycle's annotations.
**Edge cases handled:** A literal G80 already in the path sets the cycle to inactive and clears all retract-mode tracking. No extra G80 is added before it.; Any non-drill command (including comments or G0) ends an active cycle with a G80.; An explicit G98/G99 that differs from the active cycle's retract mode ends the cycle with a G80 before the new mode is emitted.; A cycle still active at the end of the path gets a trailing G80.; An inserted G80 copies the annotations of the last cycle command, so posts that key on annotations (for example linuxcnc rigid tapping on 'operation') still recognize it.
**Confidence:** High

### RULE-048: Plasma torch on/off and pierce delay inferred from motion transitions (FangLing)
**Category:** Lifecycle
**Priority:** P0
**Source:** `Path/Post/scripts/fangling_legacy_post.py:378-392`
**Plain English:** The torch is a two-state machine (off/on) driven only by motion type: a cutting move right after a rapid turns the torch on and waits 1 second to pierce, and a rapid right after a cutting move turns the torch off.
**Specification:**
  Given A FangLing job whose path contains G0 X10 Y10 followed by G1 X50 Y10, then G0 X0 Y0
  When  The post processor walks the commands
  Then  Before the G1 it emits M07 (torch on) and G4 P1 (pierce delay), with comments '(Torch On)' and '(Pierce Delay)' if comments are enabled; before the trailing G0 it emits M08 (torch off). The postamble always ends with M8, G90 G40, M2, so the torch is off at program end.
**Parameters:** Torch on = M07; torch off = M08; pierce dwell = G4 P1 (1 time unit, hardcoded); cutting moves = G1/G2/G3; rapids = G0/G00; postamble = M8 / G90 G40 / M2
**Edge cases handled:** lastcommand starts as None, so if the first motion in an operation is a cut with no rapid before it, no M07 is emitted and the torch is never turned on for that cut; lastcommand resets per operation (per parse call), so a cut that continues across an operation boundary gets no torch-on; For Adaptive ops, rapids rewritten to G1 are stored as lastcommand='G1', so the next real cut after them gets no M07; a following original G0 still triggers M08; Transitions are checked against c.Name (the original), but lastcommand stores the rewritten command; M07/M08 normally mean mist/flood coolant on most controls; here they are repurposed as torch control
**Suspected defect:** No torch-on is emitted when an operation starts with a cutting move and no prior rapid. Also, for Adaptive ops the converted rapids hide the next rapid-to-cut transition, so the torch may not relight.
**Confidence:** High

### RULE-049: JTech laser on/off around feed moves
**Category:** Lifecycle
**Priority:** P0
**Source:** `Path/Post/scripts/jtech_legacy_post.py:307-313`
**Plain English:** For the JTech laser, the laser is turned on (M03) and given a pre-heat dwell when the machine goes from a rapid move to a cutting move. It is turned off (M05) when it goes from a cutting move back to a rapid move.
**Specification:**
  Given The default power-on delay of 255 ms and the sequence G0 X0 Y0 then G1 X10 F600 then G0 X20
  When  The path is post-processed
  Then  Before the G1 the output has 'M03' and 'G4 P0.255'. Before the second G0 it has 'M05'
**Parameters:** PRE_FEED = 'M03\nG4 P{delay_s}'; POST_FEED = 'M05'; power-on-delay default '255' ms, converted to seconds (/1000)
**Edge cases handled:** Cutting moves are G1/G01/G2/G02/G3/G03 and rapids are G0/G00; Previous-command state is reset for each path object, and a path starting with a cutting move gets no M03, so the laser stays off until a rapid-to-feed change; The program frame is preamble 'M05 S0, G90, <units>' and postamble 'M05 S0, M2', so the laser is off at start and end; M6 tool changes are dropped entirely
**Suspected defect:** The help text says the delay default is 0, but the argument default is '255' ms (0.255 s). The module constant POWER_ON_DELAY = 0 is always overwritten. Also, a path that starts with a cutting move never turns the laser on.
**Confidence:** High

### RULE-050: Operation filtering and per-operation coolant
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:242-289`
**Plain English:** Inactive operations are skipped. For each active operation, coolant is turned on before the toolpath (Flood = M8, Mist = M7) and off after it (M9).
**Specification:**
  Given an active operation with coolant mode 'Flood'
  When  the operation is exported
  Then  M8 is output before its toolpath and M9 after it. An inactive operation produces no output.
**Parameters:** Flood->M8, Mist->M7, any mode other than 'None'->M9 at the end of the operation
**Edge cases handled:** A coolant mode other than None/Flood/Mist gets M9 at the end but no turn-on code; The Dynapath 20 post has no coolant handling or active check. It relies on the postamble M09 (dynapath_legacy_post.py:88).
**Confidence:** High

### RULE-051: Estlcam drill retract mode and motion mode tracking
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:441-454`
**Plain English:** The post processor tracks the machine's last known X/Y/Z from motion commands (G0-G3), the drill retract mode (G98/G99) and the motion mode. Drill cycle translation uses these values.
**Specification:**
  Given The drill retract mode starts as G98 and the motion mode starts as G90
  When  A G99 command appears, followed by G1 Z-2
  Then  The retract mode becomes G99 and the current Z becomes -2 mm. Later drill cycles retract to R and not to the current Z
**Parameters:** MOTION_COMMANDS = G0,G00,G1,G01,G2,G02,G3,G03; initial CURRENT_X/Y/Z = 0
**Edge cases handled:** Position is updated only by G0/G00/G1/G01/G2/G02/G3/G03 and only for the axes present in the command; The state is held in module globals that are never reset between exports, so position and modes carry over from one export call to the next
**Suspected defect:** Globals persist across exports (no reset), and the G90/G91 tracking is broken by the string-substring test at line 453.
**Confidence:** High

### RULE-052: Program framing and work origin (FangLing)
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:199-259`
**Plain English:** A program is a header, then the preamble (G90), the units code, and G92 X0 Y0, which sets the torch's current position as the work origin. Then every active path operation is output in order, followed by the postamble.
**Specification:**
  Given A selection of three operations, one of which is disabled
  When  Export runs
  Then  Only the two active operations are output, between 'G90 / G21 / G92 X0 Y0' and 'M8 / G90 G40 / M2'. With --line-numbers, numbering starts at N110 and goes up by 10.
**Parameters:** PREAMBLE='G90'; POSTAMBLE='M8\nG90 G40\nM2'; origin set with G92 X0 Y0; LINENR start 100, step 10
**Edge cases handled:** If any selected object has no Path, the whole export is aborted; The '(begin postamble)' comment is written without a line number; Compounds are recursed, and non-path children such as stock are skipped; Line numbers apply only when the --line-numbers flag is set
**Confidence:** High

### RULE-053: nccad manual tool change and spindle prompt
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/nccad_legacy_post.py:51-103`
**Plain English:** On nccad9, a tool change sends the machine to its release position, stops the spindle, asks the operator to insert the numbered tool, re-references the axes and restarts the spindle. A spindle-on command becomes an operator prompt with the rpm, because speed is set by hand.
**Specification:**
  Given The commands 'M6 T3' then 'M3 S18000'
  When  They are posted
  Then  Output is G77; M10 O6.0; 'M01 Insert tool 3'; G76; M10 O6.1, then 'M01 Set spindle speed to 18000 rounds per minute'
**Parameters:** G77 = release position; G76 = reference point; M10 O6.0/O6.1 = spindle relay off/on; M01 = display text and wait
**Edge cases handled:** Only the exact names 'M6' and 'M3' match. 'M06', 'M03' and 'M4' pass through unchanged; At program end, the postamble always sends G77 and M10 O6.0 (move to release position, spindle off) (lines 61-62, 120); Output files must use the .knc suffix (TOOLTIP), but this is not checked
**Suspected defect:** There is no newline between the tool-change template and the next line: the template has no trailing newline, but line 118 adds one, so it works. M4 (counter-clockwise spindle) is passed through to nccad unchanged, which may not be supported.
**Confidence:** High

### RULE-054: RML program framing and unsupported commands
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/rml_legacy_post.py:204-271`
**Plain English:** Each object's program starts in absolute mode (PA;PA;) with the motor on (!MC1;) and ends with the motor off (!MC0;) and a return home (H;). Inch mode aborts the export. Any other unknown command is reported and skipped.
**Specification:**
  Given A path that contains G20
  When  It is converted
  Then  A ValueError 'Inches mode not supported' is raised and no file is written
**Parameters:** Header PA;PA;  !MC1;  Footer !MC0;  H;
**Edge cases handled:** G21, G40, G90 and G98 produce no output; Unknown commands (e.g. M3, M6, messages) are printed and skipped: no spindle or tool-change control is output; Header and footer are repeated for each exported object, so the machine homes between objects
**Confidence:** High

### RULE-055: RRF end-of-program return position and config note
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:417-438`
**Plain English:** After the postamble (M5 by default), the machine can optionally rapid to a user-given X,Y[,Z] position. A note then reminds the operator to enable CNC mode (M453) in config.g.
**Specification:**
  Given --return-to "3.175, 4.702, 50.915"
  When  The program end is written
  Then  Output is M5, then 'G0 X3.175 Y4.702 Z50.915', then the '(M453)' configuration comment block
**Parameters:** POSTAMBLE default 'M5'; OUTPUT_RRF_CONFIG default True
**Edge cases handled:** Only two values ('3,4'): Z is left out and only X and Y move; No comma: the value is rejected with a printed message and there is no final move (lines 281-286); Coordinate values are not checked as numbers
**Confidence:** High

### RULE-056: Coolant on/off around each operation
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:473-502`
**Also cited:** Path/Post/scripts/wedm_legacy_post.py:324-349; Path/Post/scripts/rrf_legacy_post.py:380-405
**Plain English:** Before an operation's moves, mist coolant turns on with M7 or flood with M8; after the operation any coolant mode other than None is turned off with M9.
**Specification:**
  Given An active operation with coolant mode 'Flood'
  When  Exported
  Then  M8 precedes the operation code and M9 follows it
**Parameters:** Mist->M7, Flood->M8, off->M9; Kinetic same at KineticNCBeamicon2_legacy_post.py:259-283
**Edge cases handled:** Unknown non-None mode gets M9 off but no on code; Kinetic postamble/tool-change also emits M09
**Confidence:** High

### RULE-057: Tool change sequence and tool length offset
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:649-657`
**Plain English:** Before each M6 tool change the configured tool-change block is inserted; UCCNC with --tool-length-offset additionally activates G43 H<tool number> after the change.
**Specification:**
  Given UCCNC with --tool-length-offset and 'M6 T4'
  When  Post-processed
  Then  Output 'M6 T4' followed by line 'G43 H4'; KineticNC emits 'M05' and 'M09' (stop spindle, coolant off) before the M6
**Parameters:** Kinetic TOOL_CHANGE = M05, M09 (KineticNCBeamicon2_legacy_post.py:143-145, 455-459); UCCNC TOOL_CHANGE empty; USE_TLO default False
**Edge cases handled:** M6 without T parameter with TLO on raises an error; H number always equals tool number
**Suspected defect:** UCCNC --tool-length-offset help text says 'suppress' G43 while the flag actually enables it.
**Confidence:** High

### RULE-058: Program framing: preamble, postamble and line numbering
**Category:** Lifecycle
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:272-285`
**Plain English:** Every program starts with an optional header, the preamble 'G17 G54 G40 G49 G80 G90' and the units code, and ends with the postamble 'M05 / G17 G54 G90 G80 G40 / M2'; optional line numbers start at N110 and increase by 10.
**Specification:**
  Given Default settings with --line-numbers
  When  A program is exported
  Then  The first numbered line is N110 and each subsequent line increments by 10; the program ends with M2
**Parameters:** PREAMBLE lines 52-53; POSTAMBLE lines 57-60; LINENR start 100, step 10 (lines 145, 380-385); preamble/postamble overridable via --preamble/--postamble
**Edge cases handled:** Line number counter is a module global and is not reset between exports in the same session, so a second export continues numbering; Header includes generation timestamp captured at module load, not at export time (line 62)
**Suspected defect:** LINENR and the 'now' timestamp are module-level globals never reset per export, so repeated exports in one session get continued line numbers and a stale timestamp.
**Confidence:** High

### RULE-059: G-code review editor outcomes
**Category:** Lifecycle
**Priority:** P2
**Source:** `Path/Post/Utils.py:216-272`
**Plain English:** Before saving, the user can review the generated G-code. 'Save With Changes' stays disabled until the text is edited. The dialog returns 1 to save the edited text, 0 to cancel or abort, and 2 to save the original text (refactored posts only).
**Specification:**
  Given A refactored post processor shows the dialog and the user clicks 'Save Without Changes' without editing
  When  the dialog closes
  Then  It returns 2 (Discard role), so the original G-code is saved
**Parameters:** Return codes: 0 = Reject (legacy: Save Without Changes; refactored: Abort), 1 = Accept (Save With Changes), 2 = Destructive (refactored: Save Without Changes).
**Edge cases handled:** In legacy (non-refactored) mode, Cancel is labelled 'Save Without Changes' and returns 0. The editor() helper then keeps the original G-code.; Window position and size are restored only when the saved values are positive.
**Confidence:** High

### RULE-060: Tool change sequence with tool length offset
**Category:** Lifecycle
**Priority:** P2
**Source:** `Path/Post/scripts/wedm_legacy_post.py:541-551`
**Plain English:** On a tool change (M6) the spindle is stopped first (M5), any configured tool-change text is inserted, and unless disabled a tool length offset G43 H<tool number> is issued after the change.
**Specification:**
  Given A command M6 T2 with default settings
  When  The command is translated
  Then  Output is 'M5' then 'M6 T2' followed by a new line 'G43 H2'
**Parameters:** USE_TLO default True, disabled by --no-tlo; TOOL_CHANGE text default empty
**Edge cases handled:** An M6 without a T parameter raises an error when TLO is on; The G43 line is joined with the command separator, leaving a trailing space on the M6 line
**Confidence:** Medium — Is the spindle stop and G43 tool length offset meaningful for the target wire EDM machines, or inherited from the LinuxCNC milling post and should be dropped?

## Policy

### RULE-061: Retract mode (G98/G99) selection and insertion for drill cycles
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/Utils.py:435-467`
**Plain English:** Each drill cycle uses its RetractMode annotation. Without one, it uses the last literal G98/G99 seen since the last G80, and failing that G98 (return to initial plane). The mode word is emitted before a new cycle or a mode change, unless the path already set it explicitly.
**Specification:**
  Given A drill command with no RetractMode annotation, no earlier G98/G99 in the path, and no active cycle
  When  the terminator handles the drill command
  Then  A G98 is inserted before the drill command. If the drill had annotation RetractMode=G99, a G99 would be inserted instead.
**Parameters:** Default retract mode = G98. Annotation key = 'RetractMode'. Rigid-tap commands = GCODE_MOVE_TAP. Rigid-tap preamble = M29.
**Edge cases handled:** A literal G98/G99 right before the drill sets explicit_retract_mode_set, so no duplicate mode word is inserted.; Rigid tap: if the previous output command is M29, the retract word goes before the M29 so that M29 S<rpm> stays directly in front of the tap.; path_retract_mode is cleared only by a G80, not by the G80s the terminator inserts itself.
**Confidence:** High

### RULE-062: Output file location and extension defaults
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/Utils.py:91-130`
**Plain English:** The output file is taken from the job's PostProcessorOutputFile, or else from the global default output-file preference. A missing filename falls back to the active document label. A missing folder falls back to the document's folder and then the working directory. A missing extension falls back to .nc unless the post processor overrides it.
**Specification:**
  Given A job with an empty PostProcessorOutputFile, a default preference that resolves to an empty filename, and a saved document 'Bracket' in /parts
  When  the filename generator is built
  Then  The path is /parts, the filename is 'Bracket' and the extension is '.nc'
**Parameters:** Default extension = '.nc'. A post-processor extension override gets a leading '.' if it lacks one.
**Edge cases handled:** The extension override takes precedence over any extension in the configured filename.; The final fallback is os.getcwd(), which the code itself notes can be the FreeCAD executable's folder on Windows.
**Suspected defect:** Falling back to the current working directory can write G-code into the application install folder (the TODO at lines 119-121).
**Confidence:** High

### RULE-063: KineticNC output units chosen per job overriding command line
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:223-246`
**Plain English:** The unit code (G21/G20) is written once after the preamble from the command-line setting, but each operation then converts values using its parent job's MachineUnits (Metric -> mm, otherwise inches).
**Specification:**
  Given --inches not set (G21 written), job MachineUnits='Imperial'
  When  Exported
  Then  Header says G21 but coordinates and feeds are output in inches and in/min
**Parameters:** Defaults G21/mm/mm/min; --inches sets G20/in/in/min and precision 4
**Edge cases handled:** Job without MachineUnits keeps CLI units; Units are globals and persist into later export calls
**Suspected defect:** The G20/G21 line is emitted before job units are read, so the program's unit mode can disagree with the converted values.
**Confidence:** Medium — Which takes precedence for output units: the --inches flag or the job's MachineUnits, and should G20/G21 be emitted per operation?

### RULE-064: Fixture offset renaming G54-G59 to E01-E06
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:144-152`
**Plain English:** Work-coordinate fixture codes G54 to G59 are output as the Dynapath equivalents E01 to E06.
**Specification:**
  Given a path that contains a G55 command
  When  post-processed
  Then  the output line is E02
**Parameters:** G54->E01, G55->E02, G56->E03, G57->E04, G58->E05, G59->E06. Applied to commands at lines 391-392.
**Edge cases handled:** An operation whose Label is exactly 'G54'..'G59' gets its document Label permanently renamed to E01..E06 (lines 252-253). This side effect changes the user's model.
**Suspected defect:** Post-processing changes the FreeCAD document (obj.Label) instead of only the output text.
**Confidence:** High

### RULE-065: Output units and coordinate precision
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:183-193`
**Plain English:** Programs default to metric with 3 decimal places. The --inches option switches to imperial units and in/min feeds and forces 3 decimals. The Dynapath 20 post instead uses G21/G20 and forces 4 decimals for inches.
**Specification:**
  Given the post runs with arguments '--inches --precision 5'
  When  arguments are processed
  Then  Delta 4060 outputs G70 with in/min feeds and precision reset to 3. Dynapath 20 outputs G20 with precision reset to 4. In both, the user's --precision 5 is ignored.
**Parameters:** 4060: UNITS G71 (metric)/G70 (inch), PRECISION default 3, inch precision 3 (lines 131-137, 189-193). Dynapath 20: UNITS G21/G20, precision default '3', inch precision 4 (dynapath_legacy_post.py:106,143,185,190-194). The unit code is written right after the preamble (4060 line 240; legacy line 244).
**Edge cases handled:** Dynapath 20 only: the job's MachineUnits property overrides the unit code (Metric -> G21, anything else -> G20) but does not change the conversion format, so the G-code may say G20 while values are s…; The --inches flag overrides an explicit --precision
**Suspected defect:** Dynapath 20: when MachineUnits is set, the G20/G21 code can disagree with the units the numbers are actually written in. The module tooltip also says G20/G21 should become G70/G71 for that control, which was never done.
**Confidence:** High

### RULE-066: Clearance-height rapid forced to X0 Y0
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:450-465`
**Plain English:** After a tool change the control needs a full XYZ move, so any rapid (G0/G00) to the operation's clearance height is output with X0 Y0 added.
**Specification:**
  Given an operation with ClearanceHeight 20 mm, output in inches (G70)
  When  a 'G0 Z20' command is post-processed
  Then  the output is G0X0.000Y0.000Z0.787, a rapid to the work origin XY at clearance height
**Parameters:** clearanceHeight = obj.ClearanceHeight.Value of the current operation (line 249); commands G0/G00; uses PostUtils.fmt, which only treats G21 as metric
**Edge cases handled:** This applies to every G0 at exactly clearance height, not only the one after a tool change; If that G0 also has X/Y, they are output too, alongside the inserted X0Y0; Metric mode (G71) is treated as inch by fmt, so Z20 mm is written as Z0.787
**Suspected defect:** This inserts a real move to X0 Y0 on every clearance-height rapid, which may move the tool across the part. Combined with the G71/G21 mismatch in PostUtils.fmt, metric programs get a wrong Z (value / 25.4), which could cause a crash.
**Confidence:** Medium — Should the forced XYZ move only follow tool changes, and should it use the current/next XY position instead of 0,0? Has the metric Z value been checked on a real machine?

### RULE-067: Estlcam suppression of retract/cancel codes when translating drill cycles
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:235-240`
**Plain English:** Because drill cycles are expanded into plain moves, the canned-cycle mode codes G98, G99 and G80 are written only as comments and never as active commands.
**Specification:**
  Given Drill cycle translation is enabled, which is always the case
  When  A G80 command is processed
  Then  It is written as '( G80 )' (commented out). The code still records it for retract-mode tracking where relevant
**Parameters:** Suppressed: G99, G98, G80 (commented out, see also lines 482-484)
**Edge cases handled:** The list is appended on every export call, so it grows with duplicates. This is harmless
**Confidence:** High

### RULE-068: Estlcam coolant on/off per operation
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:282-310`
**Plain English:** Each operation's coolant mode decides the coolant commands written around its G-code. Flood turns on with M8 before the operation and off with M9 after it. Mist turns on with M10 and off with M11. None writes no coolant commands.
**Specification:**
  Given An operation with coolant mode 'Mist'
  When  The operation is post-processed
  Then  M10 is written before its moves and M11 after its post-operation block
**Parameters:** Flood on/off = M8/M9; Mist on/off = M10/M11
**Edge cases handled:** Comment lines '(Coolant On:<mode>)' and '(Coolant Off:<mode>)' are written only when comments are enabled
**Confidence:** High

### RULE-069: Estlcam tool change handling
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:462-474`
**Plain English:** Before every tool change (M6/M06) the spindle is stopped with M5. Optionally M6 is replaced by the alternative command M0 (program pause). If tool changes are disabled, the tool change line is written as a comment and the M5 block is left out.
**Specification:**
  Given The --tool-change-use-altcmd option and a command 'M6 T2'
  When  The tool change is processed
  Then  The output is 'M5' followed by 'M0 T2'
**Parameters:** TOOL_CHANGE block = 'M5'; TOOL_CHANGE_ALTERNATIVE_CMD = 'M0'; OUTPUT_TOOL_CHANGE default True; USE_ALTCMD default False
**Edge cases handled:** With --no-tool-change the output is '( M6 T2 )' and no M5 is written
**Confidence:** High

### RULE-070: Fablin command filtering (no comments, suppressed codes, tool changes)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/fablin_legacy_post.py:262-308`
**Plain English:** The Fablin firmware rejects parenthesis comments, so comments are off by default and comment commands are not written. G98, G80, M6 and G17 are removed entirely. Tool changes are disabled by default.
**Specification:**
  Given Default settings and a path containing '(pocket)', 'G17', 'M6 T1' and 'G1 X1'
  When  The path is post-processed
  Then  Only 'G1 X1.0000' is written
**Parameters:** SUPPRESS_COMMANDS = G98, G80, M6, G17; OUTPUT_COMMENTS = False; OUTPUT_HEADER = False; OUTPUT_TOOL_CHANGE = False
**Edge cases handled:** A comment command is never written, even with --comments (its parameters would still be added if it had any); Because M6 is suppressed, the ';' comment prefix for disabled tool changes has no effect; The header and comments can be turned on with --header or --comments for debugging
**Confidence:** High

### RULE-071: Adaptive operation rapids converted to feed moves (FangLing)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:341-398`
**Plain English:** In operations whose name contains 'Adaptive', rapid moves are output as G1 feed moves, but only if the tool controller has both horizontal and vertical rapid rates set above zero.
**Specification:**
  Given An operation named 'Adaptive001' whose tool controller has HorizRapid=3000 mm/min and VertRapid=1000 mm/min
  When  A G0 X20 Y20 command is processed
  Then  It is output as G1 X20.000 Y20.000. If either rapid rate is 0 or missing, a warning is logged and the G0 is kept, with the text '(Tool Controller Rapid Values are unset)' put in front of the line.
**Parameters:** Name match: substring 'Adaptive' (case-sensitive); thresholds: HorizRapid > 0 and VertRapid > 0
**Edge cases handled:** The F parameter is never output (see parameter rule), so the converted G1 runs at whatever modal feed is active, not the rapid rate; Job SetupSheet HorizRapid/VertRapid globals are read but never used; VERTRAPID is wrongly set from HorizRapid (line 250)
**Suspected defect:** VERTRAPID is set from SetupSheet.HorizRapid at line 250 (copy-paste error), though the value is unused. Converted G1 moves carry no feedrate, so the tool-controller rapid rates are checked but never applied.
**Confidence:** Medium — Why should Adaptive rapids become G1 on a plasma cutter, and at what feed rate should they run, given that F is never emitted?

### RULE-072: Parameter output policy: feed never emitted, duplicate axis suppression (FangLing)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:422-442`
**Plain English:** Feed rate F is never written to the program. T/H/D/S are written as integers. When --axis-modal is set, an axis value that has not changed since the last command is left out.
**Specification:**
  Given --axis-modal is set, the previous position is X10 Y5, and the next command is G1 X10 Y20 F500
  When  The command is output
  Then  The line is 'G1 Y20.000': X is dropped because it is unchanged and F is always dropped
**Parameters:** OUTPUT_DOUBLES=True by default (--axis-modal sets False); initial tracked location X=-1 Y=-1 Z=-1 F=0; MODAL=False by default (--modal suppresses a repeated G word)
**Edge cases handled:** The initial location of -1 makes a first move to exactly -1 get suppressed in axis-modal mode; Tracked location is reset per operation; Raw (unconverted) values are compared
**Suspected defect:** Feed rate is never output, so cut speed depends entirely on whatever the controller is set to.
**Confidence:** High

### RULE-073: Tool change and message commands suppressed (FangLing)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/fangling_legacy_post.py:444-466`
**Plain English:** Tool changes are not supported on the plasma cutter, so M6 and its tool number are removed from the output. Message commands are removed too.
**Specification:**
  Given A path command M6 T2
  When  It is post-processed
  Then  The M6 word and the T2 word are removed, so no tool-change line is output, and no G43 tool length offset is emitted (USE_TLO is false and --no-tlo has no effect)
**Parameters:** USE_TLO=False; TOOL_CHANGE text empty
**Edge cases handled:** If a 'message' command arrives while comments are off, 'out' is reset to an empty list. This throws away all G-code already built for the operation and then fails on string operations; With MODAL on, back-to-back M6 commands would run pop() on a list that is already short
**Suspected defect:** Line 463 sets out = [] for message commands when comments are off. This discards the operation's accumulated output and leaves out as a list, which then breaks out.strip().
**Confidence:** High

### RULE-074: Maho dialect mapping: G2/G3 swap, Y/Z axis swap and code translation (Philips/Maho)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/philips_legacy_post.py:322-332`
**Plain English:** For the Maho 600E with an angle head, the post swaps clockwise and counter-clockwise arcs and swaps the Y and Z axis letters. It also translates M1 to M0, M6 to M66, G20 to G70, and G21 to G71.
**Specification:**
  Given The command G2 X10 Y20 Z-5
  When  It is output with SWAP_G2_G3=True and SWAP_Y_Z=True
  Then  It is written as G3 X10.000 Z20.000 Y-5.000. An M6 is written as M66, and an optional stop M1 is written as M0.
**Parameters:** GCODE_MAP={M1:M0, M6:M66, G20:G70, G21:G71}; SWAP_G2_G3=True; SWAP_Y_Z=True (Y/Z swap at lines 549-556)
**Edge cases handled:** The G2/G3 swap overrides any GCODE_MAP entry for G2/G3; Mapping applies only to output; internal logic uses the original codes; Leading zeros are normalized for codes other than G0 (G01 to G1, G02 to G2)
**Confidence:** Medium — Are SWAP_G2_G3 and SWAP_Y_Z specific to one physical machine and head setup? The comment says it 'might be special with ... mine'. Should they become per-machine configuration?

### RULE-075: Modal suppression of repeated commands and unchanged parameters (Philips/Maho)
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/philips_legacy_post.py:416-437`
**Plain English:** To save memory on the old controller, a G-word that repeats the previous command is left out. X, Y, Z, S and F values that have not changed since they were last written are replaced with blank space.
**Specification:**
  Given The commands G1 X10 Y20 F100 and then G1 X15 Y20 F100
  When  They are output with MODAL=True
  Then  The second line keeps only X15.000, with blanks where Y and F would be
**Parameters:** MODAL=True; MODALPARAMS=[X,Y,Z,S,F]; tracked values start as None and carry across all objects in the export (lines 380-382, 565-566)
**Edge cases handled:** Commands equal to the program's units code (G20/G21) are dropped from the body when UNITS_INCLUDED=False; lastcommand stores the raw c.Name, but the comparison uses the normalized name, so 'G01' followed by 'G01' is never suppressed; Raw (pre-swap, pre-absolute) values are compared
**Suspected defect:** Repeat detection compares the normalized command (G1) with the raw previous name (G01), so zero-padded commands are never suppressed (lines 413-414, 423, 586).
**Confidence:** High

### RULE-076: RRF fixed machine modes: absolute, metric, XY plane
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:347-353`
**Plain English:** Every Duet/RRF program states absolute positioning, millimetres and the XY work plane right after the preamble, so the preamble cannot change these modes.
**Specification:**
  Given Any job exported with the RRF post, preamble = "G91"
  When  The program header is written
  Then  Output is preamble line G91, then G90, G21, G17 in that order. These come after the preamble, so the post's absolute/metric/XY assumptions win.
**Parameters:** MOTION_MODE=G90, UNITS=G21, WORK_PLANE=G17, UNIT_FORMAT=mm, UNIT_FEED_FORMAT=mm/min (lines 62-66, cannot be changed)
**Edge cases handled:** Drill translation only supports the G17 plane. G18/G19 cycles give wrong G-code with no warning (comment at lines 680-681); No inch support: lengths are always converted to mm
**Confidence:** High

### RULE-077: RRF spindle spin-up wait
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:590-597`
**Plain English:** After every spindle-on command (M3/M4), the program pauses a fixed number of seconds so the spindle reaches speed before cutting.
**Specification:**
  Given SPINDLE_WAIT = 3 (default) and a command 'M3 S12000'
  When  The command is posted
  Then  Output is 'M3 S12000' followed by 'G4 S3' (a 3-second dwell; RRF uses S for seconds)
**Parameters:** SPINDLE_WAIT default 3 seconds (line 77 and --wait-for-spindle default=3)
**Edge cases handled:** SPINDLE_WAIT = 0: no dwell; Applies to M3, M03, M4, M04
**Suspected defect:** The --wait-for-spindle help text says 'default=0', but the real default is 3 seconds.
**Confidence:** High

### RULE-078: RRF tool change rendering
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/rrf_legacy_post.py:599-617`
**Plain English:** An M6 tool change is replaced by the configured tool-change text followed by a bare 'T<n>' tool select, because RRF selects tools with T rather than M6.
**Specification:**
  Given OUTPUT_TOOL_CHANGE True (always) and the command 'M6 T2'
  When  The command is posted
  Then  The TOOL_CHANGE template lines (empty by default) are output, then a line containing 'T2'. The M6 word itself is not output.
**Parameters:** OUTPUT_TOOL_CHANGE=True; TOOL_CHANGE template empty by default
**Edge cases handled:** With comments on, '(Begin toolchange)' is written first; The branches for OUTPUT_TOOL_CHANGE False cannot be reached: no CLI flag sets it to False
**Suspected defect:** Template lines are split with keepends=True and then get an extra '\n', which produces blank lines. outlist[0] = ' ' and outlist[-1] = T<n> assume T is the last word: an M6 with other parameters after T would lose them, and an M6 with no T would set outlist[-1] = T<n> on the command slot itself.
**Confidence:** Medium — Should the RRF post ever output M6 (e.g. for a tool-change macro), or is a bare T<n> always the intended tool change for Duet machines?

### RULE-079: UCCNC parameter whitelist omits D and P
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:563-573`
**Plain English:** UCCNC only outputs parameters in the fixed order X Y Z A B C I J K R F S T H L Q; any other word is silently dropped.
**Specification:**
  Given A G82 peck/dwell drilling cycle with P=0.5
  When  Post-processed by UCCNC
  Then  P is not output, so the dwell is lost; Kinetic outputs P and D but omits K
**Parameters:** UCCNC params tuple line 573; Kinetic params KineticNCBeamicon2_legacy_post.py:334-352
**Edge cases handled:** D listed as mandatory int but never emitted; Kinetic drops K (XZ/YZ arc centres)
**Suspected defect:** UCCNC drops G82 dwell P and cutter compensation D; Kinetic drops K.
**Confidence:** Medium — Does UC-CNC need P (dwell) for G82 and D for cutter compensation, and should these be in the output list?

### RULE-080: Suppression of repeated axis values
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:632-647`
**Plain English:** When repeat mode is off, an axis word whose value equals the last known value is omitted, except for drilling cycles G81/G82/G83 which always get all their parameters.
**Specification:**
  Given UCCNC default (REPEAT_ARGUMENTS False), previous position Z=5, next G1 Z=5 X=10
  When  Post-processed
  Then  Output is 'G1 X10.000' (Z dropped); a G81 with the same Z still prints Z
**Parameters:** Initial remembered position X=-1, Y=-1, Z=-1, F=0 (uccnc_legacy_post.py:574-575; Kinetic 353-354). UCCNC --repeat enables repeating; Kinetic --axis-modal disables repeating (KineticNCBeamicon2_legacy_post.py:424-429), default repeats.
**Edge cases handled:** Kinetic has no canned-cycle exemption; Remembered position is reset per operation (parse call), so first move of each op is always fully written unless coordinate equals -1; Comparison is on raw internal values, not rounded output
**Confidence:** High

### RULE-081: Output units selection
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:299-308`
**Plain English:** Output defaults to metric (G21, mm, mm/min); --inches selects imperial (G20, in, in/min, precision 4); the job's MachineUnits setting overrides the unit conversion per operation (Metric -> metric, anything else -> imperial).
**Specification:**
  Given Default arguments and a job with MachineUnits = 'Imperial'
  When  Export runs
  Then  The header units line is G21 (emitted before operations are read) but coordinates of operations are converted to inches at precision 3
**Parameters:** UNITS default 'G21' (line 153); --inches sets G20 and precision 4 (lines 219-223); --omit-units suppresses the units line (lines 283-284)
**Edge cases handled:** Any MachineUnits value other than exactly 'Metric' is treated as imperial
**Suspected defect:** The G20/G21 line is written in the preamble (line 284) before the job's MachineUnits is consulted (lines 299-308), so the declared machine units can contradict the units the coordinates are converted to. Also precision is only raised to 4 by --inches, not when the job switches to imperial.
**Confidence:** High

### RULE-082: Rapid moves converted to cutting feed moves
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:446-450`
**Plain English:** By default every rapid move (G0/G00) is output as a linear feed move (G1), so the wire EDM never traverses at rapid speed unless the user explicitly allows rapids.
**Specification:**
  Given A path command G0 X10 Y5 and the post run without --use-rapids
  When  The command is translated
  Then  The output line is 'G1 X10.000 Y5.000'; with --use-rapids it stays 'G0 X10.000 Y5.000'
**Parameters:** USE_RAPIDS default False (line 146); enabled by --use-rapids (lines 110-113, 230-231)
**Edge cases handled:** Feed (F) is never output on G0/G00 when rapids are allowed (lines 470-484), because the machine does not take a rapid speed; Converted G0->G1 lines can carry an F word because the check uses the converted command name
**Confidence:** Medium — P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (The rule matches the code. In legacy/freecad-cam/Path/Post/scripts/wedm_legacy_post.py, lines 446-448 rewrite G0 or G00 as G1 whenever USE_RAPIDS is False. USE_RAPIDS defaults to False at line 146, and --use-rapids (lines 109-113) sets it to True at lines 230-231. The Given/When/Then and its paramet…

### RULE-083: Z axis ignored and resulting empty moves dropped
**Category:** Policy
**Priority:** P1
**Source:** `Path/Post/scripts/wedm_legacy_post.py:493-495`
**Plain English:** Because a wire EDM has no meaningful Z axis, all Z values are stripped from output, and any move left with no coordinates (only the bare G0/G1 word) is not written.
**Specification:**
  Given A path command G0 Z15 (a retract) with no other axes
  When  The command is translated
  Then  Z is removed, the line would be just 'G1', and it is skipped entirely (logged 'Ignoring: G1:G1')
**Parameters:** Empty-move check at lines 560-564 compares only to the literal 'G0' and 'G1'
**Edge cases handled:** A move with Z plus X/Y keeps the X/Y words; Z is still recorded in the tracked current position (line 539) even though never output; Empty-move check does not match 'G00' or 'G01' input names, so a bare 'G01' or 'G00' (with --use-rapids) line would still be written; In modal mode the command word can already be removed, leaving zero words; such lines are also not written (len check at line 560)
**Confidence:** Medium — P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (I read the code myself. It matches the rule under default settings. Lines 493-495 skip the Z parameter. Lines 560-564 skip any output line whose only token is the literal 'G0' or 'G1' and print 'Ignoring: <command>:<token>'. The rule says a G0 Z15 becomes 'G1' and logs 'Ignoring: G1:G1'. That is cor…

### RULE-084: Modal G/M command suppression
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:386-389`
**Plain English:** In modal mode, the command word is dropped when it is the same as the previous command, leaving only its parameters.
**Specification:**
  Given --modal set and two consecutive G1 moves
  When  The second G1 is post-processed
  Then  The second line is printed without 'G1', e.g. 'X20.000 Y5.000'
**Parameters:** MODAL default False; UCCNC same at uccnc_legacy_post.py:600-603
**Edge cases handled:** Kinetic help text for --modal reads 'USE NonModal Mode', which contradicts behaviour
**Confidence:** High

### RULE-085: Comment and message handling
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/KineticNCBeamicon2_legacy_post.py:391-465`
**Plain English:** Comment commands are dropped when comments are disabled; 'message' commands output only their parameters when comments are on.
**Specification:**
  Given --no-comments and a path containing a 'message' command
  When  Post-processed
  Then  Intended: message omitted; actual: accumulated output for the operation is replaced by an empty list
**Parameters:** UCCNC same at uccnc_legacy_post.py:659-663
**Edge cases handled:** Subsequent string concatenation to a list fails or loses prior G-code
**Suspected defect:** 'out = []' discards all previously generated lines of the operation (and breaks later string ops) instead of skipping just the message.
**Confidence:** High

### RULE-086: Spindle speed and tool number written as whole numbers
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/dynapath_4060_legacy_post.py:481-489`
**Plain English:** The Delta control needs integer RPM and tool numbers, so S and T are written with no decimals.
**Specification:**
  Given a command with S=2500.0 and T=3.0
  When  post-processed by the Delta 4060 post
  Then  the output contains S2500 and T3
**Parameters:** format '{:.0f}' for S and T. The Dynapath 20 post uses coordinate precision instead (dynapath_legacy_post.py:348-351), giving S2500.000 T3.000.
**Edge cases handled:** Fractional RPM 2500.6 is rounded to S2501
**Confidence:** High

### RULE-087: Line numbering scheme
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:339-346`
**Plain English:** When line numbers are enabled, lines are numbered N100, N110, N120 and so on in Estlcam. Fablin and JTech increase the counter before using it, so their numbering starts at N110.
**Specification:**
  Given Line numbers enabled in Estlcam
  When  The first three lines are written
  Then  They are prefixed N100, N110 and N120
**Parameters:** LINENR start = 100; increment = 10
**Edge cases handled:** fablin_legacy_post.py:216-221 and jtech_legacy_post.py:254-259 start at N110; The counters are globals and are not reset between exports
**Confidence:** High

### RULE-088: Machine-specific command pass-through comment
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/estlcam_legacy_post.py:490-494`
**Plain English:** A comment of the exact form '(MC_RUN_COMMAND: <text>)' is written as is, and the text inside is also written on its own line as a raw controller command.
**Specification:**
  Given A path comment '(MC_RUN_COMMAND: M42 P1)'
  When  It is post-processed
  Then  The comment line is written, followed by a separate line 'M42 P1'
**Parameters:** Regex ^\(MC_RUN_COMMAND: ([^)]+)\)$
**Edge cases handled:** The text must not contain ')' and must exactly match the pattern
**Confidence:** High

### RULE-089: Fablin machine units detection and fixed program frame
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/fablin_legacy_post.py:143-158`
**Plain English:** The post processor looks for a 'Machine' object in the job and sets G21 for metric or G20 otherwise. Every program starts with G90 and ends with M5 (spindle stop), a park move G00 X-1.0 Y1.0, and G90.
**Specification:**
  Given A job whose Machine object has MachineUnits = 'Metric'
  When  Export runs
  Then  UNITS is set to G21, but nothing is written to the output for it. The preamble 'G90' and the postamble 'M5 / G00 X-1.0 Y1.0 / G90' are written
**Parameters:** PREAMBLE = G90; POSTAMBLE = M5, G00 X-1.0 Y1.0, G90; CORNER_MAX x500 y300 z300 (unused)
**Edge cases handled:** If no Machine object is found, 'No machine found' is printed and units stay blank; The machine work envelope (0..500 x 0..300 x 0..300) is defined but never checked
**Suspected defect:** The detected units are never written and coordinates are not converted, so a non-metric job would be sent as given. The work envelope limits are never enforced.
**Confidence:** Medium — Should Fablin output check moves against the 500x300x300 envelope, and is Fablin metric-only?

### RULE-090: Program framing, numbering and output sanitizing (Philips/Maho)
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/philips_legacy_post.py:247-271`
**Plain English:** Each program starts with %PM and an unnumbered N9XXX program line, then numbered setup lines G18, G90, G51 and G52, and ends with M30. Line numbers start at 1 and go up by 1. Underscores become hyphens and commas become dots in the output.
**Specification:**
  Given A source file named my_part.FCStd
  When  Export runs with default settings
  Then  The output begins '%PM', 'N9XXX (, 2026-10-14 10:00)', 'N1 (my-part.FCStd)', ... and ends with 'Nn M30'
**Parameters:** STARTLINENR=1; LINENUMBER_INCREMENT=1; GCODE_FOOTER='M30'; UNITS_INCLUDED=False; character substitutions: '_' to '-', ',' to '.', '[', ']' and quotes removed (lines 576-587)
**Edge cases handled:** The '_' to '-' replacement runs on the whole program, including comments and file paths; The program description is always empty; If no selected object has a MachineName, the post only prints a warning and continues; If a selected object has no Path, the export is aborted
**Suspected defect:** The comment on line 267 says G18 selects the XY plane, but G18 is the ZX plane in standard G-code. With the Y/Z swap, that may be the intent, but the comment and the code disagree.
**Confidence:** Medium — Is G18 (ZX plane) intended because of the Y/Z swap for the angle head, and should the program number N9XXX be a real number?

### RULE-091: RRF line numbering
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/rrf_legacy_post.py:463-469`
**Plain English:** With line numbers enabled, each output line gets an N number. Numbering starts at 110 and goes up by 10.
**Specification:**
  Given --line-numbers
  When  The first line is written
  Then  It is prefixed 'N110 ', the next 'N120 '
**Parameters:** LINENR start 100 (incremented before first use), LINEINCR 10
**Edge cases handled:** The counter is a module global, so it is not reset between exports in the same session
**Confidence:** High

### RULE-092: RRF comment/message handling
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/rrf_legacy_post.py:619-646`
**Plain English:** When comments are turned off, inline comments are removed from each output line and message commands are dropped.
**Specification:**
  Given OUTPUT_COMMENTS False and a path containing a 'message' command
  When  The path is parsed
  Then  The intent is that the message is dropped. In practice the code sets the accumulated output 'out' to an empty list.
**Parameters:** OUTPUT_COMMENTS default True (--no-comments)
**Edge cases handled:** A line that is only a comment is dropped entirely; mixed lines keep their non-comment text
**Suspected defect:** Line 623 runs 'out = []' instead of clearing outlist. This throws away every line already generated for that path and turns 'out' into a list, so later string appends add single characters and parse() returns a list.
**Confidence:** High

### RULE-093: Program framing: preamble, header and postamble
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:347-359`
**Plain English:** Programs start with a safe-state preamble and end with a postamble that stops the spindle and ends the program; UCCNC also begins with '%<program name>' and picks commented or plain default blocks depending on the comment setting.
**Specification:**
  Given UCCNC with --no-comments and no custom preamble
  When  Exported
  Then  Output starts '%prog1' then G17 G54 G40 G49 G90 G80, and ends M05 G17 G54 G40 G90 G80 M30
**Parameters:** UCCNC PROG_NAME default 'prog1'; Kinetic PREAMBLE '%' + 'G17 G21 G40 G49 G80 G90', POSTAMBLE M05 M09 G17 G90 G80 G40 M30 (KineticNCBeamicon2_legacy_post.py:64-73)
**Edge cases handled:** Custom --preamble/--postamble use literal \n as line breaks; UCCNC --name with spaces is impossible since arguments split on whitespace
**Confidence:** High

### RULE-094: Line numbering
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/uccnc_legacy_post.py:545-554`
**Plain English:** When line numbers are enabled, lines get N-words: UCCNC starts at N000 stepping by 1 (zero-padded to 3 digits); KineticNC starts at N110 stepping by 10.
**Specification:**
  Given --line-numbers
  When  Exported
  Then  UCCNC: N000, N001, ...; Kinetic: N110, N120, ...
**Parameters:** UCCNC LINE_NUMBER_START 0, STEP 1; Kinetic LINENR 100 incremented by 10 before use (KineticNCBeamicon2_legacy_post.py:312-317)
**Edge cases handled:** UC-CNC ignores N-words per comment; Counters are globals and not reset between exports; UCCNC resets to start while counter <= 0, so N000 may repeat
**Confidence:** High

### RULE-095: Editor preview size limit and output destination
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/wedm_legacy_post.py:357-375`
**Plain English:** When the GUI is running the generated program is shown in an editor for review unless it exceeds 100,000 characters, and the file is written unless the filename is '-'.
**Specification:**
  Given GUI running, editor enabled, generated program of 150,000 characters
  When  Export completes
  Then  The editor is skipped and the unedited program is written
**Parameters:** Editor size limit 100000 characters; '-' filename means return only, no file write
**Edge cases handled:** If the user cancels the editor the original generated text is used
**Confidence:** High

### RULE-096: Modal suppression of repeated commands and axis values
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/wedm_legacy_post.py:452-502`
**Plain English:** Optionally, a G-command identical to the previous line's command is not repeated (--modal), and an axis value identical to the current tracked position is not repeated (--axis-modal).
**Specification:**
  Given --modal and --axis-modal enabled, previous line 'G1 X5.000 Y2.000'
  When  The next command is G1 X5 Y3
  Then  Output is 'Y3.000' (command word and unchanged X suppressed)
**Parameters:** MODAL default False; OUTPUT_DOUBLES default True (axis-modal turns it off)
**Edge cases handled:** The previous command is updated even for lines that were dropped as empty? No - 'continue' at line 564 skips the lastcommand update, so a dropped empty move does not change lastcommand; Comparison is on raw internal values before rounding
**Confidence:** High

### RULE-097: Comment and message handling
**Category:** Policy
**Priority:** P2
**Source:** `Path/Post/scripts/wedm_legacy_post.py:457-461`
**Plain English:** Comments from the path are output (prefixed by the configured comment character) unless comments are disabled, in which case they are dropped; 'message' commands are output without the command word.
**Specification:**
  Given --no-comments and a path comment '(Profile start)'
  When  The command is translated
  Then  The comment is not written
**Parameters:** OUTPUT_COMMENTS default True; COMMENT_CHAR default empty
**Edge cases handled:** When comments are off and a 'message' command is encountered, out is reset to an empty list (line 555)
**Suspected defect:** At lines 553-555, with comments disabled a 'message' command replaces the accumulated output string with an empty list, discarding all prior output of the operation and later causing a type error when concatenated.
**Confidence:** High

## Rules requiring SME confirmation

- **RULE-003** (Medium): Does the upstream tapping operation always put S on each G84/G74 command? If not, should the last active spindle speed be used to compute the feed?
- **RULE-012** (Medium): Was dropping the whole G0 in axis-modal mode intended, or should the XY move still be output?
- **RULE-017** (Medium): P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (The rule matches the code. In legacy/freecad-cam/Path/Post/scripts/fablin_legacy_post.py:274-286, any F parameter is left off rapid moves (G0/G00). F is written with format ".2f" and no unit conversion, other axis words with ".4f", and T as a plain string. Then "F" + format(RAPID_FEEDRATE) is added…
- **RULE-020** (Medium): P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (I checked this against legacy/freecad-cam/Path/Post/scripts/nccad_legacy_post.py:104-116. The logic is described correctly. For every command except M6 and M3, the code writes the command name, multiplies the F value by 10 (line 113), and writes each value as str(round(value, 5)) (line 116). The con…
- **RULE-021** (Medium): Has the R-vs-center decision been validated on the Maho for diagonal chords? Should the rewrite use a proper cross-product side test, with an explicit rule for exactly 180 degrees?
- **RULE-022** (Medium): Confirm that PostUtils.fmt converts mm to inches for G20 and rounds half-up. Is treating any non-'Metric' unit as inch intended?
- **RULE-024** (Medium): Do FreeCAD paths sent to Modela machines include Z on G2/G3 lines? If they do, arcs are silently dropped. Is that a known limitation?
- **RULE-025** (Medium): Which units does the Modela expect for VS/!VZ (mm/s?), and do they match the F units in Path.toGCode() output?
- **RULE-026** (Medium): Is 40 steps/mm right for every supported MDX model, and should conversion round to nearest?
- **RULE-027** (Medium): Should Z-only feed moves output a 3D 'Z' command at the current XY?
- **RULE-028** (Medium): Does an upstream G82 P value mean seconds or milliseconds? And should a G83 with Q bigger than the hole depth drill the full depth in one pass?
- **RULE-032** (Medium): Should %M be the user macro folder itself or its parent? The dirname() call gives different results depending on whether getUserMacroDir() returns a trailing slash.
- **RULE-036** (Medium): Should G98/G99 removal key off operation type rather than the user-editable Label 'Drilling'?
- **RULE-037** (Medium): What should the output be for the line right after a canned cycle? Which words should be suppressed: only repeated X/Y, or nothing?
- **RULE-040** (Medium): When comments are disabled, should a 'message' command be dropped silently, or should it still be written in some form?
- **RULE-045** (Medium): Are callers expected to pass only single-space-separated lines? Multiple spaces or a comment containing spaces are not handled correctly.
- **RULE-060** (Medium): Is the spindle stop and G43 tool length offset meaningful for the target wire EDM machines, or inherited from the LinuxCNC milling post and should be dropped?
- **RULE-063** (Medium): Which takes precedence for output units: the --inches flag or the job's MachineUnits, and should G20/G21 be emitted per operation?
- **RULE-066** (Medium): Should the forced XYZ move only follow tool changes, and should it use the current/next XY position instead of 0,0? Has the metric Z value been checked on a real machine?
- **RULE-071** (Medium): Why should Adaptive rapids become G1 on a plasma cutter, and at what feed rate should they run, given that F is never emitted?
- **RULE-074** (Medium): Are SWAP_G2_G3 and SWAP_Y_Z specific to one physical machine and head setup? The comment says it 'might be special with ... mine'. Should they become per-machine configuration?
- **RULE-078** (Medium): Should the RRF post ever output M6 (e.g. for a tool-change macro), or is a bare T<n> always the intended tool change for Duet machines?
- **RULE-079** (Medium): Does UC-CNC need P (dwell) for G82 and D for cutter compensation, and should these be in the output list?
- **RULE-082** (Medium): P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (The rule matches the code. In legacy/freecad-cam/Path/Post/scripts/wedm_legacy_post.py, lines 446-448 rewrite G0 or G00 as G1 whenever USE_RAPIDS is False. USE_RAPIDS defaults to False at line 146, and --use-rapids (lines 109-113) sets it to True at lines 230-231. The Given/When/Then and its paramet…
- **RULE-083** (Medium): P0 panel split on whether this is critical to the system's core purpose or a costly-if-wrong rule (I read the code myself. It matches the rule under default settings. Lines 493-495 skip the Z parameter. Lines 560-564 skip any output line whose only token is the literal 'G0' or 'G1' and print 'Ignoring: <command>:<token>'. The rule says a G0 Z15 becomes 'G1' and logs 'Ignoring: G1:G1'. That is cor…
- **RULE-089** (Medium): Should Fablin output check moves against the 500x300x300 envelope, and is Fablin metric-only?
- **RULE-090** (Medium): Is G18 (ZX plane) intended because of the Y/Z swap for the angle head, and should the program number N9XXX be a real number?

## Rules folded into another

These rules described the same behavior as another rule in a different place, so they were merged into it (the kept rule lists their locations under "Also cited"):

- Coolant (flushing) on/off per operation (Path/Post/scripts/wedm_legacy_post.py:324-349) into Coolant on/off around each operation
- RRF per-operation coolant on/off (Path/Post/scripts/rrf_legacy_post.py:380-405) into Coolant on/off around each operation
