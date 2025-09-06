# Autonomous Agile Orchestration (AAO)

An end-to-end **AI pipeline** that automates Scrum Master tasks and reimagines Agile as a **self-orchestrating** system.

## ✨ What you get
- FastAPI app with HTML dashboard (no external keys required for demo).
- Offline demo with realistic sample data (commits, issues, chats, PRs).
- Pluggable connectors for Jira, GitHub, Slack (keys via `.env`).
- AI-ish heuristics & rules for: standup summaries, bottleneck detection, backlog prioritization, velocity forecasts.
- Multi-agent façade (PO, Dev, QA, ScrumMaster agents) coordinating plans and nudges.
- Task scheduler to run periodic workflows.
- Tests and simple CI-like scripts.

## 🧪 Quick demo (no API keys needed)
```bash
# 1) Create env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2) Run offline demo (generates an HTML report)
python src/aao/demo/run_demo.py

# 3) Launch the web app
uvicorn aao.main:app --app-dir src --reload
# Open http://127.0.0.1:8000
```

## 🔑 Real integrations (optional)
Copy `.env.example` to `.env` and fill values:
- `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`
- `GITHUB_TOKEN`
- `SLACK_BOT_TOKEN`
- `OPENAI_API_KEY` (optional; only used for LLM-powered summaries if present)

> The demo works **without** any keys. With keys set, the app will attempt to fetch live data where possible. Jira/GitHub/Slack connectors are implemented as stubs plus clear TODOs so you can quickly wire real APIs.

## 🧱 Project structure
```
aao/
  ├── src/
  │   └── aao/
  │       ├── main.py             # FastAPI app + routes + HTML UI
  │       ├── config.py           # Env & settings
  │       ├── orchestrator/       # Core "AI" logic
  │       ├── integrations/       # Adapters for Jira/GitHub/Slack (+ mocks)
  │       ├── ui/                 # Jinja templates + CSS
  │       ├── data/sample/        # Demo data
  │       ├── demo/run_demo.py    # Offline showcase
  │       ├── tasks/              # Schedulers for periodic jobs
  │       └── storage/            # Simple in-memory/JSON stores
  ├── tests/                      # Unit tests
  ├── scripts/                    # Utilities
  ├── requirements.txt
  ├── .env.example
  └── docker-compose.yml          # Optional container run
```

## 🚀 What it does
- **Standup automation**: Synthesizes "yesterday/today/blockers" from commits/issues/chats.
- **Retros & health**: Sentiment-ish heuristics on chats, trend detection, improvement suggestions.
- **Planning & prioritization**: Multi-criteria scoring (Value, Risk, Dependencies, Effort) + capacity-aware planning.
- **Metrics**: Velocity estimate, burndown projection, cycle-time flags, WIP limit guidance.
- **Nudges**: Workload imbalance, stale PRs, blockers alerts (Slack stub).

## 🧭 Roadmap (you can extend here)
- Plug real Jira/GitHub/Slack APIs in `integrations/*_client.py` (search for TODOs).
- Swap heuristics in `orchestrator/nlp.py`, `planner.py`, `optimizer.py` with your ML/LLM of choice.
- Add persistence (Postgres) and queues (Redis) behind `storage/repo.py` and `tasks/worker.py`.
- Add auth and multi-project tenancy.

---

**License:** MIT
