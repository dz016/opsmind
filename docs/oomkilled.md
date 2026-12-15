# Container OOMKilled (out of memory)

The container used more memory than its limit, so the kernel killed it. `kubectl describe pod` shows `Last State: Terminated, Reason: OOMKilled` and exit code 137.

## Diagnose
1. `kubectl describe pod <pod>` and look for `OOMKilled` and exit code 137.
2. Check live usage (needs metrics-server): `kubectl top pod <pod>`
3. Compare usage with `resources.limits.memory` in the deployment.

## Fixes
- Raise the memory limit, for example `limits: memory: 512Mi`, then apply the deployment.
- Lower memory use in the app: smaller batches, fewer worker processes, stream large files.
- For Java apps set the heap below the limit, for example `-Xmx384m` for a 512Mi limit.
- Elasticsearch: set `ES_JAVA_OPTS=-Xms1g -Xmx1g` and give the container at least 2Gi.
