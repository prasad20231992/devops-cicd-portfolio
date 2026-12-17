# 02 – Docker: build, scan, smoke-test, publish

**Workflow file:** [`.github/workflows/02-docker-deploy.yml`](../.github/workflows/02-docker-deploy.yml)

## What problem this solves
"It works on my machine" goes away when the app ships as a container image.
This pipeline makes sure every image is tested, scanned for known vulnerabilities,
and actually starts up before it is published.

## Pipeline stages
| Stage | Tool | Fails the build when… |
|---|---|---|
| Build | `docker build` (multi-stage) | unit tests fail inside the test stage |
| Scan | Trivy | a HIGH/CRITICAL CVE with an available fix is found |
| Smoke test | `docker run` + `curl /health` | the container does not become healthy in 30 s |
| Publish | GitHub Container Registry (GHCR) | only runs on `main`, never on pull requests |

## Good practices shown
- **Multi-stage Dockerfile**: test tools are not in the final image (smaller, safer).
- **Non-root user** inside the container.
- **OS packages patched at build time** (`apt-get upgrade`). The very first pipeline run failed because Trivy found fixable HIGH OpenSSL CVEs in the base image: the gate did its job, and the fix was one line.
- **HEALTHCHECK** so Docker/Kubernetes can tell if the app is alive.
- **Image tagged with the commit SHA** so every deployment is traceable and easy to roll back.
- **`GITHUB_TOKEN`** for registry login – no long-lived passwords stored.

## Run it locally (needs Docker)
```bash
docker build -t sla-api 02-docker-deploy
docker run -p 8000:8000 sla-api
curl http://localhost:8000/sla?priority=P1&minutes=50
```

## Interview questions this prepares you for
1. Why use a multi-stage build?
2. Why tag images with the commit SHA instead of only `latest`?
3. How do you roll back a bad release? (Redeploy the previous SHA tag.)
4. What is image scanning and where does it fit in the pipeline? ("Shift left".)
5. How do you keep secrets out of images and pipelines?
