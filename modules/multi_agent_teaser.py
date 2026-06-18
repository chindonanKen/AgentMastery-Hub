"""
Multi-Agent Teaser — Handler + Critic + Memory Updater collaboration.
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
    "online": (
        "Re: stuck on onboarding step 3.\n"
        "Please check your spam folder and try again."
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
    "online": {
        "critique": "Missing: analytics check, personalized walkthrough, resend offer.",
        "revised": (
            "Sorry step 3 tripped you up — let's fix it fast.\n\n"
            "[analytics ✓] Invite bounced · [help_kb ✓] 90-sec video sent.\n"
            "Reply RESEND and I'll queue a fresh invite + calendar link."
        ),
        "flags": ["No usage data cited", "Generic spam advice", "No proactive rescue"],
    },
}

MEMORY_UPDATES = {
    "hospitality": {
        "memory_key": "hostel_ops_memory/extension_request_v4",
        "entries": [
            "Trigger: guest asks to extend stay",
            "Tools: pms_lookup → hold 2h → CRM loyalty check",
            "Tone: warm Outpost voice + proactive bundle offer",
            "Critic flags to avoid: generic reply, missing tool proof",
        ],
        "summary": "Playbook encoded — next extension request auto-loads PMS + upsell pattern.",
    },
    "ecommerce": {
        "memory_key": "support_playbook_memory/damage_claim_v4",
        "entries": [
            "Trigger: damaged item on arrival (order photos)",
            "Tools: order_db → instant replace + goodwill credit",
            "Policy: 48h ship SLA, no return for photo proof",
            "Critic flags to avoid: weak empathy, vague timeline",
        ],
        "summary": "Playbook encoded — future damage tickets skip re-prompting policies.",
    },
    "online": {
        "memory_key": "growth_ops_memory/onboarding_stuck_v3",
        "entries": [
            "Trigger: user stuck on onboarding step 3",
            "Tools: analytics → help_kb → resend invite queue",
            "Offer: 90-sec video + calendar link on RESEND",
            "Critic flags to avoid: spam-folder-only advice",
        ],
        "summary": "Playbook encoded — step-3 rescues now load analytics-first pattern.",
    },
}


def run_multi_agent_demo(task: str, sector: str = "hospitality") -> dict:
    """Simulate Handler → Critic → Handler revise → Memory Updater encode."""
    sector = sector if sector in HANDLER_DRAFTS else "hospitality"
    draft = HANDLER_DRAFTS[sector]
    review = CRITIC_REVIEWS[sector]
    memory = MEMORY_UPDATES[sector]

    steps = [
        {
            "agent": "handler",
            "agent_name": "Handler Agent",
            "emoji": "📋",
            "action": "Draft initial response",
            "handoff_from": None,
            "handoff_to": "critic",
            "output": draft,
            "thinking": [
                "📋 Handler: Received task from orchestrator",
                f"🔧 Calling tools for: {task[:50]}...",
                "📤 Draft ready — handing off to Critic",
            ],
            "sensei": sensei_for("multi_handler", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
        {
            "agent": "critic",
            "agent_name": "Critic Agent",
            "emoji": "🪞",
            "action": "Critique draft against rubric",
            "handoff_from": "handler",
            "handoff_to": "handler",
            "output": review["critique"],
            "flags": review["flags"],
            "thinking": [
                "🪞 Critic: Reviewing Handler output against policy rubric",
                "📜 Tone · tool evidence · upsell · SLA checks",
                "⚠️ Revisions required — returning notes to Handler",
            ],
            "sensei": sensei_for("multi_critic", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
        {
            "agent": "handler",
            "agent_name": "Handler Agent",
            "emoji": "📋",
            "action": "Apply Critic feedback — customer-ready reply",
            "handoff_from": "critic",
            "handoff_to": "memory_updater",
            "output": review["revised"],
            "thinking": [
                "📋 Handler: Applying Critic notes",
                "🔧 Re-running tools with corrected plan",
                "✅ Critic approved — sending to Memory Updater",
            ],
            "sensei": sensei_for("multi_final", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
        {
            "agent": "memory_updater",
            "agent_name": "Memory Updater Agent",
            "emoji": "💾",
            "action": "Encode collaboration lesson to long-term memory",
            "handoff_from": "handler",
            "handoff_to": None,
            "output": memory["summary"],
            "memory_key": memory["memory_key"],
            "memory_entries": memory["entries"],
            "thinking": [
                "💾 Memory Updater: Extracting reusable playbook from this run",
                f"📝 LTM write: {memory['memory_key']}",
                "🔁 Future similar tasks will auto-load this pattern",
            ],
            "sensei": sensei_for("multi_memory", 0),
            "sensei_bonus": sensei_bonus("multi"),
        },
    ]

    return {
        "task": task,
        "sector": sector,
        "steps": steps,
        "collaboration_flow": [
            "Handler drafts",
            "Critic critiques",
            "Handler revises",
            "Memory Updater encodes LTM",
        ],
        "lesson": (
            "Handler + Critic + Memory Updater: three specialized roles. "
            "Quality ships to the customer; lessons ship to long-term memory. "
            "Next similar task needs less prompting — that's the compound ROI."
        ),
        "sensei_closing": sensei_for("multi_closing", 0),
    }