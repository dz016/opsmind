# Pod in CrashLoopBackOff

A pod shows status `CrashLoopBackOff` when its container starts, exits, and Kubernetes keeps restarting it with increasing delays. The pod keeps restarting and never becomes Ready.

## Diagnose
1. See the logs from the crashed container, not the new one: `kubectl logs <pod> --previous`
2. Check events, exit code and last state: `kubectl describe pod <pod>`
3. Exit code 137 means the container was killed (often OOMKilled). Exit code 1 usually means the application itself crashed.

## Common causes and fixes
- Application error on startup (missing env var, bad config file): fix the config and redeploy.
- Missing secret or configmap: `kubectl get secret,configmap` and create the missing one.
- Liveness probe kills the app before it is ready: increase `initialDelaySeconds` or use a `startupProbe`.
- Out of memory: see the OOMKilled runbook and raise `resources.limits.memory`.
- Wrong command or entrypoint in the image: run it locally with `docker run -it <image> sh`.

## Roll back quickly
If the crash started with a new release: `kubectl rollout undo deployment/<name>`
