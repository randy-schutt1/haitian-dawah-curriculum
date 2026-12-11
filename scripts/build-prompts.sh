#!/usr/bin/env bash
# Builds the paste-ready Gemini prompts in agents/gemini/ from the shared parts.
# Run after editing anything in agents/shared/, agents/contracts.md or agents/roles/.
# --check: fail if agents/gemini/ is out of date (nothing is written).
set -euo pipefail
cd "$(dirname "$0")/.."

roles=(scout ethnographer comparative-theologian lexicographer)
check=false
[[ "${1:-}" == "--check" ]] && check=true
stale=0

for i in "${!roles[@]}"; do
  role=${roles[$i]}
  src="agents/roles/$role.md"
  out="agents/gemini/0$((i + 1))-$role.prompt.md"
  title=$(head -1 "$src" | sed 's/^# Your role: //')
  built=$(
    printf 'You are %s, one agent in the team described below. Read all of it, then do the work your role describes.\n\n' "$title"
    cat agents/shared/mission.md; echo
    cat agents/shared/research-rules.md; echo
    cat agents/contracts.md; echo
    cat "$src"
  )
  if $check; then
    if [[ ! -f "$out" ]] || [[ "$built" != "$(cat "$out")" ]]; then
      echo "out of date: $out"; stale=1
    fi
  else
    printf '%s\n' "$built" > "$out"
    echo "built $out ($(wc -w < "$out" | tr -d ' ') words)"
  fi
done

if $check && [[ $stale -ne 0 ]]; then
  echo "Run scripts/build-prompts.sh"; exit 1
fi
