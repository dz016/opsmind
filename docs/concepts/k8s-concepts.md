# Kubernetes core concepts

Concept notes for the course (Module 5). Short definitions of the objects and components you need to know.

## Control plane components: API server, etcd, scheduler, controller manager
- **kube-apiserver**: the front door of the cluster. `kubectl` and every component talk to it.
- **etcd**: a distributed key-value store. It stores all cluster configuration and state (every object you create). Back up etcd to back up the cluster.
- **kube-scheduler**: picks a node for each new Pod based on resource requests, taints and affinity.
- **kube-controller-manager**: runs the controllers (Deployment, ReplicaSet, Node, ...) that keep the actual state equal to the desired state.

## Worker node components: kubelet, kube-proxy, container runtime
- **kubelet**: agent on every node. It makes sure the containers of the Pods assigned to its node are running.
- **kube-proxy**: programs the node's networking so Service IPs reach the right Pods.
- **Container runtime**: actually runs containers, e.g. containerd or CRI-O.

## CRI: Container Runtime Interface (kubelet to containerd / CRI-O)
The kubelet talks to the container runtime through the **CRI (Container Runtime Interface)**, a gRPC API. Any CRI-compatible runtime (containerd, CRI-O) can be plugged in. Kubernetes removed dockershim in v1.24, so it no longer talks to the Docker Engine directly.

## Docker and containerd relationship
Docker is built on top of **containerd**. The Docker Engine (dockerd) gives the user-friendly CLI and image build; it hands containers to containerd, which manages their lifecycle and uses **runc** to create them. Kubernetes can use containerd directly through the CRI, without Docker. Images built with Docker (OCI images) run on containerd unchanged.

## Minikube: a local single-node cluster
Minikube runs a **single-node Kubernetes cluster** on your laptop (in a VM or a Docker container) for learning, development and testing. The one node runs both the control plane and the workloads. Useful commands: `minikube start`, `minikube addons enable metrics-server`, `minikube service <name>`, `minikube dashboard`.

## Pod: one main container per Pod
A Pod is the smallest deployable unit: one or more containers that share the network (same IP, localhost) and volumes. Best practice: **one main application container per Pod**. Extra containers are only helpers (sidecar, init). In a microservices architecture, each microservice runs in its own Pods (its own Deployment), so it can be scaled and updated independently. Do not put several services in one Pod.

## Sidecar container
A sidecar runs **alongside the main container in the same Pod for the Pod's whole life** and adds a supporting feature without changing the app: log shipping, a proxy (service mesh), config reloading, file sync. It shares the Pod's network and volumes.

## Init container
An init container **runs to completion before the main containers start**. Init containers run one after another; if one fails, the Pod restarts it. Use them for setup: waiting for a database or service to be ready, downloading config, running migrations, setting permissions.

## BusyBox image
BusyBox is a tiny image (about 1-5 MB) with common Unix tools (sh, ls, wget, nslookup). It is used for **temporary debug/test Pods**, init containers, and quick commands: `kubectl run tmp --rm -it --image=busybox -- sh`, then `wget -qO- http://my-service` or `nslookup my-service` to test connectivity and DNS.

## ReplicaSet and self-healing
A ReplicaSet keeps the specified number of Pod replicas running. If a Pod crashes or its node dies, the controller **automatically replaces it**. This is Kubernetes **self-healing**: controllers (ReplicaSet/Deployment) compare the desired state with the actual state and fix differences. Liveness probes restart unhealthy containers.

## Deployment: desired state, rolling updates, rollbacks
A Deployment manages ReplicaSets. You declare the **desired state** (image, number of replicas) and the Deployment controller maintains it: it creates Pods, replaces failed ones, does **rolling updates** with zero downtime, and supports **rollback** (`kubectl rollout undo deployment/<name>`). Use Deployments for stateless apps.

## Scale a Deployment to N replicas
- Imperative: `kubectl scale deployment <name> --replicas=5`
- Declarative: set `spec.replicas: 5` in the YAML and `kubectl apply -f deployment.yaml`
- Automatic: a HorizontalPodAutoscaler changes the replica count from CPU/memory metrics.

## StatefulSet with PersistentVolumes for databases
For a database that must **keep its data when Pods are deleted or rescheduled**, use a **StatefulSet with PersistentVolumeClaims** (`volumeClaimTemplates`). Each Pod gets a stable name (db-0, db-1), stable DNS through a headless Service, and its own PersistentVolume that is re-attached when the Pod is recreated. Data in a container's filesystem or an emptyDir is lost when the Pod is deleted.

## PersistentVolume (PV) and PersistentVolumeClaim (PVC)
A **PV** is a piece of storage in the cluster (provisioned by an admin or dynamically by a StorageClass). A **PVC** is a Pod's request for storage (size, access mode). The PVC binds to a PV and the Pod mounts the PVC. The data lives outside the Pod's lifecycle.

## ConfigMap and Secret
- **ConfigMap**: stores **non-confidential configuration** as key-value pairs (env vars, config files, URLs, feature flags), so config is separate from the container image. Inject as environment variables or mount as files.
- **Secret**: same idea for **sensitive data** (passwords, tokens, keys). Base64-encoded, can be encrypted at rest and restricted with RBAC.

## Service types: ClusterIP, NodePort, LoadBalancer
A Service gives a stable IP/DNS name and load-balances across matching Pods.
- **ClusterIP (default)**: reachable **only inside the cluster**. Use it for internal communication, e.g. backend to database, so the **database is never exposed to the internet**.
- **NodePort**: opens a port (30000-32767) on every node, so it is reachable from outside the cluster.
- **LoadBalancer**: asks the cloud provider for an external load balancer with a public IP.
Mixed setups: internal services (database, internal APIs) use ClusterIP; public services (frontend) use NodePort/LoadBalancer, or best, an Ingress.

## Ingress: expose HTTP(S) through a domain name
An **Ingress** exposes **HTTP/HTTPS** routes from outside the cluster to Services, with **host-based (domain name) and path-based routing** and TLS. It needs an **Ingress controller** (e.g. NGINX: `minikube addons enable ingress`). Use it when a web app must be reachable from the internet through a domain name and only HTTP traffic should be exposed; the Services behind it stay ClusterIP.

## Namespaces: isolate environments and teams
A namespace is a virtual cluster inside one physical cluster. Use namespaces to **run dev, test and prod (or different teams) in the same cluster**, isolated from each other: names only need to be unique per namespace, and you can apply ResourceQuotas, LimitRanges, RBAC and NetworkPolicies per namespace. `kubectl create namespace dev`, `kubectl get pods -n dev`. To isolate a development team from production: give each its own namespace + ResourceQuota (+ RBAC).

## NetworkPolicy
A NetworkPolicy restricts which Pods can talk to which (like a firewall for Pods), e.g. allow only the backend Pods to reach the database Pods. It needs a network plugin that enforces policies (Calico, Cilium).
