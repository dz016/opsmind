# Vault secret errors (permission denied, sealed, not found)

Reading a secret from HashiCorp Vault fails with 403 permission denied, "Vault is sealed", or 404 not found.

## Diagnose
1. `export VAULT_ADDR=http://127.0.0.1:8200` and run `vault status`
2. Check the token: `vault token lookup`
3. List secrets: `vault kv get secret/opsmind`

## Fixes
- 403 permission denied: wrong or expired token, or the policy does not allow the path.
- Sealed: unseal with `vault operator unseal` (dev mode is always unsealed).
- 404: KV v2 API paths include `data`, for example `/v1/secret/data/opsmind`, while the CLI path is `secret/opsmind`.
- Dev mode keeps secrets in memory, so after a restart run `vault kv put secret/opsmind llm_api_key=<key>` again.
