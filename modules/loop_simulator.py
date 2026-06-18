"""
Agent Loop Explorer — step simulation with tool calls and memory reads.
"""

from __future__ import annotations

from modules.memory_tools import get_tool_calls, memory_reads_for_step
from modules.sensei import sensei_bonus, sensei_for

LOOP_STEPS = ["perceive", "plan", "act", "reflect", "improve"]

LOOP_AGENTS = {
    "hospitality": {
        "name": "Marco",
        "emoji": "🏝️",
        "entity": "Outpost Hostel (El Nido, Philippines)",
        "default_trigger": "Guest WhatsApp: 'Can I extend my stay 2 nights?'",
    },
    "ecommerce": {
        "name": "Nina",
        "emoji": "🛒",
        "entity": "NordicGear Webshop",
        "default_trigger": "Support ticket: 'Order #4821 arrived damaged'",
    },
    "online": {
        "name": "Dex",
        "emoji": "💻",
        "entity": "CloudDesk SaaS onboarding",
        "default_trigger": "User stuck on step 3 of signup for 8 minutes",
    },
}


def simulate_loop_step(step: str, context: dict | None = None) -> dict:
    """Simulate one loop step with tools, memory, and Sensei comments."""
    context = context or {}
    sector = context.get("sector", "hospitality")
    agent_data = LOOP_AGENTS.get(sector, LOOP_AGENTS["hospitality"])
    step = step.lower().strip()

    if step not in LOOP_STEPS:
        return {"error": f"Unknown step '{step}'. Valid: {LOOP_STEPS}", "valid_steps": LOOP_STEPS}

    trigger = context.get("custom_task") or agent_data["default_trigger"]
    idx = LOOP_STEPS.index(step)
    next_step = LOOP_STEPS[(idx + 1) % len(LOOP_STEPS)]
    step_data = _build_step_content(step, agent_data, trigger, sector)

    memory = memory_reads_for_step(sector, step, trigger)
    if step == "improve":
        memory["long_term_writes"] = [_ltm_write(sector)]

    return {
        "step": step,
        "step_index": idx,
        "total_steps": len(LOOP_STEPS),
        "title": step_data["title"],
        "agent": {"name": agent_data["name"], "emoji": agent_data["emoji"]},
        "thinking": step_data["thinking"],
        "narrative": step_data["narrative"],
        "agent_quip": step_data["quip"],
        "sensei": sensei_for(f"loop_{step}", idx),
        "sensei_bonus": sensei_bonus("loop"),
        "insights": step_data["insights"],
        "tool_calls": step_data.get("tool_calls", []),
        "memory": memory,
        "tools_used": [t["label"] for t in step_data.get("tool_calls", [])],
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
    name = agent["name"]
    emoji = agent["emoji"]
    entity = agent["entity"]
    tool_calls = get_tool_calls(sector, step)

    base = {
        "perceive": {
            "title": "Perceive",
            "thinking": [
                f"{emoji} STM write: current message + channel context",
                f"📚 LTM read: guest/order history + SOP index",
                f"📨 \"{trigger[:65]}{'...' if len(trigger) > 65 else ''}\"",
                "👁️ Intent · urgency · sentiment parsed",
            ],
            "narrative": "Agent loads short-term context and queries long-term memory (CRM, playbooks, knowledge base).",
            "quip": f"{name}: \"I read the message AND the memory behind it.\"",
            "insights": ["STM = this task. LTM = CRM + playbooks + knowledge base.", "Perceive before you plan tools."],
            "tool_calls": tool_calls,
        },
        "plan": {
            "title": "Plan",
            "thinking": [
                f"🗺️ {name}: Select tools for this task type",
                "🔧 Tool plan drafted (see calls below)",
                "⚖️ Risk vs speed vs upsell",
                "✅ Execute order locked",
            ],
            "narrative": "Agent picks which tools to call and in what order. Planning is where tool use gets explicit.",
            "quip": f"{name}: \"A plan without tools is just positive thinking.\"",
            "insights": ["Plan = tool selection + success criteria", "Failed tool? Re-plan, don't give up."],
            "tool_calls": tool_calls,
        },
        "act": {
            "title": "Act",
            "thinking": [
                f"⚡ {name}: Executing tool calls...",
                *[f"🔌 {t['label']}: {t['call']}" for t in tool_calls[:3]],
                "📤 Reply drafted from tool results (not imagination)",
            ],
            "narrative": "Agent calls booking APIs, CRM, inventory systems — real side-effects, real data in the reply.",
            "quip": f"{name}: \"Tools turned 'I'll check' into 'I checked. Here's bunk BV-12.'\"",
            "insights": ["Act = tool calls with side-effects", "Chatbots act on nothing. Agents act on systems."],
            "tool_calls": tool_calls,
        },
        "reflect": {
            "title": "Reflect",
            "thinking": [
                f"🪞 STM: session output under review",
                "📚 LTM read: quality rubric + 12 similar outcomes",
                "📋 Tone ✓  Tools ✓  Missed upsell?",
                "⚠️ Lesson identified for memory encoding",
            ],
            "narrative": "Agent critiques tool usage and output quality. What worked? What goes into long-term memory?",
            "quip": f"{name}: \"Reflect now, or repeat the same mistake with a longer prompt later.\"",
            "insights": ["Reflection feeds the Improve step", "Critique → LTM entry, not a longer prompt"],
            "tool_calls": tool_calls,
        },
        "improve": {
            "title": "Improve / Memory Update",
            "thinking": [
                f"💾 LTM write: encode playbook for {entity}",
                "📝 STM lesson → long-term procedural memory",
                "📉 Future prompt tokens: -75%",
                "🎉 Playbook saved for reuse",
            ],
            "narrative": "Reflection becomes a stored playbook. Next similar task: LTM loads pattern, fewer instructions needed.",
            "quip": f"{name}: \"I wrote to long-term memory. Your future self owes me coffee.\"",
            "insights": ["LTM write = compound learning", "Tools + memory beat prompt engineering"],
            "tool_calls": tool_calls,
            "memory_update": _ltm_write(sector),
        },
    }
    return base[step]


def _ltm_write(sector: str) -> str:
    patterns = {
        "hospitality": "hostel_ops_memory ← extension_request: pms_lookup → hold → upsell",
        "ecommerce": "support_playbook_memory ← damage_claim: order_db → inventory → replace",
        "online": "growth_ops_memory ← stuck_step3: analytics → kb → resend_invite",
    }
    return patterns.get(sector, patterns["hospitality"])