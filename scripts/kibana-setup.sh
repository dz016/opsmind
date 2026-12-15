#!/usr/bin/env bash
# Create the Kibana data view for OpsMind logs (run once, after ELK is up).
set -euo pipefail
curl -sf -X POST http://localhost:5601/api/data_views/data_view \
  -H 'kbn-xsrf: true' -H 'Content-Type: application/json' \
  -d '{"data_view":{"title":"opsmind-*","name":"OpsMind logs","timeFieldName":"@timestamp"}}' >/dev/null \
  && echo "Data view 'OpsMind logs' created. Open http://localhost:5601 -> Discover." \
  || echo "Could not create data view (Kibana not ready yet, or it already exists)."
