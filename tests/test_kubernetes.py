from pathlib import Path

import pytest
import yaml

FILE = Path(__file__).parents[1] / "deploy/kubernetes/app.yaml"
MIB = {"Mi": 1, "Gi": 1024, "M": 1e6 / 2**20, "G": 1e9 / 2**20}


@pytest.fixture
def parts():
    deployment, service = yaml.safe_load_all(FILE.read_text(encoding="utf-8"))
    return deployment["spec"], service["spec"]


@pytest.fixture
def container(parts):
    return parts[0]["template"]["spec"]["containers"][0]


def mebibytes(text: str) -> float:
    unit = text.lstrip("0123456789.")
    assert unit in MIB, f"write memory such as 128Mi, not {text}"
    return float(text.removesuffix(unit)) * MIB[unit]


def test_two_copies_run(parts):
    assert parts[0].get("replicas") == 2


def test_an_update_never_goes_below_two_copies(parts):
    rolling = parts[0].get("strategy", {}).get("rollingUpdate", {})
    assert rolling.get("maxUnavailable") == 0
    assert rolling.get("maxSurge", 0) in (1, 2, "50%", "100%"), "with no unavailable pod, an extra one must be allowed"


@pytest.mark.parametrize("name", ["readinessProbe", "livenessProbe"])
def test_probe_asks_the_health_address(container, name):
    get = container.get(name, {}).get("httpGet", {})
    assert get.get("path") == "/health"
    assert get.get("port") == 8080


def test_a_slow_pod_stops_getting_requests_before_it_is_restarted(container):
    def patience(name):
        probe = container.get(name, {})
        return probe.get("initialDelaySeconds", 0) + probe.get("periodSeconds", 10) * probe.get("failureThreshold", 3)

    assert patience("readinessProbe") < patience("livenessProbe")


def test_resources_are_reserved_and_memory_is_limited(container):
    resources = container.get("resources", {})
    requests, limits = resources.get("requests", {}), resources.get("limits", {})
    assert "cpu" in requests
    assert mebibytes(requests["memory"]) <= mebibytes(limits["memory"]) <= 1024


def test_service_sends_requests_to_the_api_pods(parts):
    deployment, service = parts
    labels = deployment["template"]["metadata"]["labels"]
    assert service.get("selector"), "the Service has no selector"
    assert service["selector"].items() <= labels.items()
    port = service["ports"][0]
    assert port.get("targetPort", port["port"]) == 8080
    assert port["nodePort"] == 30080, "kind.yaml connects your computer to node port 30080"
