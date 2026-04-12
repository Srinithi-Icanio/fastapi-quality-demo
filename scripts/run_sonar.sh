#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(git rev-parse --show-toplevel)"
SONAR_TOKEN="${SONAR_TOKEN:-}"
SONAR_PROJECT_KEY="fastapi-quality-demo"

echo "🔍 Running SonarQube scan..."

if [ -z "$SONAR_TOKEN" ]; then
  echo "❌ SONAR_TOKEN not set"
  echo "   Run: export SONAR_TOKEN=your_token_here"
  exit 1
fi

docker run --rm \
  --network host \
  -v "${PROJECT_ROOT}:/usr/src" \
  sonarsource/sonar-scanner-cli:5 \
  sonar-scanner \
    -Dsonar.projectKey=${SONAR_PROJECT_KEY} \
    -Dsonar.sources=/usr/src/app \
    -Dsonar.host.url=http://localhost:9000 \
    -Dsonar.token=${SONAR_TOKEN} \
    -Dsonar.exclusions="**/__pycache__/**,**/.venv/**"

echo ""
echo "✅ Scan complete"
echo "🔗 Results: http://localhost:9000/dashboard?id=${SONAR_PROJECT_KEY}"
