"""Retrieval quality gate: known questions must find the right runbook in the top 3.

If someone edits the runbooks or the search code and quality drops, this test fails
and Jenkins stops the deploy.
"""
import pytest

from app import rag

GOLDEN = [
    ("container keeps restarting and never becomes ready", "crashloopbackoff.md"),
    ("kubernetes can't pull my image from docker hub", "imagepullbackoff.md"),
    ("pod killed with exit code 137 out of memory", "oomkilled.md"),
    ("pod stuck pending insufficient cpu", "pod-pending.md"),
    ("connection refused when opening my service, no endpoints", "service-not-reachable.md"),
    ("autoscaler shows unknown targets and won't add pods", "hpa-not-scaling.md"),
    ("new release broke the app, how do I roll back", "rollout-stuck.md"),
    ("ansible playbook fails permission denied publickey", "ansible-unreachable.md"),
    ("jenkins does not start a build when I push to github", "jenkins-webhook.md"),
    ("docker build says no space left on device", "docker-build-failures.md"),
    ("pods evicted because the node is out of disk", "node-disk-pressure.md"),
    ("kibana discover shows no documents", "kibana-no-logs.md"),
    ("vault returns 403 when reading my secret", "vault-secrets.md"),
    ("pod cannot resolve service name, DNS lookup fails inside the cluster", "dns-not-resolving.md"),
    ("browser says certificate has expired, https not working", "expired-tls-certificate.md"),
    ("toomanyrequests you have reached your pull rate limit docker hub", "docker-hub-rate-limit.md"),
]


@pytest.mark.parametrize("question,expected_doc", GOLDEN)
def test_expected_runbook_in_top3(question, expected_doc):
    docs = [hit["doc"] for hit in rag.retrieve(question, k=3)]
    assert expected_doc in docs, f"{question!r} -> {docs}"


def test_top1_accuracy_at_least_80_percent():
    correct = sum(rag.retrieve(q, k=1)[0]["doc"] == doc for q, doc in GOLDEN)
    assert correct / len(GOLDEN) >= 0.8
