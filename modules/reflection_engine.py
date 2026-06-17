"""
Reflection & Self-Improvement Demo engine.

Simulates draft → critique → improve loops with visible agent thinking,
humorous personality, and decreasing prompt dependency.
"""

from __future__ import annotations

# Sector agents — each has a distinct voice for learning + fun
AGENT_PERSONAS = {
    "hospitality": {
        "name": "Marco",
        "emoji": "🏝️",
        "title": "Outpost Ops Agent",
        "voice": "Warm island host who hates copy-paste replies",
        "opener": "Another guest message! Time to pretend I'm not running on 3 hours of sleep.",
    },
    "ecommerce": {
        "name": "Nina",
        "emoji": "🛒",
        "title": "NordicGear Support Agent",
        "voice": "Empathetic fixer who has seen one too many damaged jackets",
        "opener": "Support ticket inbound. Deep breath. We don't say 'per our policy' unless we have to.",
    },
    "online": {
        "name": "Dex",
        "emoji": "💻",
        "title": "SaaS Onboarding Agent",
        "voice": "Patient nerd who celebrates every user past Step 3",
        "opener": "Signup funnel alert. Someone's stuck again. Classic. Let's rescue them.",
    },
}

SECTOR_HINTS = {
    "hospitality": {
        "policies": ["warm island hospitality tone", "confirm dates before quoting", "mention dive packages"],
        "memory_label": "hostel_ops_memory",
        "entity": "Outpost Hostel, El Nido",
    },
    "ecommerce": {
        "policies": ["empathetic damage apology", "offer replacement before refund", "48h SLA"],
        "memory_label": "support_playbook_memory",
        "entity": "NordicGear Webshop",
    },
    "online": {
        "policies": ["concise onboarding nudge", "link to video walkthrough", "avoid jargon"],
        "memory_label": "growth_ops_memory",
        "entity": "CloudDesk SaaS",
    },
}


def run_reflection_demo(task: str, sector: str = "hospitality") -> dict:
    """Run interactive reflection simulation with thinking traces and personality."""
    persona = AGENT_PERSONAS.get(sector, AGENT_PERSONAS["hospitality"])
    hints = SECTOR_HINTS.get(sector, SECTOR_HINTS["hospitality"])
    memory_label = hints["memory_label"]
    task_short = task[:80] + ("..." if len(task) > 80 else "")

    draft = _generate_initial_draft(task, sector, persona)
    phases = [
        {
            "phase": "draft",
            "label": "First draft — template mode activated",
            "thinking": [
                f"📥 Task received: \"{task_short}\"",
                f"🔍 Checking {hints['entity']} playbook... found: GENERIC_RESPONSE_v1",
                f"💭 {persona['name']}: \"I'll just use the safe template. What could go wrong?\"",
                "⚡ Generating reply... (zero tools called, maximum corporate vibes)",
            ],
            "output": draft,
            "prompt_dependency": 95,
            "agent_quip": "That reply could've been written by a polite refrigerator. 🧊",
        }
    ]

    reflection_rounds = _build_reflection_rounds(task, hints, persona)
    outputs = _build_improved_outputs(task, sector, hints)

    for i, (critique, output) in enumerate(zip(reflection_rounds, outputs)):
        phases.append(
            {
                "phase": "reflection",
                "iteration": i + 1,
                "label": critique["focus"],
                "thinking": critique["thinking"],
                "critique": critique["text"],
                "critique_tone": critique["tone"],
                "focus": critique["focus"],
                "improved_output": output,
                "changes": critique["changes"],
                "prompt_dependency": [70, 45, 25][i],
                "agent_quip": critique["quip"],
            }
        )

    return {
        "task": task,
        "sector": sector,
        "agent": persona,
        "phases": phases,
        # Back-compat fields for any legacy consumers
        "initial_output": draft,
        "initial_prompt_dependency": 95,
        "iterations": [
            {
                "iteration": p["iteration"],
                "critique": p["critique"],
                "focus": p["focus"],
                "improved_output": p["improved_output"],
                "changes": p["changes"],
                "prompt_tokens_needed": p["prompt_dependency"],
                "thinking": p["thinking"],
                "agent_quip": p["agent_quip"],
            }
            for p in phases
            if p["phase"] == "reflection"
        ],
        "final_output": outputs[-1],
        "final_prompt_dependency": 25,
        "memory_label": memory_label,
        "lesson": (
            f"{persona['name']} encoded the pattern into '{memory_label}'. "
            "Next similar task: ~75% less prompting. That's compound learning — "
            "the agent gets sharper, not just the prompt longer."
        ),
        "closing_quip": (
            f"{persona['emoji']} {persona['name']}: \"From template goblin to playbook pro in 3 loops. "
            "Your clients will pay for *this* — not another FAQ bot.\""
        ),
    }


def _generate_initial_draft(task: str, sector: str, persona: dict) -> str:
    """Intentionally bland first draft — room for reflection to shine."""
    return (
        f"Re: {task}\n\n"
        "Thank you for contacting us. We have received your message and "
        "will respond as soon as possible during business hours.\n\n"
        f"— {persona['name']} (probably copy-pasted this)"
    )


def _build_improved_outputs(task: str, sector: str, hints: dict) -> list[str]:
    """Task-aware improved outputs per reflection round."""
    entity = hints["entity"]
    if sector == "hospitality":
        return [
            f"Hi! Thanks for reaching out about: {task}\n\n"
            f"I checked our PMS at {entity} — we have availability. "
            "Beach-view bunk from ₱1,200/night. Want me to hold it for 2 hours?",
            f"Hey! Hope El Nido's treating you well 🌴\n\n"
            f"Re: {task}\n"
            "Beach bunk available + returning-guest kayak bundle at 15% off. "
            "I'll hold the bunk 2h — just reply YES.\n\n"
            "— Marco (actually read your message this time)",
            f"[playbook: hostel_ops_memory → auto_v3]\n"
            f"🌴 {task} — handled.\n"
            "Bunk held 2h · kayak bundle applied · loyalty tier checked.\n"
            "Reply YES. (Marco is now on autopilot for this pattern.)",
        ]
    if sector == "ecommerce":
        return [
            f"Hi — really sorry about: {task}\n\n"
            "I've pulled your order. Replacement shipping today, or full refund — your call.",
            f"Hi — that's frustrating, and I'm sorry.\n\n"
            f"Re: {task}\n"
            "Replacement authorized (no return needed). Ships today, 48h delivery. "
            "10% credit added for the hassle.\n\n"
            "— Nina (damage-claim mode: ON)",
            f"[playbook: support_playbook_memory → damage_v3]\n"
            f"✓ {task}\n"
            "Replace shipped · credit applied · case closed.\n"
            "(Nina's seen this 400 times. Playbook handled it in 2 seconds.)",
        ]
    return [
        f"Hey! Saw you might need help with: {task}\n\n"
        "Check spam for the invite, or I can resend + send a 90-sec walkthrough link.",
        f"Hey — totally normal to get stuck here.\n\n"
        f"Re: {task}\n"
        "90-sec video for your exact screen + invite resend ready. Reply RESEND?\n\n"
        "— Dex (Step 3 whisperer)",
        f"[playbook: growth_ops_memory → stuck_step3]\n"
        f"⚡ {task}\n"
        "Video link sent · invite queued · churn risk: lowered.\n"
        "(Dex celebrates internally. No one can see.)",
    ]


def _build_reflection_rounds(task: str, hints: dict, persona: dict) -> list[dict]:
    """Three reflection rounds with thinking traces and humorous critique."""
    name = persona["name"]
    policies = ", ".join(hints["policies"])

    return [
        {
            "focus": "Specificity & context",
            "tone": "self-roast",
            "thinking": [
                f"🪞 Reflecting on draft... Confidence level: 'sent an email to HR by accident'",
                f"📋 Task was: \"{task[:60]}...\" — my reply mentioned none of it",
                f"🎯 {name}: \"I gave them corporate fog. They needed dates, prices, next steps.\"",
                "📝 Revision plan: add specifics, check systems, offer a concrete action",
            ],
            "text": (
                f"Okay {name}, that draft was so generic it could apply to a lost umbrella "
                f"or a hostel booking. For '{task[:50]}...' — where are the dates, "
                "the availability check, the actual HELP?"
            ),
            "changes": ["Added concrete next step", "Referenced actual task", "Checked systems (pretended to)"],
            "quip": "Reflection saved us from 'Thank you for contacting us' purgatory.",
        },
        {
            "focus": "Policy & tone",
            "tone": "coach mode",
            "thinking": [
                f"📜 Policy check: {policies}",
                f"🎭 Brand voice for {hints['entity']}: human, not helpdesk robot",
                f"💡 {name}: \"Add warmth + upsell only if it fits — not 'BUY NOW' energy\"",
                "✨ Applying sector tone and proactive offer",
            ],
            "text": (
                f"Better! Now apply {hints['entity']} voice. Policies: {policies}. "
                "Sound like a human who wants to help, not a terms-of-service PDF."
            ),
            "changes": ["Brand-appropriate tone", "Policy-compliant offer", "Proactive but not pushy"],
            "quip": "Tone: upgraded from 'corporate' to 'human who might actually work here.'",
        },
        {
            "focus": "Memory encoding",
            "tone": "architect brain",
            "thinking": [
                "🧠 Extracting reusable pattern from this task type...",
                f"💾 Target memory: {hints['memory_label']}",
                f"📉 Prompt tokens: 95% → 25% (future {name} will thank past {name})",
                "🔁 Encoding playbook for next similar request",
            ],
            "text": (
                "This pattern will repeat. Encode it: trigger → tools → reply template → policies. "
                "Future-you shouldn't need a novel each time. That's consulting gold: "
                "agents that compound, not chatbots that forget."
            ),
            "changes": [
                f"Stored in {hints['memory_label']}",
                "Playbook auto-applies on similar tasks",
                "Prompt dependency drops ~75%",
            ],
            "quip": "Memory updated. Next guest with the same question gets VIP speed.",
        },
    ]