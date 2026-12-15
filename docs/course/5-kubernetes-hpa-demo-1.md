# HPA Demo 1 (course material, Kubernetes)

Source: 5_Kubernetes/HPA_Demo_1.docx

## Overview
- Horizontal Pod Autoscaler DemoDynamic Scaling: 2 → 10 → 2 Pods
- Demo OverviewThis demo shows the Horizontal Pod Autoscaler (HPA) in action on Minikube. Starting from 2 pods, synthetic load triggers a scale-up to 10 pods, and stopping the load triggers a scale-down back to 2 pods. The full cycle completes within approximately 10 minutes. The workload uses the official Kubernetes hpa-example image so that each HTTP request produces enough CPU work to trigger scaling quickly.
- Prerequisites
- Before starting, confirm your environment is ready:
- A running Minikube cluster.
- kubectl configured and pointing at the Minikube context.
- The metrics-server addon enabled. HPA cannot make scaling decisions without it.
- Enable metrics-server
- minikube addons enable metrics-serverkubectl get deployment metrics-server -n kube-system
- Wait until metrics-server shows READY 1/1, then verify metrics are flowing:
- kubectl top nodes
- Expected output
- NAME CPU(cores) CPU% MEMORY(bytes) MEMORY%minikube 245m 2% 1120Mi 6%
- Important: If kubectl top nodes returns "error: Metrics API not available" after waiting 60 seconds, apply the kubelet TLS fix that Minikube often requires: kubectl patch deployment metrics-server -n kube-system --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'. Wait for the rollout to complete, then retry.

## Step 1 — Create the Deployment and Service
- Save the following as hpa-demo.yaml. This manifest uses the official Kubernetes HPA example image, which runs a small PHP script that performs CPU-intensive math on every HTTP request. This ensures each request produces enough CPU load for HPA to react within seconds.
- apiVersion: apps/v1kind: Deploymentmetadata: name: hpa-demospec: replicas: 2 selector: matchLabels: app: hpa-demo template: metadata: labels: app: hpa-demo spec: containers: - name: php-apache image: registry.k8s.io/hpa-example ports: - containerPort: 80 resources: requests: cpu: 100m limits: cpu: 200m---apiVersion: v1kind: Servicemetadata: name: hpa-demospec: selector: app: hpa-demo ports: - port: 80 targetPort: 80 type: ClusterIP
- Apply it
- kubectl apply -f hpa-demo.yaml
- Important: Do not substitute nginx for the php-apache image. A static nginx response consumes approximately 1 ms of CPU per request, which is too light to trigger scaling even under hundreds of parallel connections, especially on multi-core hosts. The hpa-example image performs a measurable math loop per request and is specifically designed for this demo.
- Note: The resources.requests.cpu: 100m line is essential. Without it, HPA has no baseline to compute utilization percentages against, and scaling will not occur. Always set CPU requests on Deployments that will be autoscaled.

## Step 2 — Create the HPA
- Save the following as hpa.yaml:
- apiVersion: autoscaling/v2kind: HorizontalPodAutoscalermetadata: name: hpa-demospec: scaleTargetRef: apiVersion: apps/v1 kind: Deployment name: hpa-demo minReplicas: 2 maxReplicas: 10 metrics: - type: Resource resource: name: cpu target: type: Utilization averageUtilization: 20 behavior: scaleDown: stabilizationWindowSeconds: 30 policies: - type: Percent value: 100 periodSeconds: 15 scaleUp: stabilizationWindowSeconds: 0 policies: - type: Percent value: 100 periodSeconds: 15
- Apply it
- kubectl apply -f hpa.yaml
- Note: Two tweaks make this demo classroom-friendly. averageUtilization: 20 is a deliberately low target so HPA reacts quickly to modest load. stabilizationWindowSeconds: 30 shortens the scale-down delay from the default 300 seconds (5 minutes) to 30 seconds, so the full scale-up and scale-down cycle fits within one class.

## Step 3 — Open the Watch Terminal
- In Terminal 1, start watching the HPA and pods side by side. Leave this window visible for the entire demo — this is what students will observe in real time.
- watch -n 2 'kubectl get hpa hpa-demo; echo; kubectl get pods -l app=hpa-demo'
- Initial output
- NAME REFERENCE TARGETS MINPODS MAXPODS REPLICAS AGEhpa-demo Deployment/hpa-demo 0%/20% 2 10 2 30sNAME READY STATUS RESTARTS AGEhpa-demo-xxxxxxxxx-aaaaa 1/1 Running 0 1mhpa-demo-xxxxxxxxx-bbbbb 1/1 Running 0 1m
- Note: Before starting the load in Step 4, the TARGETS column should show a low value such as 0%/20% or 1%/20%. If it shows <unknown>/20%, metrics-server is not yet providing pod metrics — wait 30 seconds and retry, or apply the TLS fix from the Prerequisites section.

## Step 4 — Generate Load (Scale-Up Phase)
- In Terminal 2, launch an in-cluster load generator. Running the load inside the cluster eliminates network latency and guarantees every request reaches the pods quickly.
- kubectl run -i --tty load-generator --rm --image=busybox:1.28 --restart=Never \ -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://hpa-demo; done"
- This spins up a throwaway busybox pod that issues HTTP requests to the hpa-demo service in a tight loop. Each request triggers the PHP math loop on a backend pod, producing real CPU load.
- Note: The load generator uses the service DNS name http://hpa-demo directly, not the NodePort URL. Cluster-internal DNS resolution is automatic for any service in the same namespace, which is both simpler and faster than routing through minikube service --url.
- Observe Terminal 1
- Within 30 to 60 seconds you should see the replica count climb:
- NAME TARGETS REPLICAShpa-demo 85%/20% 4NAME TARGETS REPLICAShpa-demo 180%/20% 7NAME TARGETS REPLICAShpa-demo 240%/20% 10
- Note: The TARGETS column shows measured vs. target utilization. 240%/20% means each pod is currently using 240% of its 100m CPU request (that is, 240m per pod) against a 20% target. The HPA computes desired pods = (240/20) times current pods and caps the result at maxReplicas: 10.

## Step 5 — Stop the Load (Scale-Down Phase)
- In Terminal 2, press Ctrl+C to exit the wget loop. The --rm flag automatically deletes the load-generator pod.
- Observe Terminal 1
- CPU utilization drops almost immediately, but the pod count stays at 10 for about 30 seconds. This is the stabilization window at work — it prevents the HPA from scaling down aggressively in response to brief drops in traffic, which would cause thrashing.
- Then the downscale begins:
- NAME TARGETS REPLICAShpa-demo 0%/20% 10 (stabilization window active)NAME TARGETS REPLICAShpa-demo 0%/20% 5 (first scale-down step)NAME TARGETS REPLICAShpa-demo 0%/20% 2 (back to minReplicas)
- The descent from 10 to 5 to 2 typically completes within 45 to 60 seconds. Students will see pods transitioning through Terminating status and disappearing from the list.
- Note: In production, the default stabilization window is 5 minutes specifically to avoid scaling down during brief traffic lulls. This demo uses 30 seconds purely to fit the full cycle into one class session. Do not use this short value in real deployments.

## Step 6 — Cleanup
- Remove all demo resources in a single command:
- kubectl delete hpa,deployment,service hpa-demo
- Verify nothing remains:
- kubectl get hpa,deployment,service -l app=hpa-demo
- No resources found in default namespace.
- Note: If you pressed Ctrl+C during Step 5, the --rm flag already removed the load-generator pod automatically. If for any reason that pod is still present, remove it explicitly with: kubectl delete pod load-generator
- Quick Reference
- Condensed command list for reviewing the workflow:
- Action | Command
- Enable metrics | minikube addons enable metrics-server
- Apply Deployment | kubectl apply -f hpa-demo.yaml
- Apply HPA | kubectl apply -f hpa.yaml
- Watch (Terminal 1) | watch -n 2 'kubectl get hpa hpa-demo; echo; kubectl get pods -l app=hpa-demo'
- Load (Terminal 2) | kubectl run -i --tty load-generator --rm --image=busybox:1.28 --restart=Never -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://hpa-demo; done"
- Stop load | Ctrl+C in Terminal 2
- Cleanup | kubectl delete hpa,deployment,service hpa-demo
