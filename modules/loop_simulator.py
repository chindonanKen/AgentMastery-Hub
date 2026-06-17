"""
Agent Loop Explorer — step-by-step simulation logic.

Models: Perceive → Plan → Act → Reflect → Improve
Each step returns thinking traces, personality quips, and guided next-step hints.
"""

from __future__ import annotations

LOOP_STEPS = ["perceive", "plan", "act", "reflect", "improve"]

LOOP_AGENTS = {
    "hospitality": {
        "name": "Marco",
        "emoji": "🏝️",
        "entity": "Outpost Hostel (El Nido, Philippines)",
        "default_trigger": "Guest WhatsApp: 'Can I extend my stay 2 nights?'",
        "tools": ["PMS lookup", "availability API", "pricing engine", "WhatsApp send"],
    },
    "ecommerce": {
        "name": "Nina",
        "emoji": "🛒",
        "entity": "NordicGear Webshop",
        "default_trigger": "Support ticket: 'Order #4821 arrived damaged'",
        "tools": ["order DB", "returns portal", "inventory sync", "Stripe refund"],
    },
    "online": {
        "name": "Dex",
        "emoji": "💻",
        "entity": "CloudDesk SaaS onboarding",
        "default_trigger": "User stuck on step 3 of signup for 8 minutes",
        "tools": ["analytics", "email API", "help docs search", "in-app nudge"],
    },
}


def simulate_loop_step(step: str, context: dict | None = None) -> dict:
    """Simulate one loop step with thinking traces and personality."""
    context = context or {}
    sector = context.get("sector", "hospitality")
    agent_data = LOOP_AGENTS.get(sector, LOOP_AGENTS["hospitality"])
    step = step.lower().strip()

    if step not in LOOP_STEPS:
        return {
            "error": f"Unknown step '{step}'. Valid: {LOOP_STEPS}",
            "valid_steps": LOOP_STEPS,
        }

    # Custom task from UI overrides default trigger
    trigger = context.get("custom_task") or agent_data["default_trigger"]
    idx = LOOP_STEPS.index(step)
    next_step = LOOP_STEPS[(idx + 1) % len(LOOP_STEPS)]
    step_data = _build_step_content(step, agent_data, trigger, sector)

    return {
        "step": step,
        "step_index": idx,
        "total_steps": len(LOOP_STEPS),
        "title": step_data["title"],
        "agent": {
            "name": agent_data["name"],
            "emoji": agent_data["emoji"],
        },
        "thinking": step_data["thinking"],
        "narrative": step_data["narrative"],
        "agent_quip": step_data["quip"],
        "insights": step_data["insights"],
        "tools_used": step_data.get("tools_used", []),
        "memory_update": step_data.get("memory_update"),
        "next_step": next_step,
        "next_step_label": next_step.capitalize(),
        "loop_complete": step == "improve",
        "sector": sector,
        "progress_pct": int(((idx + 1) / len(LOOP_STEPS)) * 100),
        "state": {
            "entity": agent_data["entity"],
            "trigger": trigger,
            "completed_steps": LOOP_STEPS[: idx + 1],
        },
    }


def _build_step_content(step: str, agent: dict, trigger: str, sector: str) -> dict:
    """Rich per-step content with thinking + humor."""
    name = agent["name"]
    emoji = agent["emoji"]
    entity = agent["entity"]
    tools = agent["tools"]

    content = {
        "perceive": {
            "title": "Perceive",
            "thinking": [
                f"{emoji} Signal detected at {entity}",
                f"📨 Input: \"{trigger[:70]}{'...' if len(trigger) > 70 else ''}\"",
                f"🧠 {name}: Pulling memory — past cases, guest tier, SOPs",
                "👁️ Intent parsed. Urgency: medium. Sentiment: hopeful.",
            ],
            "narrative": (
                f"Agent ingests the signal, parses intent, and retrieves context from memory. "
                f"Not just the message — channel history, customer profile, and similar past cases."
            ),
            "quip": f"{name}: \"A chatbot sees text. I see a person with a problem and a deadline.\"",
            "insights": [
                "Perception = input + memory + context (not just the latest message)",
                "Agents notice urgency and sentiment before drafting a reply",
            ],
        },
        "plan": {
            "title": "Plan",
            "thinking": [
                f"🗺️ {name}: Decomposing goal into sub-tasks...",
                f"🔧 Tool shortlist: {', '.join(tools[:3])}",
                "⚖️ Evaluating: speed vs accuracy vs upsell opportunity",
                "✅ Plan selected: verify → act → confirm with guest",
            ],
            "narrative": (
                f"Agent builds an explicit plan: which tools to call, in what order, "
                f"with what success criteria. Plans can change mid-flight if a tool fails."
            ),
            "quip": f"{name}: \"Plan first, panic never. (Okay, maybe a little panic.)\"",
            "insights": [
                "Planning is the gap between chatbots and agents",
                "Tool selection is dynamic — not hard-coded per message type",
            ],
            "tools_used": tools[:2],
        },
        "act": {
            "title": "Act",
            "thinking": [
                f"⚡ Executing plan — {name} is doing things, not just typing",
                f"🔌 Calling {tools[0]}...",
                f"🔌 Calling {tools[1]}...",
                "📤 Drafting customer reply with real data from tools",
            ],
            "narrative": (
                f"Agent executes: API calls, DB updates, messages sent. "
                f"Side-effects happen in the real world — bookings held, refunds issued, emails sent."
            ),
            "quip": f"{name}: \"I don't just *suggest* a refund. I click the button. Scary power.\"",
            "insights": [
                "Action = real side-effects in business systems",
                "Agents chain multiple tools without human handoff",
            ],
            "tools_used": tools,
        },
        "reflect": {
            "title": "Reflect",
            "thinking": [
                f"🪞 {name}: Reviewing output against policies and goals...",
                "📋 Checklist: tone ✓  accuracy ?  missed upsell ?",
                "🔍 Comparing to 12 similar past outcomes",
                "⚠️ Flag: could've been warmer / faster / more proactive",
            ],
            "narrative": (
                "Agent critiques its own work: Was tone right? Policies followed? "
                "Could we have been faster or more helpful? Reflection is structured, not vibes-based."
            ),
            "quip": f"{name}: \"My inner critic is harsh but fair. Like a good manager.\"",
            "insights": [
                "Reflection = rubric-based self-critique, not hoping the model got lucky",
                "Agents evaluate against business goals, not just fluency",
            ],
        },
        "improve": {
            "title": "Improve / Memory Update",
            "thinking": [
                f"📈 {name}: Extracting lesson for procedural memory...",
                "💾 Encoding: trigger pattern → tool sequence → reply template",
                "📉 Next similar task will need ~75% fewer prompt tokens",
                "🎉 Playbook saved. Future-me is already grateful.",
            ],
            "narrative": (
                "Agent stores the lesson as a reusable playbook. Next time a similar request arrives, "
                "it triggers the pattern automatically — less prompting, faster resolution."
            ),
            "quip": f"{name}: \"I just got smarter. Try that with a FAQ bot. (You can't.)\"",
            "insights": [
                "Memory updates = compound learning over time",
                "This is how prompt dependency shrinks — playbooks replace paragraphs",
            ],
            "memory_update": _memory_for_sector(sector),
        },
    }
    return content[step]


def _memory_for_sector(sector: str) -> str:
    patterns = {
        "hospitality": "extension_requests → loyalty_check + activity_upsell + 2h_hold",
        "ecommerce": "damage_claims → photo_verify + instant_replace + goodwill_credit",
        "online": "stuck_step3 → friction_detect + video_nudge + invite_resend",
    }
    return f"Stored playbook: {patterns.get(sector, patterns['hospitality'])}"