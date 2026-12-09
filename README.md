# Centralized Observability & Proactive Self-Healing

> **Case Study:** [https://irongatelab.com/blog/centralized-observability-vector-grafana-loki/](https://irongatelab.com/blog/centralized-observability-vector-grafana-loki/)  
> **Author:** Michael Samuelson ([linkedin.com/in/mikeyitguy](https://www.linkedin.com/in/mikeyitguy/))

Vector VRL Normalization -> Grafana Loki + Dry-Run Watchdogs

![Architecture Diagram](docs/architecture.png)

## Repository Layout
- `src/watchdog.py` — Core sanitized reference implementation
- `docs/architecture.png` — High-level architecture diagram
- `tests/` — Unit tests executed in GitHub Actions CI
- `.github/workflows/ci.yml` — Automated verification pipeline

## Run Tests
```bash
python -m unittest discover -s tests -v
```
