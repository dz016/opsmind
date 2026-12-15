# Node disk pressure and pods evicted

Pods are `Evicted`, or the node shows the `DiskPressure` condition. The node is running out of disk space.

## Diagnose
1. `kubectl describe node <node>` and check Conditions for `DiskPressure=True`.
2. `kubectl get pods -A | grep Evicted`
3. On the node: `df -h` and `du -sh /var/lib/docker /var/log`

## Fixes
- Delete evicted pods: `kubectl delete pod --field-selector=status.phase=Failed -A`
- Remove unused images: `minikube ssh -- docker image prune -af`
- Rotate or limit logs; very large container logs fill the disk.
- Give minikube more disk: `minikube start --disk-size=30g`
