"""
Agent Loop Explorer — simulation logic.

Models the core agentic loop:
  Perceive → Plan → Act → Reflect → Improve (Memory Update)

Each step returns narrative output + state updates for the UI.
"""

from __future__ import annotations

# Ordered loop steps — used by frontend to highlight progression
LOOP_STEPS = ["perceive", "plan", "act", "reflect", "improve"]

# Sample business context per sector (hostel, e-commerce, online biz)
SECTOR_CONTEXT = {
    "hospitality": {
        "entity": "Outpost Hostel (El Nido, Philippines)",
        "trigger": "Guest WhatsApp: 'Can I extend my stay 2 nights?'",
        "tools": ["PMS lookup", "availability API", "pricing engine"],
    },
    "ecommerce": {
        "entity": "NordicGear Webshop",
        "trigger": "Support ticket: 'Order #4821 arrived damaged'",
        "tools": ["order DB", "returns portal", "inventory sync"],
    },
    "online": {
        "entity": "SaaS onboarding funnel",
        "trigger": "User stuck on step 3 of signup for 8 minutes",
        "tools": ["analytics", "email API", "help docs search"],
    },
}


def simulate_loop_step(step: str, context: dict | None = None) -> dict:
    """
    Simulate a single loop step.

    Args:
        step: One of perceive, plan, act, reflect, improve
        context: Optional dict with sector, prior_outputs, etc.

    Returns:
        dict with step, title, narrative, insights, next_step, state
    """
    context = context or {}
    sector = context.get("sector", "hospitality")
    sector_data = SECTOR_CONTEXT.get(sector, SECTOR_CONTEXT["hospitality"])
    step = step.lower().strip()

    if step not in LOOP_STEPS:
        return {
            "error": f"Unknown step '{step}'. Valid: {LOOP_STEPS}",
            "valid_steps": LOOP_STEPS,
        }

    narratives = _build_narratives(sector_data)
    idx = LOOP_STEPS.index(step)
    next_step = LOOP_STEPS[(idx + 1) % len(LOOP_STEPS)]

    return {
        "step": step,
        "title": narratives[step]["title"],
        "narrative": narratives[step]["narrative"],
        "insights": narratives[step]["insights"],
        "tools_used": narratives[step].get("tools_used", []),
        "memory_update": narratives[step].get("memory_update"),
        "next_step": next_step,
        "loop_complete": step == "improve",
        "sector": sector,
        "state": {
            "entity": sector_data["entity"],
            "trigger": sector_data["trigger"],
            "completed_steps": LOOP_STEPS[: idx + 1],
        },
    }


def _build_narratives(sector_data: dict) -> dict:
    """Generate step-by-step narratives for the active business scenario."""
    entity = sector_data["entity"]
    trigger = sector_data["trigger"]
    tools = sector_data["tools"]

    return {
        "perceive": {
            "title": "Perceive",
            "narrative": (
                f"Agent ingests incoming signal at {entity}. "
                f"Trigger: \"{trigger}\". "
                "Parses intent, sentiment, urgency, and pulls relevant memory "
                "(past guest preferences, SOPs, prior similar cases)."
            ),
            "insights": [
                "Agents gather context from multiple channels, not just the latest message.",
                "Perception includes memory retrieval — not only raw input.",
            ],
        },
        "plan": {
            "title": "Plan",
            "narrative": (
                "Agent decomposes goal into sub-tasks: verify identity → check constraints "
                f"→ select tools ({', '.join(tools)}) → draft response options. "
                "Chooses plan with lowest risk and highest guest satisfaction."
            ),
            "insights": [
                "Planning is explicit — the agent reasons about *how* before acting.",
                "Tool selection is dynamic based on task, not hard-coded per message.",
            ],
            "tools_used": tools[:2],
        },
        "act": {
            "title": "Act",
            "narrative": (
                f"Agent executes plan: calls {tools[0]}, updates records, "
                "drafts customer-facing reply. Actions may chain across multiple tools "
                "without human handoff for routine workflows."
            ),
            "insights": [
                "Action means real side-effects: DB updates, API calls, messages sent.",
                "Chatbots stop at text — agents *do* things in the world.",
            ],
            "tools_used": tools,
        },
        "reflect": {
            "title": "Reflect",
            "narrative": (
                "Agent critiques its own output: Was the tone right? Did it miss policy "
                "edge cases? Compare against success criteria and similar past outcomes. "
                "Flags: 'Should have offered loyalty discount proactively.'"
            ),
            "insights": [
                "Reflection is structured self-critique, not hoping the model 'got it right'.",
                "Agents evaluate against goals — not just fluency.",
            ],
        },
        "improve": {
            "title": "Improve / Memory Update",
            "narrative": (
                "Agent stores lesson: 'Extension requests within 48h of checkout → "
                "auto-check loyalty tier + suggest add-on activities.' "
                "Updates procedural memory. Next similar task needs less prompting."
            ),
            "insights": [
                "Memory updates reduce prompt dependency over time.",
                "This is how agents compound — each loop makes the next one smarter.",
            ],
            "memory_update": (
                "Stored pattern: extension_requests → loyalty_check + upsell_bundle"
            ),
        },
    }