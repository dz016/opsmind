# Docker Hub rate limit (toomanyrequests)

A download from Docker Hub fails with `toomanyrequests: You have reached your pull rate limit`. Docker Hub caps how many downloads a client may make in six hours, and anonymous clients get a much lower cap than logged-in ones. Everything behind one network address shares the anonymous cap.

## Diagnose
1. Read the exact message: `kubectl describe pod <pod>` (Events section) or the output of `docker pull <image>`. The words `rate limit` or `toomanyrequests` confirm this problem, while `not found` or `unauthorized` mean a different one.
2. Check that Docker is logged in: `docker login`. An anonymous client uses the low shared cap.
3. Find jobs that download too often: `kubectl get pods -A` and look for pods restarting or being rescheduled in a loop, because each new start uses allowance.

## Fix
- Log in to get the higher cap: `docker login -u <user>`. In Jenkins, use the `dockerhub-creds` credential for every download and upload.
- In Kubernetes, give pods credentials: `kubectl create secret docker-registry regcred --docker-username=<user> --docker-password=<token>`, then reference it with `imagePullSecrets` in the Deployment.
- Download less often: `imagePullPolicy: IfNotPresent` lets a node reuse what it already has, and pinned tags (not `latest`) avoid needless downloads.
- Wait for the six-hour window to reset, or mirror the base images to another registry.
