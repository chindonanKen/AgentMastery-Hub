"""
Multi-Agent Teaser — Handler + Critic collaboration simulation.
"""

from __future__ import annotations

from modules.sensei import sensei_bonus, sensei_for

HANDLER_DRAFTS = {
    "hospitality": (
        "Hi! Extension for 2 nights — checking now.\n"
        "Beach bunk maybe available. Will confirm soon."
    ),
    "ecommerce": (
        "Sorry about the damage on order #4821.\n"
        "We can send a replacement. Let us know."
    ),
}

CRITIC_REVIEWS = {
    "hospitality": {
        "critique": "Missing: PMS check proof, hold duration, loyalty upsell, warm Outpost tone.",
        "revised": (
            "Hey! Hope El Nido's treating you well 🌴\n\n"
            "[pms_lookup ✓] 2 nights extension — beach bunk ₱1,200/night.\n"
            "Returning guest kayak bundle 15% off. Holding 2h — reply YES."
        ),
        "flags": ["No tool evidence", "Tone too generic", "Missing upsell"],
    },
    "ecommerce": {
        "critique": "Missing: empathy, 48h SLA, instant replace policy, goodwill credit.",
        "revised": (
            "I'm really sorry the jacket arrived damaged — that's frustrating.\n\n"
            "[order_db ✓] Replacement authorized, ships today (48h).\n"
            "10% credit applied. No return needed for photos sent."
        ),
        "flags": ["Weak apology", "No timeline", "Policy not cited"],
    },
}


def run_multi_agent_demo(task: str, sector: str = "hospitality") -> dict:
    """Simulate Handler drafting, Critic reviewing, Handler revising."""
    draft = HANDLER_DRAFTS.get(sector, HANDLER_DRAFTS["hospitality"])
    review = CRITIC_REVIEWS.get(sector, CRITIC_REVIEWS["hospitality"])

    steps = [
        {
            "agent": "handler",
            "agent_name": "Handler Agent",
            "emoji": "📋",
            "action": "Draft initial response",
            "output": draft,
            "thinking": [
                "📋 Handler: Received task from orchestrator",
                f"🔧 Calling tools for: {task[:50]}...",
                "📤 Draft ready for Critic review",
            ],
            "sensei": sensei_for("multi_handler", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
        {
            "agent": "critic",
            "agent_name": "Critic Agent",
            "emoji": "🪞",
            "action": "Critique draft",
            "output": review["critique"],
            "flags": review["flags"],
            "thinking": [
                "🪞 Critic: Reviewing Handler output against rubric",
                "📜 Policy check · tone check · tool evidence check",
                "⚠️ Revisions required before customer sees this",
            ],
            "sensei": sensei_for("multi_critic", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
        {
            "agent": "handler",
            "agent_name": "Handler Agent",
            "emoji": "📋",
            "action": "Apply Critic feedback — final send",
            "output": review["revised"],
            "thinking": [
                "📋 Handler: Applying Critic notes",
                "🔧 Re-running tools with corrected plan",
                "✅ Approved by Critic — ready to send",
            ],
            "sensei": sensei_for("multi_final", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
    ]

    return {
        "task": task,
        "sector": sector,
        "steps": steps,
        "lesson": (
            "Handler + Critic is a minimal multi-agent pattern: specialize roles, "
            "hand off with structured critique, ship higher quality. "
            "Hostel ops might add a Reservations + Ops pair next."
        ),
        "sensei_closing": sensei_for("multi_closing", 0),
    }