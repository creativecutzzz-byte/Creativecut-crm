#!/usr/bin/env bash
# Start self-hosted Firecrawl v2.11.890 (AGPL-3.0, github.com/firecrawl/firecrawl) on http://127.0.0.1:3002.
# Free, local, no API key. Images pinned by digest in compose.yaml.
set -euo pipefail
cd "$(dirname "$0")"
docker ps >/dev/null 2>&1 || { (dockerd >/tmp/dockerd.log 2>&1 &); for i in $(seq 30); do docker ps >/dev/null 2>&1 && break; sleep 1; done; }
[ -f ca.crt ] || cp /root/.ccr/ca-bundle.crt ca.crt   # sandbox proxy CA; harmless to omit elsewhere
docker compose up -d --wait
for i in $(seq 60); do curl -s -o /dev/null http://127.0.0.1:3002/ && break; sleep 2; done
echo "Firecrawl ready: POST http://127.0.0.1:3002/v2/scrape  {\"url\":\"...\",\"formats\":[\"markdown\"]}"
