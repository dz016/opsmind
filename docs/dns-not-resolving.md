# DNS not resolving inside the cluster

A pod cannot find a Service by its name. The logs show errors such as `could not resolve host`, `Name or service not known` or `NXDOMAIN`. CoreDNS, the cluster's DNS server, turns a Service name into its ClusterIP.

## Diagnose
1. Look up the name from a temporary pod: `kubectl run tmp --rm -it --restart=Never --image=busybox:1.28 -- nslookup <service>.<namespace>`
2. Does the Service exist, and in which namespace? `kubectl get svc -A`
3. Are the CoreDNS pods Running? `kubectl get pods -n kube-system -l k8s-app=kube-dns`
4. Does the DNS Service have endpoints? `kubectl get endpoints kube-dns -n kube-system`
5. Check the CoreDNS logs for errors: `kubectl logs -n kube-system -l k8s-app=kube-dns`

## Fix
- Wrong name or namespace: from another namespace, a DNS lookup needs `<service>.<namespace>` (full form `<service>.<namespace>.svc.cluster.local`).
- Service missing: create it with `kubectl apply -f <service-file>.yaml`.
- CoreDNS pods not Running or failing: `kubectl rollout restart deployment coredns -n kube-system`, then repeat the lookup.
- Name resolves but the connection is refused or times out: DNS is working, so check the Service's endpoints and `targetPort` instead.
