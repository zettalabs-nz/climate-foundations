#!/bin/bash
# One offline run of the provider's code on made-up inputs. Usage: run_trial.sh <name> <generator args...> -- <run.py args...>
# Limits: 30 minutes, cores TRIAL_CORES (default 4-7), no network (proxies point nowhere, inputs already in place).
set -u
T=${TRIAL_ROOT:-~/climate-foundations-trial}; C=${TRIAL_CORES:-4-7}; name=$1; shift
gen=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do gen+=("$1"); shift; done; [ $# -gt 0 ] && shift
run=$T/runs/$name/gistemp4.1; log=$T/logs/$name.log
rm -rf "$T/runs/$name"; mkdir -p "$T/runs/$name" "$T/logs"; cp -r $T/src/code/gistemp4.1 "$run"
{ echo "== $name start $(date -Is)"; echo "generator: ${gen[*]}"; echo "run args: $*"
  $T/venv/bin/python $T/tools/make_synthetic_gistemp.py "$run" "${gen[@]}" || exit 3
  cd "$run"; export http_proxy=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 ftp_proxy=http://127.0.0.1:9
  /usr/bin/time -v timeout 1800 taskset -c "$C" $T/venv/bin/python tool/run.py "$@" 2>&1 | grep -v "^\s*$" | awk 'NR<=40 || NR%200==0 || /rror|Traceback|Elapsed|Maximum resident|Exit status|step|Step/' | cut -c1-200
  echo "== $name end $(date -Is) status ${PIPESTATUS[0]}"; ls tmp/result 2>/dev/null | head -40; du -sh tmp | cut -f1; } > "$log" 2>&1
tail -25 "$log"
