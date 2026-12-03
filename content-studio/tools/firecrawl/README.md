# Self-hosted Firecrawl (local scraper for the research step)

- Source: https://github.com/firecrawl/firecrawl, tag **v2.11.890** (commit 30af12c, 1 Dec 2026). License **AGPL-3.0**: fine for internal use; if you modify it *and* offer it as a service to others, you must publish your changes.
- Runs prebuilt images pinned by digest (API, Playwright, NuQ Postgres, Redis, RabbitMQ). No cloud account, no API key, no charges. FoundationDB queue backend omitted (optional).
- `compose.yaml` uses host networking and the sandbox proxy (`PROXY_SERVER`, CA at `ca.crt`) because cloud-session containers can only reach the internet through that proxy. On a normal machine, use upstream `docker-compose.yaml` instead.
- Start: `./start.sh` · Stop: `docker compose down` · Scrape: `curl -X POST http://127.0.0.1:3002/v2/scrape -H 'Content-Type: application/json' -d '{"url":"https://creativecut.in","formats":["markdown"]}'`
- The API is unauthenticated: keep it on 127.0.0.1. It does not get past login walls or 403 blocks, and the studio does not use it to bypass them.
