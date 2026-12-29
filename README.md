# brightbox-support-agent

An AI support agent for **Brightbox Pantry** (a fictional subscription retailer).
It handles order-status and refund tickets in Zendesk, takes actions in Salesforce,
asks humans in Slack when it should, and goes live in stages behind evaluation gates.

> Learning project. All customers, orders and tickets are synthetic or from public datasets.

## Quick start

```bash
uv sync                      # create .venv and install everything
uv run pre-commit install    # run checks on every commit
docker compose up -d db      # local Postgres
make check                   # lint + types + tests
```

## Layout

| Folder | What lives there |
|---|---|
| `src/brightbox/` | the application code |
| `tests/` | unit, contract and integration tests |
| `docs/adr/` | architecture decision records |
| `data/` | golden datasets and seed data (`data/raw/` is not committed) |
