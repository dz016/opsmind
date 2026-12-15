# Deployment rollout stuck or failed release

`kubectl rollout status` hangs or times out after a deploy, new pods never become Ready, or a release broke the app.

## Diagnose
1. `kubectl rollout status deployment/<name> --timeout=120s`
2. `kubectl get pods` to see if the new pods crash, cannot pull the image, or fail readiness.
3. `kubectl describe pod <new-pod>` for readiness probe failures.

## Roll back
- Undo to the previous version: `kubectl rollout undo deployment/<name>`
- See history: `kubectl rollout history deployment/<name>`

## Zero-downtime settings
Use `strategy.rollingUpdate.maxUnavailable: 0` and `maxSurge: 1` plus a readinessProbe, so old pods keep serving traffic until new pods are Ready.
