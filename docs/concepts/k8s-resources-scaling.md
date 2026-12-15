# Kubernetes resources, quotas and autoscaling

Concept notes for the course (Module 5): CPU/memory units, requests and limits, ResourceQuota, LimitRange and the Horizontal Pod Autoscaler (HPA).

## CPU units: millicores (1 CPU = 1000m)
CPU is measured in cores. **1 CPU = 1000 millicores (1000m)**. So 500m = 0.5 CPU, 250m = a quarter of a core, 100m = 0.1 CPU. Memory uses bytes: Mi (mebibytes), Gi (gibibytes), e.g. 128Mi.

## CPU utilisation percentage: usage divided by request
HPA and `kubectl top` percentages are measured **against the request**, not the limit: utilisation = usage / request x 100.
Example: a Pod requests 500m CPU and uses 175m: 175 / 500 x 100 = **35%**.
Example: request 200m, usage 300m: 150% (usage can exceed the request, up to the limit).

## Requests and limits: scheduling vs runtime
- **requests**: the guaranteed minimum. The **scheduler uses requests** to choose a node with enough free capacity. A Pod whose requests fit on no node stays **Pending**.
- **limits**: the maximum at **runtime**. Above the CPU limit the container is **throttled**; above the memory limit it is **OOMKilled** (exit code 137).
Setting requests and limits on every container **prevents a Pod from consuming excessive CPU and memory** and starving its neighbours.
```yaml
resources:
  requests: {cpu: "250m", memory: "128Mi"}
  limits:   {cpu: "500m", memory: "256Mi"}
```

## Why a Pod is not scheduled (Pending)
Common reasons a Pod is not getting scheduled on any node: **insufficient CPU or memory** (requests larger than free capacity on every node), node taints without matching tolerations, nodeSelector/affinity rules no node satisfies, or an unbound PersistentVolumeClaim. Check `kubectl describe pod <pod>` events.

## ResourceQuota: limit total resources per namespace
A **ResourceQuota** limits the **aggregate (total) resource consumption in a namespace**: total CPU/memory requests and limits, and object counts (pods, services, PVCs). It is the Kubernetes resource used to **enforce resource limits on a namespace**. When a quota for CPU/memory is set, every new Pod in that namespace must declare requests/limits, and Pods that would exceed the quota are rejected.
```yaml
apiVersion: v1
kind: ResourceQuota
metadata: {name: dev-quota, namespace: dev}
spec:
  hard: {requests.cpu: "2", requests.memory: 2Gi, limits.cpu: "4", limits.memory: 4Gi, pods: "10"}
```

## LimitRange: per-container defaults and min/max
A **LimitRange** sets **default** requests/limits and min/max values **per container or Pod** in a namespace. ResourceQuota caps the namespace total; LimitRange controls each individual container.

## Horizontal Pod Autoscaler (HPA)
The HPA **automatically scales the number of Pod replicas** of a Deployment based on observed metrics (CPU, memory, custom). Use it for a **sudden spike in traffic**: the frontend Pods scale out dynamically and scale back in when load drops. It needs the **metrics-server** (`minikube addons enable metrics-server`) and CPU **requests** on the Pods.
`kubectl autoscale deployment web --cpu-percent=50 --min=2 --max=10`

## HPA formula: desiredReplicas = ceil(currentReplicas x currentMetric / targetMetric)
The HPA calculates the desired number of pods as:
**desiredReplicas = ceil( currentReplicas x ( currentMetricValue / desiredMetricValue ) )**
Example: target CPU 60%, 12 Pods running at 90% average CPU: 12 x 90 / 60 = **18 Pods**.
Example: 4 Pods at 25% with target 50%: 4 x 25 / 50 = 2 Pods (scale in, never below minReplicas).
The result is always kept between minReplicas and maxReplicas.

## Vertical Pod Autoscaler and Cluster Autoscaler
- **VPA** changes the requests/limits of Pods (bigger Pods) instead of the number of Pods.
- **Cluster Autoscaler** adds or removes nodes when Pods are Pending for lack of capacity.
