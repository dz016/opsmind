# Rollout Rollback Demo (course material, Kubernetes)

Source: 5_Kubernetes/Rollout_Rollback_Demo.docx

## Overview
- Demo OverviewThis demo walks through a complete rollout and rollback cycle for an nginx Deployment on Minikube. Students will observe zero-downtime updates, inspect rollout history, and recover to a previous version with a single command. The procedure incorporates several reliability fixes learned from running this demo live in the classroom.
- Prerequisites
- Before starting, confirm your environment is ready:
- A running Minikube cluster with the Docker driver.
- kubectl installed and pointing at the Minikube context.
- At least 4 GB RAM free on the VM (see note below).
- Verify the cluster is healthy:
- minikube statuskubectl get nodes
- Expected output:
- minikubetype: Control Planehost: Runningkubelet: Runningapiserver: Runningkubeconfig: ConfiguredNAME STATUS ROLES AGE VERSIONminikube Ready control-plane 5m v1.35.1
- Note: If minikube start fails with "connection refused" on localhost:8443, reduce the memory allocation. On an 8 GB VM, start Minikube with --memory=4096 instead of --memory=8000. Over-allocating memory causes the kubelet and API server to be OOM-killed silently.

## Step 1 — Create the Initial Deployment
- Create an nginx Deployment with three replicas using image nginx:1.25, then expose it as a NodePort service.
- Command
- kubectl create deployment nginx-demo --image=nginx:1.25 --replicas=3kubectl expose deployment nginx-demo --port=80 --type=NodePort
- Verify three pods are running
- kubectl get pods -l app=nginx-demokubectl get deployment nginx-demo
- Expected output
- NAME READY STATUS RESTARTS AGEnginx-demo-xxxxxxxxx-aaaaa 1/1 Running 0 20snginx-demo-xxxxxxxxx-bbbbb 1/1 Running 0 20snginx-demo-xxxxxxxxx-ccccc 1/1 Running 0 20sNAME READY UP-TO-DATE AVAILABLE AGEnginx-demo 3/3 3 3 20s

## Step 2 — Get a Stable Access URL
- Rather than using kubectl port-forward (which attaches to a specific pod and breaks during rollouts), use minikube service to get a stable NodePort URL that survives pod restarts, rollouts, and rollbacks.
- Common Pitfall: Do not use kubectl port-forward for this demo. port-forward binds to a specific pod by its unique ID. When a rollout replaces that pod, the forward breaks mid-demo with "lost connection to pod" errors. The minikube service URL uses the NodePort and remains stable throughout every transition.
- Get the stable URL
- minikube service nginx-demo --url
- Expected output
- http://192.168.49.2:30080
- Save it as a shell variable so subsequent curl commands stay readable:
- NGINX_URL=$(minikube service nginx-demo --url)echo $NGINX_URL
- Confirm the initial version
- curl -I $NGINX_URL
- Expected output
- HTTP/1.1 200 OKServer: nginx/1.25.5Date: ...Content-Type: text/html
- You can also confirm the running image directly from the Deployment:
- kubectl describe deployment nginx-demo | grep Image
- Image: nginx:1.25

## Step 3 — Rollout to nginx v1.26
- This is the headline moment. A single command updates all three pods using Kubernetes' default RollingUpdate strategy, replacing pods one at a time so the service stays available throughout.
- Trigger the update
- kubectl set image deployment/nginx-demo nginx=nginx:1.26
- Watch the rolling update
- kubectl rollout status deployment/nginx-demo
- Expected output
- Waiting for deployment "nginx-demo" rollout to finish: 1 out of 3 new replicas have been updated...Waiting for deployment "nginx-demo" rollout to finish: 2 out of 3 new replicas have been updated...Waiting for deployment "nginx-demo" rollout to finish: 1 old replicas are pending termination...deployment "nginx-demo" successfully rolled out
- Verify the new version is live
- curl -I $NGINX_URL
- HTTP/1.1 200 OKServer: nginx/1.26.3
- Note: Kubernetes replaced the pods one at a time. At no point were all three pods down simultaneously — this is the default RollingUpdate strategy. The alternative strategy, Recreate, would terminate all old pods first and cause brief downtime.

## Step 4 — View the Rollout History
- Kubernetes automatically records each rollout. The history is used for rollbacks.
- Command
- kubectl rollout history deployment/nginx-demo
- Expected output
- deployment.apps/nginx-demoREVISION CHANGE-CAUSE1 <none>2 <none>
- Revision 1 corresponds to nginx:1.25 and revision 2 to nginx:1.26 (current).
- Note: The CHANGE-CAUSE column shows <none> because no annotation was attached. To produce meaningful audit trails in production, annotate each deployment: kubectl annotate deployment/nginx-demo kubernetes.io/change-cause="Upgraded to nginx 1.26" before rolling out.

## Step 5 — Rollback to the Previous Version
- Simulate discovering a problem in nginx:1.26 and recovering to nginx:1.25 with a single command. No YAML edits, no manual re-deployment.
- Trigger the rollback
- kubectl rollout undo deployment/nginx-demo
- Watch the transition
- kubectl rollout status deployment/nginx-demo
- Expected output
- deployment.apps/nginx-demo rolled backWaiting for deployment "nginx-demo" rollout to finish: 1 out of 3 new replicas have been updated...deployment "nginx-demo" successfully rolled out
- Verify the rollback succeeded
- curl -I $NGINX_URL
- HTTP/1.1 200 OKServer: nginx/1.25.5
- The service URL ($NGINX_URL) did not change. Students see the same URL respond with the rolled-back version — no reconnection, no broken terminal, no wasted class time.

## Step 6 — Rollback to a Specific Revision (Optional)
- If you prefer jumping to a specific revision rather than stepping back one:
- Command
- kubectl rollout undo deployment/nginx-demo --to-revision=1
- This is useful when multiple rollouts have occurred and you need to return to a known-good state from several versions ago.

## Step 7 — Cleanup
- Remove the demo resources to free up cluster capacity:
- kubectl delete service nginx-demokubectl delete deployment nginx-demo
- Verify nothing remains:
- kubectl get deployment,service,pods -l app=nginx-demo
- No resources found in default namespace.
- Quick Reference
- A condensed command list for reviewing the workflow:
- Action | Command
- Create Deployment | kubectl create deployment nginx-demo --image=nginx:1.25 --replicas=3
- Expose Service | kubectl expose deployment nginx-demo --port=80 --type=NodePort
- Get stable URL | minikube service nginx-demo --url
- Trigger rollout | kubectl set image deployment/nginx-demo nginx=nginx:1.26
- Watch progress | kubectl rollout status deployment/nginx-demo
- View history | kubectl rollout history deployment/nginx-demo
- Rollback one step | kubectl rollout undo deployment/nginx-demo
- Rollback to revision N | kubectl rollout undo deployment/nginx-demo --to-revision=N
- Cleanup | kubectl delete service,deployment nginx-demo
- Troubleshooting
- These are the most common issues that arise during classroom runs of this demo, based on live session experience.
- Issue 1: port 8080: bind: address already in use
- Symptom when running kubectl port-forward:
- Unable to listen on port 8080: bind: address already in useerror: unable to listen on any of the requested ports: [{8080 80}]
- Cause: A previous kubectl port-forward process is still running in the background (typically left over from an earlier demo run or a terminal that was closed without Ctrl+C).
- Fix
- pkill -f "kubectl port-forward"# Then retry your port-forward or use minikube service --url instead
- Issue 2: lost connection to pod after rollout

## Step 7 — Cleanup (continued)
- Symptom during rollback:
- error forwarding port 80 to pod bd674a3a...: container not runningerror: lost connection to pod
- Cause: kubectl port-forward attaches to a specific pod by unique ID. When the rollout replaces that pod, the connection breaks.
- Fix
- Use minikube service --url (as in Step 2 of this document) instead of port-forward. The NodePort URL survives pod replacements.
- Issue 3: Minikube API server connection refused
- Symptom during minikube start:
- Enabling 'default-storageclass' returned an error: ...dial tcp [::1]:8443: connect: connection refused
- Cause: The API server failed to start cleanly, usually due to insufficient memory on the host VM.
- Fix
- minikube deleteminikube start --driver=docker --cpus=2 --memory=4096
- On an 8 GB VM, give Minikube 4 GB, not 8 GB. Leave the remainder for the Ubuntu host, Docker daemon, and editor.
- Teaching Checklist
- Before running this demo in class, confirm each item:
- Minikube is already running (run minikube start beforehand to avoid classroom wait).
- The NGINX_URL environment variable is set and curl returns 200 OK on Server: nginx/1.25.x.
- No stray kubectl port-forward processes are running (run pkill -f "kubectl port-forward" as a clean slate).
- A second terminal window is open and ready for the watch command kubectl get pods -l app=nginx-demo --watch to show live pod transitions during the rollout.
- The classroom projector is showing the terminal with a font size large enough to read (16pt minimum).
