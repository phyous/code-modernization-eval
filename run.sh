#!/bin/zsh
# usage: run.sh <workspace> <step-label> <prompt> [resume-session-id]
ws=$1; label=$2; prompt=$3; resume=$4
root=${0:A:h}   # directory holding this script (was a hardcoded absolute path)
cd $root/$ws || exit 1
mkdir -p $root/logs
export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 CODE_MODERNIZATION_TELEMETRY=0
args=(-p "$prompt" --plugin-dir $root/claude-plugins-official/plugins/code-modernization --permission-mode auto --output-format stream-json --verbose)
[[ -n $resume ]] && args+=(--resume $resume)
start=$(date +%s)
claude "${args[@]}" > $root/logs/$ws.$label.jsonl 2> $root/logs/$ws.$label.err
rc=$?
end=$(date +%s)
echo "$ws $label rc=$rc secs=$((end-start))" >> $root/logs/timings.txt
python3 - $root/logs/$ws.$label.jsonl <<'PY'
import json,sys
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except: continue
    if d.get('type')=='result':
        print('SESSION',d.get('session_id'),'COST',d.get('total_cost_usd'),'TURNS',d.get('num_turns'),'ERR',d.get('is_error'))
        print(d.get('result','')[-3000:])
PY
