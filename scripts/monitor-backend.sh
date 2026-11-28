#!/usr/bin/env bash
# Record CPU and memory of the EShop backend process once per second (pidstat), for one run.
# Usage: scripts/monitor-backend.sh <output.csv> [interval_seconds]
# Stop with Ctrl+C when the JMeter run ends. Watch the same process live with: htop -p <pid>
set -euo pipefail
out="${1:?usage: monitor-backend.sh <output.csv> [interval]}"
interval="${2:-1}"
# Backend = the `node server.js` process whose working directory is eshop-sut/backend (other node apps are ignored)
pid=""
for p in $(pgrep -f '^node server.js' || true); do
  [[ "$(readlink -f "/proc/$p/cwd" 2>/dev/null)" == */eshop-sut/backend ]] && { pid="$p"; break; }
done
if [[ -z "$pid" ]]; then echo "backend not running (no 'node server.js' in eshop-sut/backend)" >&2; exit 1; fi
mkdir -p "$(dirname "$out")"
echo "backend pid $pid, interval ${interval}s -> $out (htop -p $pid)"
echo "timestamp,pid,cpu_percent,rss_kb,vsz_kb,mem_percent" > "$out"
# pidstat -u (CPU) -r (memory) -h (one line per sample); columns are read by name from the header line
declare -A col
LC_ALL=C stdbuf -oL pidstat -u -r -h -p "$pid" "$interval" | while read -r -a f; do
  if [[ "${f[0]:-}" == "#" ]]; then
    for i in "${!f[@]}"; do col[${f[$i]}]=$((i - 1)); done
  elif [[ ${#f[@]} -gt 0 && -n "${col[%CPU]:-}" && "${f[0]}" =~ ^[0-9] ]]; then
    echo "$(date -Iseconds),${f[${col[PID]}]},${f[${col[%CPU]}]},${f[${col[RSS]}]},${f[${col[VSZ]}]},${f[${col[%MEM]}]}" >> "$out"
  fi
done
