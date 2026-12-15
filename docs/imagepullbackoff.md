# ImagePullBackOff or ErrImagePull

Kubernetes cannot pull the container image for a pod, so the pod stays in `ImagePullBackOff` or `ErrImagePull` and never starts.

## Diagnose
1. `kubectl describe pod <pod>` and read the Events section at the bottom.
2. "manifest unknown" or "not found" means the image name or tag is wrong.
3. "unauthorized" or "pull access denied" means the registry needs credentials.

## Fixes
- Check the tag exists on Docker Hub: `docker pull <user>/<image>:<tag>`
- Fix a typo in the image name in the deployment and re-apply it.
- Private repository: create a pull secret with `kubectl create secret docker-registry regcred --docker-username=<user> --docker-password=<token>` and add `imagePullSecrets` to the pod spec.
- Docker Hub rate limit (toomanyrequests): log in or wait, and avoid pulling `latest` on every deploy.

## Prevention
Tag every image with the build number instead of `latest`, and push before you deploy.
