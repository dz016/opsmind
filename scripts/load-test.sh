#!/usr/bin/env bash
# Generate load to trigger the HPA. Usage: ./scripts/load-test.sh <app-url> [seconds]
# Watch in another terminal: kubectl get hpa opsmind -w
set -euo pipefail
URL="${1:?Usage: $0 <app-url, e.g. http://127.0.0.1:8080> [seconds]}"
SECS="${2:-90}"
QUESTIONS=("pod keeps restarting" "image pull error" "hpa not scaling" "ansible unreachable" "kibana no logs")
end=$((SECONDS + SECS))
echo "Sending requests to $URL/ask for ${SECS}s ..."
while [ $SECONDS -lt $end ]; do
  for i in $(seq 1 20); do
    q="${QUESTIONS[$((RANDOM % ${#QUESTIONS[@]}))]}"
    curl -s -o /dev/null -X POST "$URL/ask" -H 'Content-Type: application/json' -d "{\"question\":\"$q\"}" &
  done
  wait
done
echo "Done."
