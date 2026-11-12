# Epic 01 · Service images

Feature: `ci-release-compose` · Status: see `state.json`

## Goal

Every deployable of Titration (titration, ingest, web, assistant, mcp) has a Dockerfile inside its workspace that builds from the repository root into a pinned, non-root container image named `titration/<service>:<version>`, and the decisions behind this feature are recorded in a new ADR with the repo texts that said "CI arrives later" updated. After this epic a person with Docker can build any of the five images and see it answer its health endpoint, without Aspire, Node, .NET or Python installed on their machine.

## Why this is one testable unit

The entry point is `docker build` from the root and `docker run`; the observable output is the health endpoint of each container (`GET /health`, or `GET /` for the web) and the labels `docker inspect` prints. No other service, database or network is needed: titration and ingest answer their health while their database is unavailable, the web answers its static pages while its upstreams are absent.

## Start

Docker with Linux containers (Docker Desktop on Windows is fine). From the worktree root:

```sh
docker version --format '{{.Server.Os}}'
```

Ready when: it prints `linux`.

## Scenarios

### S1 · The decision is written down

- Given: the worktree checked out
- When: the person opens `docs/decisions/0023-ci-release-and-compose-stack.md` and `docs/decisions/README.md`
- Then: the ADR exists with Context, Decision and Consequences, says Aspire stays the local path and Compose is the deployment artifact, and the index has its row; `AGENTS.md`, `README.md` and `.agents/skills/pre-push/SKILL.md` no longer say that CI arrives later or does not exist

### S2 · titration image

- Given: `docker build -f services/titration/Dockerfile -t titration/titration:dev .` finished
- When: `docker run --rm -d -p 5162:5162 --name t-titration titration/titration:dev` and `curl -s http://localhost:5162/health`
- Then: HTTP 200 with `"service":"titration"` and `"database":"unavailable"`; `docker run --rm --entrypoint docker titration/titration:dev --version` prints `Docker version`

### S3 · ingest image

- Given: `docker build -f services/ingest/Dockerfile -t titration/ingest:dev .` finished
- When: `docker run --rm -d -p 5163:5163 --name t-ingest titration/ingest:dev` and `curl -s http://localhost:5163/health`
- Then: a JSON body with `"service":"ingest"` and a `database` field

### S4 · web image

- Given: `docker build -f apps/web/Dockerfile -t titration/web:dev .` finished
- When: `docker run --rm -d -p 8088:80 --name t-web titration/web:dev`, then `curl -si http://localhost:8088/`, `curl -si http://localhost:8088/analyses`, `curl -si http://localhost:8088/api/titration/internal/x`
- Then: `/` and `/analyses` answer 200 with `text/html`; `/api/titration/internal/x` answers 404; `/health` answers 200

### S5 · assistant and mcp images

- Given: both images built
- When: each is run with its port published and `GET /health` is sent
- Then: assistant answers JSON with `model`, `tools` and `database` fields; mcp answers 200

### S6 · Every image is non-root and labelled

- Given: the five images built with `--build-arg VERSION=0.0.0-test --build-arg REVISION=abc1234`
- When: `docker inspect --format '{{.Config.User}} {{index .Config.Labels "org.opencontainers.image.version"}}' <image>`
- Then: a non-empty user that is not `root` or `0`, and the version `0.0.0-test`, for all five

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr-and-repo-texts` | S | none | ADR 0023, index row, "CI arrives later" texts updated |
| `02-titration-image` | M | 01 | `services/titration/Dockerfile` with the Docker CLI inside |
| `03-ingest-image` | S | 02 | `services/ingest/Dockerfile`, same pattern |
| `04-web-image` | M | 01 | `apps/web/Dockerfile`: build stage plus Caddy serving and routing |
| `05-assistant-and-mcp-images` | M | 01 | `services/assistant/Dockerfile` and `services/mcp/Dockerfile` |
