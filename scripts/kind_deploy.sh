#!/usr/bin/env bash
# Build the API image and run it on a local Kubernetes cluster (kind). You can run it again any time.
# Run:    bash scripts/kind_deploy.sh        (version v1)
#         bash scripts/kind_deploy.sh v2     (build again as v2 and roll it out)
# Remove: kind delete cluster --name games
set -euo pipefail
cd "$(dirname "$0")/.."

version="${1:-v1}"
K="kubectl --context kind-games"

for tool in docker kind kubectl; do
  command -v "$tool" > /dev/null || { echo "$tool is not installed. See docs/1-7_kubernetes.md"; exit 1; }
done
docker info > /dev/null 2>&1 || { echo "Docker is not running. Start Docker Desktop first."; exit 1; }
test -f artifacts/recommendations.jsonl || { echo "artifacts/recommendations.jsonl is missing. Run: python scripts/make_sample_recommendations.py"; exit 1; }
if grep -q "# TODO 1-7" deploy/kubernetes/app.yaml; then echo "deploy/kubernetes/app.yaml still has TODO comments."; exit 1; fi

docker build -f deploy/Dockerfile -t "game-recs:$version" .
kind get clusters 2> /dev/null | grep -qx games || kind create cluster --config deploy/kubernetes/kind.yaml --wait 120s
kind load docker-image "game-recs:$version" --name games

# The file says v1. For another version we replace that word before we send it to the cluster.
sed "s|image: game-recs:.*|image: game-recs:$version|" deploy/kubernetes/app.yaml | $K apply -f -
$K rollout status deployment/api --timeout=120s
$K get pods -l app=api
curl -fsS --retry 10 --retry-delay 1 --retry-all-errors http://127.0.0.1:8080/health
echo
