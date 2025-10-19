# Ads AI Dashboard

Ads AI Dashboard is a full-stack scaffold for experimenting with advertising analytics, connectors, and AI-powered workflows. The repository is organized as a mono-repo to keep backend services, data pipelines, infrastructure, and the frontend dashboard in sync.

## Structure

- `apps/` – application services, including the FastAPI backend, analytics agent, and Next.js dashboard.
- `connectors/` – integrations for external ad platforms such as Meta and Google Ads.
- `data/` – dbt project and analytics models.
- `infra/` – infrastructure-as-code assets such as docker-compose templates.
- `ops/` – operational tooling like Airflow DAGs and automation scripts.

## Getting Started

Each directory has a README outlining how to extend the scaffold. Use the provided docker-compose files as starting points for local orchestration, and expand services as business needs evolve.
