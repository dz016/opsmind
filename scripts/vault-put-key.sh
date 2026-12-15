#!/usr/bin/env bash
# Store the LLM API key in Vault (dev mode). Usage: ./scripts/vault-put-key.sh <your-api-key>
# Run again after restarting the vault container (dev mode keeps data in memory).
set -euo pipefail
KEY="${1:?Usage: $0 <llm-api-key>}"
docker exec -e VAULT_ADDR=http://127.0.0.1:8200 -e VAULT_TOKEN=root vault \
  vault kv put secret/opsmind llm_api_key="$KEY"
echo "Stored. Check with: docker exec -e VAULT_ADDR=http://127.0.0.1:8200 -e VAULT_TOKEN=root vault vault kv metadata get secret/opsmind"
