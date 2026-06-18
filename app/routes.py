"""
URL routes for AgentMastery Hub.

Each page maps to a template. API endpoints power interactive demos.
Add new sections by: 1) create template, 2) add route here, 3) update nav.
"""

import json
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from modules.loop_simulator import simulate_loop_step
from modules.multi_agent_teaser import run_multi_agent_demo
from modules.quiz_engine import check_answer, get_quiz
from modules.rag_demo import run_rag_demo
from modules.reflection_engine import run_reflection_demo


def _load_json(filename: str) -> dict | list:
    """Load JSON data files from /data — keeps content editable without code changes."""
    data_path = Path(__file__).resolve().parent.parent / "data" / filename
    with open(data_path, encoding="utf-8") as f:
        return json.load(f)


def register_routes(app: Flask) -> None:
    """Attach all routes to the Flask app instance."""

    @app.route("/")
    def home():
        return render_template("home.html", active_page="home")

    @app.route("/loop-explorer")
    def loop_explorer():
        return render_template("loop_explorer.html", active_page="loop")

    @app.route("/reflection-demo")
    def reflection_demo():
        scenarios = _load_json("reflection_scenarios.json")
        return render_template(
            "reflection_demo.html",
            active_page="reflection",
            scenarios=scenarios,
        )

    @app.route("/business-examples")
    def business_examples():
        examples = _load_json("business_examples.json")
        return render_template(
            "business_examples.html",
            active_page="business",
            examples=examples,
        )

    @app.route("/architecture")
    def architecture():
        components = _load_json("architecture_components.json")
        return render_template(
            "architecture.html",
            active_page="architecture",
            components=components,
        )

    @app.route("/knowledge-checks")
    def knowledge_checks():
        quiz = get_quiz()
        return render_template(
            "knowledge_checks.html",
            active_page="quiz",
            quiz=quiz,
        )

    @app.route("/memory-tools")
    def memory_tools():
        """Memory types + business tools reference."""
        ref = _load_json("memory_tools.json")
        return render_template("memory_tools.html", active_page="memory", ref=ref)

    @app.route("/multi-agent")
    def multi_agent():
        """Handler + Critic + Memory Updater collaboration teaser."""
        data = _load_json("multi_agent_teaser.json")
        return render_template("multi_agent.html", active_page="multi", data=data)

    @app.route("/rag")
    def rag_intro():
        """RAG intro — retrieval-augmented generation for business knowledge."""
        data = _load_json("rag_intro.json")
        return render_template("rag_intro.html", active_page="rag", data=data)

    @app.route("/week1-summary")
    def week1_summary():
        """Week 1 key concepts recap."""
        summary = _load_json("week1_summary.json")
        return render_template("week1_summary.html", active_page="week1", summary=summary)

    @app.route("/future-modules")
    def future_modules():
        """Placeholder page for upcoming learning modules."""
        return render_template("future_modules.html", active_page="future")

    # --- API endpoints for interactive demos ---

    @app.route("/api/loop/simulate", methods=["POST"])
    def api_loop_simulate():
        """Simulate one step of the agent loop."""
        payload = request.get_json(silent=True) or {}
        step = payload.get("step", "perceive")
        context = payload.get("context", {})
        result = simulate_loop_step(step, context)
        if "error" in result:
            return jsonify(result), 400
        return jsonify(result)

    @app.route("/api/reflection/run", methods=["POST"])
    def api_reflection_run():
        """Run reflection iterations for a user-provided task."""
        payload = request.get_json(silent=True) or {}
        task = payload.get("task", "").strip()
        sector = payload.get("sector", "hospitality")
        if not task:
            return jsonify({"error": "Task description is required."}), 400
        result = run_reflection_demo(task, sector)
        return jsonify(result)

    @app.route("/api/multi-agent/run", methods=["POST"])
    def api_multi_agent_run():
        """Run Handler + Critic + Memory Updater collaboration demo."""
        payload = request.get_json(silent=True) or {}
        task = payload.get("task", "").strip()
        sector = payload.get("sector", "hospitality")
        if not task:
            return jsonify({"error": "Task description is required."}), 400
        return jsonify(run_multi_agent_demo(task, sector))

    @app.route("/api/rag/run", methods=["POST"])
    def api_rag_run():
        """Run RAG retrieve → augment → generate demo."""
        payload = request.get_json(silent=True) or {}
        query = payload.get("query", "").strip()
        sector = payload.get("sector", "hospitality")
        if not query:
            return jsonify({"error": "Query is required."}), 400
        return jsonify(run_rag_demo(query, sector))

    @app.route("/api/quiz/check", methods=["POST"])
    def api_quiz_check():
        """Validate a quiz answer and return feedback."""
        payload = request.get_json(silent=True) or {}
        question_id = payload.get("question_id")
        answer_index = payload.get("answer_index")
        if question_id is None or answer_index is None:
            return jsonify({"error": "question_id and answer_index required."}), 400
        result = check_answer(question_id, int(answer_index))
        if "error" in result:
            return jsonify(result), 404
        return jsonify(result)