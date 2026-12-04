# code-modernization-eval

A field test of Anthropic's `code-modernization` plugin for Claude Code, run headless against two real legacy codebases on 2026-10-14:

- **Dolibarr** (PHP ERP/CRM): uplift from PHP 7.x-compatible code to PHP 8.5, behavior unchanged.
- **FreeCAD's CAM workbench** (Python): port a legacy CNC post-processor onto the newer class-based framework, with byte-identical G-code.

Both tracks together cost **$95.76** in API-equivalent usage and **about 4¼ hours** of session time. My verdict was **useful, 8 out of 10**. The full write-up is [`eval-report.html`](eval-report.html); this README is the short version plus how to read the rest of the repo.

This repository holds the harness, the report, and the planning and assessment documents the plugin wrote. It does not hold the third-party source, the modernized code, or the raw session logs. See [What is not here](#what-is-not-here).

## Why

The plugin promises more than "rewrite this in a newer style". It claims to extract the business rules, plan the migration, and then prove the result behaves the same, with an independent verify step that refuses to pass anything it could not run. I wanted to know whether that proof holds up on code nobody prepared for it, and what it costs.

## Setup

| | |
|---|---|
| Claude Code | 2.1.288, headless (`claude -p`), `--permission-mode auto` |
| Model | `claude-opus-5-5` (as recorded in each session's init event) |
| Plugin | `code-modernization` v1.0.0 from `anthropics/claude-plugins-official`, commit `c2bdb42`, loaded with `--plugin-dir` |
| Dolibarr | `Dolibarr/dolibarr` branch `develop`, commit `58047b3` (25.0.0-alpha), shallow clone |
| FreeCAD | `FreeCAD/FreeCAD` branch `main`, commit `3843147` (27.1-dev), shallow clone; only `src/Mod/CAM` was in scope |

The two projects were picked by counting distinct non-bot commit authors over the previous 30 days through the GitHub API and taking the two most active candidates that were also clearly legacy (Dolibarr 99 authors, FreeCAD 74).

### How the plugin was driven

[`run.sh`](run.sh) is the whole driver. Each plugin step ran as its own headless session:

```
run.sh <workspace> <step-label> <prompt> [resume-session-id]
```

It changes into the workspace, runs `claude -p "<prompt>" --plugin-dir … --permission-mode auto --output-format stream-json --verbose`, writes the event stream and stderr to `logs/`, appends the exit code and elapsed seconds to `logs/timings.txt`, and prints the session's reported cost, turn count and the tail of the final message.

Each workspace (`ws-dolibarr/`, `ws-freecad-cam/`) had:

- `legacy/<name>`, a symlink to the upstream checkout;
- `.claude/settings.json` with a deny rule on edits to the source tree (included here), as the plugin's README recommends;
- `analysis/<name>/`, where the plugin writes its documents;
- `modernized/`, where the plugin writes code.

The step sequence was: front door and preflight, preflight answers, `modernize-assess`, `modernize-map`, `modernize-extract-rules`, `modernize-review`, `modernize-brief`, the build step (`modernize-uplift` for Dolibarr, `modernize-transform` for FreeCAD), `modernize-verify` in a fresh session, and `modernize-harden` (FreeCAD only).

The plugin is built around a person at its decision gates. I answered its preflight questions and acted as the approver at each gate. Those answers are recorded word for word in each workspace's `INTENT.md` and `PREFLIGHT.md`, and the decisions in `MODERNIZATION_BRIEF.md`.

### How results were checked independently

- **The plugin's own verify step** runs in a fresh session and reads test counts from runner result files, not from the model's summary.
- **My own equivalence check for FreeCAD**, [`mycheck/fc_check.py`](mycheck/fc_check.py): 36 cases the plugin never saw (arcs with K words, the G18 plane, rotary A/B moves, G83/G82/G85 cycles, near-zero and huge values, inch mode at precision 0 and 4), each run through the legacy post and the ported post under 6 option sets.
- **Spot checks against the source**: I picked 10 of the plugin's claims and read the code. All 10 held, with correct file and line references.
- **One reproduction**: the Dolibarr crash described below, reproduced by hand on PHP 7.2 and PHP 8.

## Results

### Cost and time

From `logs/steps.tsv`, which is derived from the per-session results. Costs are the API-equivalent figures Claude Code reported.

| Step | Dolibarr | FreeCAD CAM |
|---|---|---|
| Front door + preflight | 144 s · $0.86 | 225 s · $1.06 |
| Preflight answers | 54 s · $1.09 | 61 s · $1.29 |
| assess | 824 s · $6.92 | 607 s · $5.25 |
| map | 906 s · $6.99 | 676 s · $4.97 |
| extract-rules | 377 s · $3.61 | 639 s · $11.62 |
| review | 33 s · $0.27 | 68 s · $0.57 |
| brief | 1,787 s · $8.16 | 253 s · $1.53 |
| Build | 3,068 s · $14.72 (uplift phase 1)<br>513 s · $3.11 (phase 2 pilot) | 1,870 s · $9.44 (transform pilot) |
| verify | 419 s · $1.96 | 208 s · $1.45 |
| harden | not run | 2,665 s · $10.90 |
| **Total** | **8,125 s (2 h 15 min) · $47.69** | **7,272 s (2 h 1 min) · $48.07** |

Combined: 20 sessions, 15,397 s (4 h 17 min) of session time, $95.76. The two tracks ran side by side, so the elapsed time on the clock was shorter, roughly 2 h 20 min going by log timestamps.

### What worked

**FreeCAD.** The pilot was `KineticNCBeamicon2_legacy_post.py` (477 lines). The plugin produced a 448-line class-based post with 1,437 lines of tests and 99 golden files.

- The plugin's own run: 98 recorded cases, byte-identical. It froze the clock so header timestamps match instead of masking them.
- Independent verify, fresh session: **PROVEN**. 156 tests, 0 failures; a deliberate break (the canary) turned tests red; 22 new inputs it invented all matched.
- My check: **36 of 36** byte-identical.
- Five differences outside the G-code (help text, console prints, error wording, the header naming the legacy module, line numbers restarting on a second export) were listed for a person to decide. The tool accepted none of them itself.

**Dolibarr.** The plugin saw that the code already parses under PHP 8.5 (0 parse errors in 4,670 files) and recommended a narrow uplift rather than a rewrite.

- It built a dual-run harness: Docker PHP 7.2.34 and PHP 8.5.11, the same PHPUnit, identical throwaway MariaDB data. All 872 existing tests gave identical results on both versions, which means the existing suite cannot see any PHP 8 behavior change.
- It added 30 characterization tests (104,204 cases). They found 334 cases where 7.2 and 8.5 differ.
- It found a latent crash: `calcul_price_total()` with an empty quantity returns 0 on PHP 7.2 and throws `TypeError: Unsupported operand types: float * string` on PHP 8. I reproduced this.
- The phase 2 pilot diff was small: 1 file, 13 lines added, 14 removed, 0 regressions on 872 tests, 104,204 of 104,204 characterization cases matching.
- Independent verify returned **NOT PROVEN**, correctly. Four of 28 fresh inputs differed between legacy on 7.2 and uplifted on 8.5. It then showed the uplifted code matches unmodified legacy on 8.5 for all 28, so the differences come from the PHP runtime and need a person's sign-off. One of the four had been missed by the build step.

**Bugs found along the way.** About a dozen across both projects. The ordinary correctness bugs are described in the report: for example the UCCNC post writing arc centres in millimetres in inch mode, the nccad post returning its filename instead of G-code, and `price2num($x, 0)` skipping rounding because 0 is treated as false.

### What did not work, or cost more than expected

- **Cost relative to code output.** The Dolibarr code change was 27 lines for about $48. The real deliverable there is the harness and the risk list, but expect to pay for rigor, not volume.
- **It needs a person.** Headless runs leave the preflight questions open until answered, and every phase needs an approval. It cannot be fired and forgotten.
- **Scoping is awkward.** `extract-rules` could not express "these 13 files", and the stock `harden` workflow cannot be scoped. Both times the plugin improvised.
- **Environment setup is on you.** A strong proof needed Docker images for two PHP versions and a from-source FreeCAD build (about 20 minutes with pixi).
- **Gaps.** `harden` wrote a security patch for FreeCAD and never ran it inside FreeCAD. The Dolibarr build step missed one behavior difference that verify caught. A helper script (`proof_pack.py`) misreported some catalog entries. Under auto permission mode, creating the `legacy/` symlink was refused twice, and on Dolibarr the front door created a wrong symlink that I fixed by hand.
- **Output is chatty.** Each step prints about 1,500 words.

### Score: 8 out of 10

For: the analysis was accurate where I checked it, the proof is real rather than asserted, and it never accepted a difference on a person's behalf. Against: it is expensive, it needs a person at the gates, and scoping and patch testing have rough edges.

Use it for a contained migration where exact behavior matters. Skip it for broad "make the whole repo modern" cleanup; it deliberately works one pilot at a time.

## Limits of this evaluation

- One run per codebase, one evaluator, one day. Nothing here measures run-to-run variance.
- Pilot-sized slices only: one of 13 FreeCAD posts, one Dolibarr file in phase 2.
- I acted as approver and subject-matter expert. A real maintainer would answer the gates differently.
- My FreeCAD check called both posts through the plugin's own export helpers, which freeze the clock and load posts through the factory. It is independent in its inputs, not in its plumbing.
- I spot-checked 10 claims. The rest of the plugin's findings are unverified by me, and the report marks which ones.
- `harden` was not run on Dolibarr.

## Security findings are withheld

The plugin reported security findings in both upstream projects: its assess step listed 13 for FreeCAD CAM and 20 for Dolibarr, by its own count and severity ratings, and harden looked further at FreeCAD. None had been reported upstream when this was published, so this repository does not describe them. The one I confirmed as most serious is a path-handling issue in FreeCAD post-processor loading, to be reported upstream.

Concretely, in this public copy:

- `eval-report.html`: five table rows are replaced with neutral one-line statements, and a note at the top says so.
- `ws-*/analysis/*/ASSESSMENT.md`: the security findings tables are replaced with a count and a note. A few file and line pointers elsewhere in the FreeCAD documents are reduced to file names.
- FreeCAD's `SECURITY_FINDINGS.md` and `security_remediation.patch` are not included.

## Repository layout

```
run.sh                         headless driver
eval-report.html               the full evaluation report (redacted as above)
mycheck/fc_check.py            independent FreeCAD equivalence check
logs/timings.txt               exit code and seconds per step, as written by run.sh
logs/steps.tsv                 the same joined with reported cost and turns
ws-dolibarr/.claude/           workspace permission settings
ws-dolibarr/analysis/dolibarr/ plugin documents: intent, preflight, assessment, rules,
                               delta catalog, brief, baseline, playbook, verification
ws-freecad-cam/.claude/        workspace permission settings
ws-freecad-cam/analysis/freecad-cam/
                               plugin documents: intent, preflight, assessment, rules,
                               brief, baseline, port playbook, verification
```

The documents under `ws-*/analysis/` were written by the plugin during the run, not by me. They are included as evidence of what it produces. They quote short fragments of Dolibarr (GPL-3.0-or-later) and FreeCAD (LGPL-2.1-or-later) source and refer to files that are not in this repository.

## Reproducing

An exact reproduction is not possible: the model is not deterministic, and both upstream projects have moved on. To run the same procedure:

1. Install Claude Code, Docker, and [pixi](https://pixi.sh). Clone this repository; the commands below assume it is at `~/workspace/modernization-eval` (the paths in `ws-*/.claude/settings.json` assume the same).
2. Inside it, clone the three upstream repositories:
   - `anthropics/claude-plugins-official` as `claude-plugins-official/`
   - `Dolibarr/dolibarr` as `src-dolibarr/`
   - `FreeCAD/FreeCAD` as `src-freecad/`

   Check out the commits listed under [Setup](#setup) if you want the same starting point.
3. Link the sources into the workspaces: `ws-dolibarr/legacy/dolibarr -> ../../src-dolibarr` and `ws-freecad-cam/legacy/freecad-cam -> ../../src-freecad/src/Mod/CAM`.
4. Run the steps in order, one `run.sh` call per step, passing the plugin's slash command for that step as the prompt. Start with the plugin's front-door command (`/code-modernization:modernize`) and follow the "next command" each step prints. The exact prompt strings were passed on the command line and are not reproduced here. Answer the preflight questions and approve each gate by resuming or editing as the plugin asks; `INTENT.md`, `PREFLIGHT.md` and `MODERNIZATION_BRIEF.md` show the answers and decisions used here.
5. For a full proof you also need what preflight asks for: `php:7.2-cli` and `php:8.5-cli` images plus MariaDB for Dolibarr, and a FreeCAD build from `src-freecad` (built with pixi, about 20 minutes) for the CAM tests.
6. `mycheck/fc_check.py` runs inside `FreeCADCmd` after the transform step. It imports the test helper module the plugin generates under `ws-freecad-cam/modernized/`, so it cannot run from this repository alone.

`run.sh` is a zsh script and sets `CODE_MODERNIZATION_TELEMETRY=0`.

## What is not here

| Left out | Why |
|---|---|
| Dolibarr and FreeCAD source trees, and the plugin checkout | Third-party code, available upstream at the commits above |
| `ws-*/modernized/` (the ported FreeCAD post and its tests, the uplifted Dolibarr working copy) and the Dolibarr scratch copies | Derived from third-party source, or full copies of it |
| Raw session logs (`logs/*.jsonl`, `*.err`, `*.out`, the FreeCAD build log) | Up to 39 MB each; they contain machine paths, session IDs and long excerpts of third-party code |
| The plugin's per-system `REPORT.html`, `TOPOLOGY.html`, `topology.json` and other JSON intermediates | Large generated files (up to 4 MB) |
| Test harness directories, golden files, JUnit output, Docker build logs | Generated run output |
| FreeCAD `SECURITY_FINDINGS.md` and `security_remediation.patch`; the security tables in both assessments | Unreported security findings, see above |
| The plugin's local credential inventory | Never part of the workspace; it listed only demo material already in the upstream tree |
