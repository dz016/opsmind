"""Course knowledge gate: the 40 SPE end-term exam questions must find the facts needed to answer them.

For each question we retrieve the top 3 chunks (what the LLM would see) and check that the key fact
is in them, e.g. "etcd" for "which component stores cluster state". This checks retrieval only, so it
runs in Jenkins without an LLM key. The build fails if accuracy drops below the gate, or if OpsMind
starts answering off-topic questions instead of saying "I don't know".

Run `pytest tests/test_course_questions.py -s` to print the scorecard.
"""
from app import rag

# (exam question, any of these key facts must appear in the retrieved text)
EXAM = [
    ("Which Ansible feature provides reusable components for deploying web servers?", ["role"]),
    ("Expose a Kubernetes web application to the internet, only HTTP traffic through a domain name", ["ingress"]),
    ("Which component of the Kubernetes control plane stores cluster configuration and state?", ["etcd"]),
    ("A critical database application must retain persistent data even if Pods are deleted or rescheduled", ["statefulset", "persistent volume"]),
    ("Which command configures a deployment to run 5 replicas?", ["kubectl scale"]),
    ("Run multiple versions in dev, test and prod environments sharing the same cluster", ["namespace"]),
    ("Which statement is true about Kubernetes Resource Quotas?", ["resourcequota", "resource quota"]),
    ("Which Ansible component dynamically builds configuration files from host-specific variables?", ["jinja"]),
    ("The backend must talk to the database securely and the database must not be exposed to the internet", ["clusterip"]),
    ("Isolate a development team's workloads from production in the same cluster", ["namespace"]),
    ("Some services must be accessible externally, others internal only", ["clusterip"]),
    ("What formula does the Horizontal Pod Autoscaler use to calculate the desired number of pods from CPU?", ["desiredreplicas"]),
    ("How do you trigger an Ansible playbook after a Jenkins build?", ["ansible-playbook", "ansibleplaybook"]),
    ("What is the role of Minikube?", ["single-node", "single node"]),
    ("When would you use the Ansible with_sequence loop?", ["with_sequence"]),
    ("HPA target CPU is 60%, 12 pods are running at 90% CPU. How many pods are needed?", ["desiredreplicas"]),
    ("The Jenkins build fails when an Ansible task errors. How do you ignore errors for a specific task?", ["ignore_errors"]),
    ("Best practice: how many main application containers should run per Pod?", ["one main application container"]),
    ("A sudden spike in traffic: how do you scale frontend pods dynamically?", ["horizontal pod autoscaler", "hpa"]),
    ("How do you restart Apache only if the configuration file changes in Ansible?", ["handler"]),
    ("A Pod is not getting scheduled on any node. What is a likely reason?", ["insufficient"]),
    ("A Jenkins agent is running out of disk space after many Docker builds", ["prune"]),
    ("Which is a best practice for pods in a Kubernetes microservices architecture?", ["microservice"]),
    ("Which Kubernetes feature is responsible for automatically replacing failed Pods?", ["self-healing"]),
    ("What does the Jenkins Assign Roles feature do?", ["assign roles"]),
    ("What is the role of a Kubernetes Deployment?", ["desired state"]),
    ("What is the benefit of Ansible's agentless architecture?", ["agentless"]),
    ("What is the primary purpose of a ConfigMap?", ["configmap"]),
    ("What is the BusyBox container image used for in Pods?", ["busybox"]),
    ("What is the purpose of managing and assigning roles to users in Jenkins?", ["role"]),
    ("What is the default Kubernetes service type for internal communication?", ["clusterip"]),
    ("How are Docker and containerd related?", ["containerd"]),
    ("What is the role of a sidecar container in a Pod?", ["sidecar"]),
    ("A Pod has a CPU request of 500m and is consuming 175m. What percentage is used?", ["500m"]),
    ("1 CPU equals how many millicores?", ["1000"]),
    ("What is the role of an init container?", ["init container"]),
    ("Which interface does the kubelet use to talk to containerd or CRI-O?", ["container runtime interface"]),
    ("How do you prevent a Pod from consuming excessive CPU and memory?", ["limits"]),
    ("Which Kubernetes resource enforces resource limits on namespaces?", ["resourcequota", "resource quota"]),
    ("How do CPU requests and limits affect scheduling and runtime?", ["scheduler", "scheduling"]),
]

OFF_TOPIC = [
    "best pizza recipe with mozzarella", "what is the capital of France", "who won the football world cup",
    "how do I bake sourdough bread", "recommend a good movie for tonight", "tell me a joke about cats",
    "how to learn guitar chords fast", "explain photosynthesis in plants", "history of the roman empire",
    "how to train a puppy", "write a poem about the sea", "plan a trip to goa",
]

EXAM_GATE = 0.90        # at least 36/40 exam questions must retrieve the right fact
REFUSAL_GATE = 0.90     # at least 90% of off-topic questions must get "I don't know"


def _answerable(question: str, facts: list[str]) -> bool:
    hits = rag.retrieve(question)
    if not hits or hits[0]["score"] < rag.MIN_SCORE or rag.coverage(question) < rag.MIN_COVERAGE:
        return False
    text = " ".join(h["text"].lower() for h in hits)
    return any(fact in text for fact in facts)


def test_exam_questions_retrieve_the_right_facts():
    misses = [q for q, facts in EXAM if not _answerable(q, facts)]
    accuracy = 1 - len(misses) / len(EXAM)
    print(f"\nExam retrieval accuracy: {len(EXAM) - len(misses)}/{len(EXAM)} ({accuracy:.0%})")
    for q in misses:
        print(f"  MISS: {q}")
    assert accuracy >= EXAM_GATE, f"only {accuracy:.0%} of exam questions answerable; misses: {misses}"


def test_off_topic_questions_get_i_dont_know():
    answered = [q for q in OFF_TOPIC if rag.answer(q)["mode"] != "no_match"]
    refused = 1 - len(answered) / len(OFF_TOPIC)
    print(f"\nOff-topic refusal rate: {refused:.0%}")
    assert refused >= REFUSAL_GATE, f"answered off-topic questions: {answered}"


def test_course_material_is_indexed():
    docs = {c["doc"] for c in rag.get_index()["chunks"]}
    assert any(d.startswith("course/") for d in docs), "run scripts/import_course.py to add the slides"
    assert any(d.startswith("concepts/") for d in docs)
