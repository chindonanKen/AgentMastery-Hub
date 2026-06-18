# AgentMastery Hub

Interactive web dashboard for learning **agentic AI** — focused on hospitality (hostels), e-commerce, and online businesses.

## Quick Start

```bash
# 1. Clone or navigate to the project
cd AgentMastery-Hub

# 2. Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run locally
python app.py
```

Open **http://127.0.0.1:5001** in your browser (port 5000 is often taken by macOS AirPlay).

## Interactive features

| Section | What to try |
|---------|-------------|
| **Reflection Demo** | Visible **STM/LTM** memory — reflections stored as playbooks, reused with less prompting + witty Agent Sensei |
| **Loop Explorer** | **Tool calls** per step (PMS, CRM, inventory API) + memory reads/writes + Agent Sensei |
| **Memory & Tools** | Reference cards for memory types and sector-specific tools |
| **Multi-Agent Teaser** | Handler + Critic + Memory Updater — quality out, lessons into LTM |
| **Week 1 Summary** | Key takeaways checklist + quick links to all demos |
| **RAG Intro** | Week 2 kickoff — retrieve business docs before generating answers |
| **Knowledge Checks** | 8 instant-feedback quizzes with sector tags (hostel, e-commerce, SaaS) |

**Agent personalities:** Marco 🏝️ (Outpost-style hostels), Nina 🛒 (e-commerce support), Dex 💻 (SaaS onboarding).

## Project Structure

```
AgentMastery-Hub/
├── app.py                 # Entry point — run this
├── requirements.txt
├── app/                   # Flask backend
│   ├── __init__.py        # App factory (create_app)
│   ├── config.py          # Settings & paths
│   └── routes.py          # Pages + API endpoints
├── modules/               # Interactive demo engines
│   ├── loop_simulator.py
│   ├── reflection_engine.py
│   ├── memory_tools.py
│   ├── sensei.py
│   ├── multi_agent_teaser.py
│   ├── rag_demo.py
│   └── quiz_engine.py
├── templates/             # HTML pages (Jinja2)
├── static/
│   ├── css/main.css
│   └── js/                # Page-specific interactivity
└── data/                  # JSON content (easy to edit)
    ├── business_examples.json
    ├── quiz_questions.json
    ├── reflection_scenarios.json
    ├── architecture_components.json
    ├── memory_tools.json
    ├── week1_summary.json
    ├── multi_agent_teaser.json
    └── rag_intro.json
```

## Sections

| Page | Route | Description |
|------|-------|-------------|
| Home | `/` | Agent vs chatbot basics with visuals |
| Loop Explorer | `/loop-explorer` | Tool calls + memory per step, Guided Mode |
| Reflection Demo | `/reflection-demo` | STM/LTM simulation, playbook encoding |
| Business Examples | `/business-examples` | Hostel, e-commerce, online biz workflows |
| Architecture | `/architecture` | Memory, tools, multi-agent, resilience |
| Memory & Tools | `/memory-tools` | Memory types + CRM/inventory API reference |
| Multi-Agent Teaser | `/multi-agent` | Handler + Critic + Memory Updater demo |
| RAG Intro | `/rag` | Retrieval-augmented generation for business knowledge |
| Week 1 Summary | `/week1-summary` | Week 1 recap with takeaways checklist |
| Knowledge Checks | `/knowledge-checks` | Interactive quizzes with feedback |
| Future Modules | `/future-modules` | Placeholder roadmap |

## Adding a New Section

1. **Data** (optional): add `/data/your_topic.json`
2. **Logic**: add `/modules/your_module.py`
3. **Template**: add `/templates/your_page.html` (extend `base.html`)
4. **Route**: register in `/app/routes.py`
5. **Nav**: add link in `/templates/base.html` → `nav_items`
6. **JS** (if interactive): add `/static/js/your_page.js`

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/loop/simulate` | POST | Simulate one agent loop step |
| `/api/reflection/run` | POST | Run reflection iterations |
| `/api/multi-agent/run` | POST | Run Handler + Critic + Memory Updater demo |
| `/api/rag/run` | POST | Run RAG retrieve → augment → generate demo |
| `/api/quiz/check` | POST | Validate quiz answer |

## Tech Stack

- **Backend**: Python 3 + Flask
- **Frontend**: HTML, vanilla JS, Tailwind CSS (CDN)
- **Theme**: Dark/light mode via `localStorage`

## GitHub

Repository name: **AgentMastery Hub**

```bash
git init
git add .
git commit -m "Initial commit: AgentMastery Hub dashboard"
# Create repo on GitHub named "AgentMastery Hub", then:
git remote add origin https://github.com/YOUR_USER/AgentMastery-Hub.git
git push -u origin main
```

## License

MIT — use freely for learning and extension.