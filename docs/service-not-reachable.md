# Service not reachable or connection refused

The app runs but you cannot open it through its Kubernetes Service: connection refused, timeout, or 503.

## Diagnose
1. Does the Service have endpoints? `kubectl get endpoints <service>`. Empty means the selector does not match pod labels or no pod is Ready.
2. Compare `kubectl get svc <service> -o yaml` selector with `kubectl get pods --show-labels`.
3. Check `targetPort` matches the port the container actually listens on.
4. Test from inside the cluster: `kubectl run tmp --rm -it --image=busybox -- wget -qO- http://<service>:<port>/health`

## Fixes
- Fix the label selector or the targetPort and re-apply.
- The app must listen on `0.0.0.0`, not `127.0.0.1`.
- On minikube with the Docker driver (macOS), NodePorts are not reachable directly. Use `minikube service <service> --url` or `kubectl port-forward svc/<service> 8080:80`.
