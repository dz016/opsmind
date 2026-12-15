# Jenkins and Docker concepts

Concept notes for the course (Modules 2 and 3): Jenkins security and roles, integrating Jenkins with Ansible, and keeping Jenkins agents healthy with Docker.

## Jenkins Role-based Authorization: Manage and Assign Roles
With the **Role-based Authorization Strategy** plugin, Jenkins → Manage Jenkins → **Manage and Assign Roles**:
- **Manage Roles**: define roles with a set of permissions: global roles (admin, developer, viewer), item/project roles (matched by a job-name pattern), agent roles.
- **Assign Roles**: **assign those roles (permissions) to users or groups**.
**Purpose**: **control who can do what** (least privilege): e.g. developers can build and read their own jobs, viewers can only read, only admins can configure Jenkins. It improves security and accountability in a shared Jenkins.

## Trigger an Ansible playbook from a Jenkins build
Add a stage after the build/test stages that runs the playbook, using the shell step or the **Ansible plugin** (`ansiblePlaybook` step):
```groovy
stage('Deploy') {
  steps {
    sh 'ansible-playbook -i inventory.ini deploy.yml -e tag=${BUILD_NUMBER}'
    // or: ansiblePlaybook playbook: 'deploy.yml', inventory: 'inventory.ini'
  }
}
```
Jenkins runs the playbook only when the earlier stages succeed. If an Ansible task fails, the playbook exits non-zero and the Jenkins build fails; use `ignore_errors: yes` on tasks whose failure is acceptable.

## Jenkins pipeline basics
A **Jenkinsfile** (pipeline as code) lives in the repository. Declarative syntax: `pipeline { agent any; stages { stage('Build') { steps { ... } } } post { ... } }`. Triggers: GitHub webhook (`githubPush()`), poll SCM, cron. Credentials are stored in Jenkins and injected with `credentials()` / `withCredentials`. Master/controller schedules jobs; **agents** (nodes) execute them.

## Jenkins agent out of disk space after Docker builds: prune
Every Docker build leaves images, stopped containers and build cache on the agent, so the disk fills up. Fix: add a **cleanup stage / post step** that prunes unused Docker data:
```groovy
post { always { sh 'docker image prune -f && docker builder prune -f' } }
```
Or periodically `docker system prune -af --volumes`. Also discard old builds (`buildDiscarder(logRotator(numToKeepStr: '10'))`) and clean the workspace (`cleanWs()`).

## Docker architecture: client, daemon, containerd, runc
The **docker CLI** talks to the **Docker daemon (dockerd)** over a REST API. dockerd builds images and manages networks/volumes, and delegates containers to **containerd** (the container runtime), which uses **runc** to create containers with Linux **namespaces** (isolation) and **cgroups** (resource limits). Docker is built on containerd; Kubernetes uses containerd directly via the CRI.

## Image vs container, Dockerfile, layers
An **image** is a read-only template made of layers (one per Dockerfile instruction); a **container** is a running instance of an image with a writable layer. Dockerfile instructions: FROM, RUN, COPY, ADD, WORKDIR, ENV, EXPOSE, CMD, ENTRYPOINT. **Multi-stage builds** keep the final image small. Docker Compose runs multi-container apps from `docker-compose.yml` (`docker compose up -d`).
