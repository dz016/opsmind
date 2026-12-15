# OpsMind: RAG-based DevOps Incident Assistant (AIOps)

OpsMind answers DevOps incident questions ("my pod keeps restarting", "Jenkins doesn't build on push") from a library of runbooks, and course questions ("what does etcd store?", "how do Ansible handlers work?") from the SPE course slides and lab sheets. It uses **Retrieval-Augmented Generation (RAG)**: it finds the most relevant sections, then an LLM writes a short answer from them and cites the sources. If nothing relevant is found, it says "I don't know" instead of guessing.

The app is small on purpose. The project's focus is the DevOps pipeline around it: every `git push` is tested, built into a Docker image, pushed to Docker Hub, deployed to Kubernetes by Ansible with zero downtime, autoscaled by HPA, and its logs are visualised in Kibana.

## Architecture

```
GitHub ──webhook──> Jenkins ──> Test stage (pytest + retrieval quality gate)
                                   │
                                   ├─> docker build ──> Docker Hub (opsmind:<build#>)
                                   │
                                   └─> ansible-playbook deploy.yml
                                          ├─ role vault_secrets: LLM key from Vault -> K8s Secret
                                          └─ role deploy: rolling update of the Deployment
┌──────────────── minikube ────────────────┐        ┌──────── host (docker compose) ───────┐
│ Service (NodePort) -> OpsMind pods (2-5) │        │ Vault                                │
│ HPA (CPU 50%)                            │        │ Logstash :5044 -> Elasticsearch :9200│
│ Filebeat DaemonSet ── pod logs ──────────┼──────> │ Kibana :5601                         │
└──────────────────────────────────────────┘        └──────────────────────────────────────┘
OpsMind pod ──> LLM API (Groq, OpenAI-compatible). With no key it still works in "fallback" mode.
```

| Capability | How |
|---|---|
| Version control | GitHub |
| CI/CD | [Jenkinsfile](Jenkinsfile), GitHub webhook trigger |
| Containerisation | [Dockerfile](Dockerfile) (multi-stage: test + runtime), [docker-compose.yml](docker-compose.yml) |
| Configuration management | [ansible/](ansible/) with roles `infra`, `logging`, `vault_secrets`, `deploy` |
| Orchestration & scaling | [k8s/](k8s/): Deployment (rolling update, probes), Service, HPA |
| Monitoring & logging | JSON logs → Filebeat → Logstash → Elasticsearch → Kibana ([infra/](infra/)) |
| Secure storage | HashiCorp Vault holds the LLM API key |
| AI quality gates | CI tests answer quality, not just code: [tests/test_retrieval.py](tests/test_retrieval.py) (incident questions find the right runbook) and [tests/test_course_questions.py](tests/test_course_questions.py) (40 end-term exam questions must retrieve the fact that answers them, and off-topic questions must get "I don't know"). Jenkins fails the build if answer quality drops. |

### How RAG works here ([app/rag.py](app/rag.py))
1. **Index (at `docker build`)**: every markdown file under [docs/](docs/) is split into sections (`## ` headings; one slide = one section) and turned into TF-IDF vectors (words are lightly stemmed, so "replacing" matches "replaces"), saved inside the image. Adding a document and pushing rebuilds the index.
2. **Retrieve**: the question is vectorised and the 3 most similar sections (cosine similarity) are picked, at most 2 from the same document. Raw slides get a slightly lower weight than the hand-written runbooks and notes, so they don't crowd them out.
3. **Generate**: question + sections go to the LLM with "answer only from these excerpts, cite sources".
4. **Guardrail**: OpsMind answers only if the best section scores at least `MIN_SCORE` (0.10) **and** at least `MIN_COVERAGE` (75%) of the question's words appear in the docs. Otherwise it says it doesn't know. Both thresholds were tuned on the exam questions vs. off-topic questions.

### Knowledge base ([docs/](docs/))

| Folder | What | Written by |
|---|---|---|
| `docs/*.md` | 13 incident runbooks (CrashLoopBackOff, ImagePullBackOff, HPA, Vault, ...) | by hand |
| `docs/concepts/` | Short concept notes: Kubernetes objects, resources & HPA maths, Ansible, Jenkins/Docker | by hand, one concept per section |
| `docs/course/` | The course slides (.pptx) and lab sheets (.docx), converted to markdown | [scripts/import_course.py](scripts/import_course.py) |

To add or refresh course material (e.g. a new module's slides), put the files in the slides folder and run:
```bash
python scripts/import_course.py "/path/to/Slides Folder"   # rewrites docs/course/
pytest -q tests/test_course_questions.py -s                 # check the exam scorecard
```
Then commit and push: Jenkins rebuilds the index and redeploys. The converter uses only the Python standard library. PDFs (published papers, the exam paper) are deliberately not imported. To teach OpsMind a new topic, add a `## ` section to a file in `docs/concepts/`, and add a question for it to `tests/test_course_questions.py`.

## Project structure

```
app/            FastAPI app (main.py), RAG logic (rag.py), index builder, web page
docs/           Knowledge base: runbooks, concepts/ notes, course/ slides
tests/          API tests + retrieval and course-exam quality gates
k8s/            Deployment template, Service, HPA, Filebeat DaemonSet
ansible/        Playbooks (site.yml, deploy.yml) + roles
infra/          docker compose for ELK + Vault, Logstash pipeline
scripts/        Vault key, Kibana data view, load test, course slide import
Jenkinsfile     CI/CD pipeline
```

---

## 1. Run locally (5 minutes)

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
python -m app.build_index
pytest -q
uvicorn app.main:app --reload          # http://localhost:8000
```

With an LLM: get a free API key from https://console.groq.com/keys, then `export LLM_API_KEY=gsk_...` before `uvicorn`, and check it with `python scripts/llm_check.py` (add `--exam` to answer all 40 exam questions). The default model is `openai/gpt-oss-20b` (Groq retired `llama-3.1-8b-instant` for free keys in August 2026); change it with `LLM_MODEL`. The free tier allows about 10 requests/minute: during the HPA load test most requests will hit the limit and OpsMind falls back to showing the docs, which is expected.
If the LLM replies "I don't know", OpsMind shows no sources and logs the question as `low_confidence` (Kibana), the same as a weak search match.
Or with Docker: `cp .env.example .env` (add the key), then `docker compose up --build`.

## 2. One-time setup on macOS

```bash
brew install ansible jenkins ngrok
brew services start jenkins                         # http://localhost:8080
minikube start --cpus=2 --memory=3g
minikube addons enable metrics-server
```
Docker Desktop: Settings → Resources → Memory **6 GB** (minikube 3 GB + Elasticsearch, Logstash, Kibana and Vault about 2.5 GB).
**Minimum laptop: 8 GB RAM, 4 CPU cores.** On an 8 GB machine, close other apps; Elasticsearch runs with a 512 MB heap to fit.

### Infrastructure (ELK + Vault) and first deploy
Replace `<user>` with your Docker Hub username.
```bash
docker build --target runtime -t <user>/opsmind:1 . && docker push <user>/opsmind:1

cd ansible
ansible-playbook site.yml -e image=<user>/opsmind -e tag=1 -e use_vault=false   # starts ELK, Vault, Filebeat, app
cd ..
./scripts/vault-put-key.sh <your-groq-api-key>        # store the key in Vault
cd ansible && ansible-playbook deploy.yml -e image=<user>/opsmind -e tag=1 && cd ..   # now reads key from Vault
./scripts/kibana-setup.sh                             # creates the "OpsMind logs" data view
```

Open the app (keep this terminal open):
```bash
kubectl port-forward svc/opsmind 8081:80              # http://localhost:8081 (Jenkins uses 8080)
```

### Jenkins
1. Open http://localhost:8080 and unlock Jenkins with the password from `cat ~/.jenkins/secrets/initialAdminPassword`.
2. Install suggested plugins (includes Git, Pipeline, GitHub, Credentials Binding, Timestamper).
3. Manage Jenkins → Credentials → add:
   - `dockerhub-creds`: Username with password (Docker Hub username + access token)
   - `vault-token`: Secret text, value `root` (Vault dev mode token)
4. New Item → Pipeline → "Pipeline script from SCM" → Git → your repo URL, branch `main`, script path `Jenkinsfile`.
   Tick **GitHub hook trigger for GITScm polling**. Run it once with **Build Now**.
5. Webhook: `ngrok http 8080`, then in GitHub → Settings → Webhooks → add `https://<ngrok-url>/github-webhook/`, content type `application/json`, push events.

Jenkins (Homebrew) runs as your user, so it uses your Docker Desktop and `~/.kube/config` directly.

### Kibana dashboard (5 minutes, by hand)
Kibana → Dashboards → Create → add Lens panels on the **OpsMind logs** data view (filter `action : "ask"`):
- **Questions over time**: Bar, `@timestamp` on X, Count on Y
- **Most retrieved runbooks**: Bar horizontal, Top values of `top_doc.keyword`
- **Average answer time**: Metric, Average of `latency_ms`
- **Low-confidence questions**: Table, filter `low_confidence : true`, Top values of `question.keyword`
- **Requests per pod**: Pie, Top values of `pod.keyword` (shows HPA load balancing)

---

## 3. Demo script

1. Open the app, ask "My pod keeps restarting with CrashLoopBackOff". Show the answer, sources and footer (`build vN · pod ...`).
2. **CI/CD + live update**: add a runbook in `docs/` (or change the page title), `git push`. Show Jenkins stages turning green. Refresh the app: new build number, new content, no downtime (`kubectl get pods -w` shows the rolling update).
3. **Quality gate**: break a runbook (e.g. empty `docs/oomkilled.md`), push. Jenkins fails at the Test stage and nothing is deployed. Revert.
4. **HPA**: `./scripts/load-test.sh http://localhost:8081 120` and `kubectl get hpa opsmind -w`. Pods scale from 2 up to 5.
5. **ELK**: show the Kibana dashboard: questions, top runbooks, latency, requests per pod.
6. **Vault**: `docker exec -e VAULT_ADDR=http://127.0.0.1:8200 -e VAULT_TOKEN=root vault vault kv metadata get secret/opsmind` shows the secret exists (versions, dates) without printing the key, which matters on a projector. Then `kubectl get secret opsmind-secrets` shows Ansible copied it into Kubernetes. The key is not in Git or the image.

## API

| Method | Path | Description |
|---|---|---|
| GET | `/` | Web page |
| POST | `/ask` | `{"question": "..."}` → answer, sources, mode, latency |
| GET | `/info` | Build version, pod name, runbook count |
| GET | `/health` | Liveness/readiness probe |

## Troubleshooting

The app's own runbooks cover most problems, so ask OpsMind. Quick ones:
- App not reachable on macOS minikube: use `kubectl port-forward` (NodePorts aren't reachable with the Docker driver).
- HPA shows `<unknown>`: `minikube addons enable metrics-server` and wait 1–2 minutes.
- No logs in Kibana: check `kubectl -n kube-system logs -l app=filebeat` and `docker logs logstash`; widen the time range.
- Vault restarted: dev mode forgets data, so run `./scripts/vault-put-key.sh` again.
- Jenkins `docker: command not found`: check the `PATH` line in the Jenkinsfile matches your install.
