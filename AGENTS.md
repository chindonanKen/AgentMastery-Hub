# AgentMastery Hub — project rules for Grok

Interactive Flask learning dashboard for agentic AI (hospitality, e-commerce, online business).

## Run locally

```bash
cd AgentMastery-Hub
source venv/bin/activate
pip install -r requirements.txt   # first time only
python app.py
```

- Default URL: **http://127.0.0.1:5001** (port 5000 often taken by macOS AirPlay)
- Override port: `PORT=5002 python app.py`

## Architecture — keep modular

| Layer | Location | Rule |
|-------|----------|------|
| Demo logic | `/modules/*.py` | One module per feature (loop, reflection, RAG, quiz, sensei) |
| Content | `/data/*.json` | Editable copy — prefer JSON over hardcoding in Python |
| Pages | `/templates/*.html` | Extend `base.html`; add nav link in `nav_items` |
| Interactivity | `/static/js/*.js` | Page-specific JS; shared helpers in `main.js` |
| Routes | `/app/routes.py` | Register page + API endpoints here |

**Adding a section:** data → module → template → route → nav → JS (if interactive).

## Stack

- Python 3 + Flask (no build step)
- Tailwind CSS via CDN
- Vanilla JS (no React/Vue)
- Dark/light theme via `theme.js` + `localStorage`

## Code style

- Match existing patterns in neighboring files
- Small, focused diffs — no drive-by refactors
- Escape user content in JS (`escapeHtml`) — XSS-safe
- API errors: return proper HTTP codes (400, 404) with `{"error": "..."}`
- Agent Sensei: light humor via `modules/sensei.py` — keep it witty, not verbose

## Mock tools

Demos use **simulated** tool calls (PMS, CRM, order DB) — no real API keys or external services. Show the agent pattern: plan → tool call → result → action.

## Sectors & personas

- **Hospitality** — Marco 🏝️ (Outpost-style hostels)
- **E-commerce** — Nina 🛒
- **Online business / SaaS** — Dex 💻

Use these consistently in scenarios, copy, and demos.

## Do not add

- Grok Hub / 12-week journal / tunnel-sharing UI (user reverted this)
- Heavy frameworks, npm build pipelines, or databases
- Real third-party API integrations without explicit request

## Git

- Commit messages: complete sentences, describe what and why
- Repo name on GitHub: **AgentMastery-Hub**

## Key routes

| Page | Route |
|------|-------|
| Home | `/` |
| Week 1 Summary | `/week1-summary` |
| Loop Explorer | `/loop-explorer` |
| Reflection Demo | `/reflection-demo` |
| Memory & Tools | `/memory-tools` |
| RAG Intro | `/rag` |
| Multi-Agent Teaser | `/multi-agent` |
| Knowledge Checks | `/knowledge-checks` |