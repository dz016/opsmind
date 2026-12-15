# HPA not scaling (Horizontal Pod Autoscaler)

The HorizontalPodAutoscaler does not add pods under load, or `kubectl get hpa` shows `<unknown>/50%` for targets.

## Diagnose
1. `kubectl get hpa` and `kubectl describe hpa <name>`
2. `<unknown>` targets mean metrics are missing: `kubectl top pods` must work.

## Fixes
- Install metrics-server. On minikube: `minikube addons enable metrics-server`, then wait one or two minutes.
- The deployment must set `resources.requests.cpu`. HPA percentage is relative to the request.
- Generate real load, for example `hey -z 60s -c 30 -m POST -H "Content-Type: application/json" -d '{"question":"pod crash"}' http://<url>/ask`
- Watch it react: `kubectl get hpa -w`. Scale-down waits about 5 minutes by default.
