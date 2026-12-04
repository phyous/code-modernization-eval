# Modernization intent — dolibarr

- **Date:** 2026-10-14
- **Goal:** uplift (same-stack version move)
- **From:** PHP 7.1+ supported (min error 7.1.0, min warning 7.2.0 — `htdocs/install/check.php:108-109`; max warning 8.5.0 — `check.php:131`)
- **To:** PHP 8.5 (target), dropping PHP 7 compatibility
- **Source:** `~/workspace/modernization-eval/src-dolibarr` (expected at `legacy/dolibarr` as a symlink)
- **Size:** ~1.24M lines PHP (4,331 files), ~182k JS, ~93k SQL (scc)

## Answers, word for word

- **Q1 What do you want to do with it?** 'Move to a newer version of the same technology: the code still supports PHP 7.1/7.2 (htdocs/install/check.php); move it to PHP 8.5 as the target, dropping PHP 7 compatibility.'
- **Q2 What must stay true?** 'The old system keeps running during the move' and 'Behavior must match exactly, including known quirks'
- **Pop-up 2 What should it become?** 'PHP 8.5'

## What must stay true

1. The old system keeps running during the move — the legacy tree is never modified; the uplift works on a copy under `modernized/dolibarr-uplifted/`.
2. Behavior must match exactly, including known quirks — no bug fixes ride along; every behavior difference found by `verify` needs a person's sign-off.

## Open items (headless run)

- Answers were supplied up front in a headless run; no pop-ups were shown.
- ~~Workspace link~~ fixed: `legacy/dolibarr` now points at the source.
- Preflight answers (scope, freezes, test harness) are recorded in `PREFLIGHT.md`.
- Note: `htdocs/filefunc.inc.php:236` already branches on PHP < 8.4 — check during uplift for version-conditional code paths that collapse once PHP 7 is dropped.
