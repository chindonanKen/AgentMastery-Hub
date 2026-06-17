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

Open **http://127.0.0.1:5000** in your browser.

## Interactive features

| Section | What to try |
|---------|-------------|
| **Reflection Demo** | Enter a task → watch Marco/Nina/Dex *think*, self-critique (with humor), and improve over 3 loops |
| **Loop Explorer** | Use **Guided Mode** for step-by-step Perceive→Improve, or add a custom scenario |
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
│   └── quiz_engine.py
├── templates/             # HTML pages (Jinja2)
├── static/
│   ├── css/main.css
│   └── js/                # Page-specific interactivity
└── data/                  # JSON content (easy to edit)
    ├── business_examples.json
    ├── quiz_questions.json
    ├── reflection_scenarios.json
    └── architecture_components.json
```

## Sections

| Page | Route | Description |
|------|-------|-------------|
| Home | `/` | Agent vs chatbot basics with visuals |
| Loop Explorer | `/loop-explorer` | Clickable Perceive → Plan → Act → Reflect → Improve |
| Reflection Demo | `/reflection-demo` | Live simulator with 3 critique iterations |
| Business Examples | `/business-examples` | Hostel, e-commerce, online biz workflows |
| Architecture | `/architecture` | Memory, tools, multi-agent, resilience |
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