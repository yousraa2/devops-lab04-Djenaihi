# Task Manager — DevOps TP04 starter

University of Blida 1 · S7 / S9 · 2026–2027

The web application, API, tests and GitHub Actions CI/source-delivery workflow are provided. **Do not write a new application or CI workflow.** The lab starts at Docker. The provided pipeline tests SQLite and PostgreSQL and uploads the tested source ZIP; it does not deploy containers. Use the free GitHub public repository option with synthetic data only. Do not commit real secrets.

## Quick start (Python 3.12)

From the project root, `python3 app.py`, then open http://localhost:8000. SQLite is used automatically for this smoke test. Stop it before running Docker. To use PostgreSQL, install `python3 -m pip install -r requirements.txt` in a virtual environment and set `DATABASE_URL` to a reachable PostgreSQL database before launching. PostgreSQL is mandatory for Compose and Kubernetes; SQLite is only for the quick local smoke test and CI.

Tests: `python3 -m unittest discover -s tests -v` (no external packages needed in SQLite mode).

## Contract

- Port 8000; environment `APP_VERSION` (default 1.0), `DATABASE_URL` (PostgreSQL URL), `PORT` (optional).
- `/` web interface; `/api/info` returns version and instance hostname; `/health` liveness; `/ready` database readiness; `/metrics` Prometheus counters.
- `GET /api/tasks`, `POST /api/tasks` with JSON `{"title":"Example"}`, `PATCH /api/tasks/<id>` completes a task, `DELETE /api/tasks/<id>` deletes a task.
- `task_manager_requests_total` and `task_manager_operations_total{operation="created|completed|deleted"}` are per-process counters. They reset when an instance restarts. Use Prometheus aggregation across Pods.
- Initial schema is created at process start. Bring up PostgreSQL first and wait for readiness before launching application replicas. The same database must be shared by all replicas. Use dummy data only; the app has no authentication and is for local educational use, not production.

## Provided vs. student work

Provided: application, UI, automated tests, CI/source delivery, dependencies, README, .gitignore. Student creates Dockerfile, .dockerignore, compose.yaml, Kubernetes manifests and adapts the provided monitoring configuration. Do not add passwords or Kubernetes credentials to Git. Use the lab handout for experiments and submission.

## Import into your GitHub repository

Create an empty public repository (without README or .gitignore) in your own account. From the extracted project root, run the commands below, replacing YOUR_USER with your GitHub username. If you have an existing repository, choose a new empty one to avoid conflicts. Use your usual GitHub authentication method; never place tokens in these files.

```bash
git init -b main
git add .
git commit -m "Import provided TP04 starter"
git remote add origin https://github.com/YOUR_USER/devops-lab04-Lastname.git
git push -u origin main
```

Open the Actions tab and inspect the provided run. The workflow runs automatically on push. If Git requests an author identity, configure your own name and GitHub email before committing.

Monitoring starter: use the default namespace. Check the Pod label, port and metrics path in monitoring/monitoring.yaml. The Services are prometheus and grafana. Use local port-forwarding only. Grafana uses its standard local first-login flow.
Declare containerPort: 8000 on the application container for the supplied Pod discovery filter.
