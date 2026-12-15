# Pod stuck in Pending

A Pending pod has not been scheduled onto any node. The scheduler could not find a node that fits it.

## Diagnose
`kubectl describe pod <pod>` and read the Events. Typical messages:
- "Insufficient cpu" or "Insufficient memory": the requests are bigger than free capacity.
- "pod has unbound immediate PersistentVolumeClaims": the volume could not be created.
- "node(s) had taint": the pod lacks a toleration for a tainted node.

## Fixes
- Lower `resources.requests` or add capacity: `minikube start --cpus=4 --memory=6g`
- Check nodes: `kubectl get nodes` and `kubectl describe node <node>` (Allocated resources).
- Check the PVC and storage class: `kubectl get pvc,storageclass`
- On minikube enable the default storage class: `minikube addons enable default-storageclass`
