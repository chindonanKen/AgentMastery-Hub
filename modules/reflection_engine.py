"""
Reflection & Self-Improvement Demo — with visible short-term + long-term memory.
"""

from __future__ import annotations

from modules.memory_tools import get_tool_calls
from modules.sensei import sensei_bonus, sensei_for

AGENT_PERSONAS = {
    "hospitality": {"name": "Marco", "emoji": "🏝️", "title": "Outpost Ops Agent"},
    "ecommerce": {"name": "Nina", "emoji": "🛒", "title": "NordicGear Support Agent"},
    "online": {"name": "Dex", "emoji": "💻", "title": "SaaS Onboarding Agent"},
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
    """Run reflection simulation with memory reads/writes and Sensei coaching."""
    persona = AGENT_PERSONAS.get(sector, AGENT_PERSONAS["hospitality"])
    hints = SECTOR_HINTS.get(sector, SECTOR_HINTS["hospitality"])
    memory_label = hints["memory_label"]
    task_short = task[:80] + ("..." if len(task) > 80 else "")

    # Long-term memory accumulates across phases (UI shows growth)
    ltm_store: list[str] = [f"{memory_label}: (empty — no playbook for this pattern yet)"]
    memory_timeline: list[dict] = []

    draft = _generate_initial_draft(task, persona)
    draft_memory = {
        "short_term": {
            "task": task_short,
            "sector": sector,
            "draft_attempt": 1,
            "notes": "Full task context held for this session only",
        },
        "long_term_reads": list(ltm_store),
        "long_term_writes": [],
        "prompt_tokens_required": 1200,
    }
    memory_timeline.append({"phase": "draft", "memory": draft_memory})

    phases = [
        {
            "phase": "draft",
            "label": "First draft — no playbook, no tools",
            "thinking": [
                f"📥 STM write: task = \"{task_short}\"",
                f"📚 LTM read: {ltm_store[0]}",
                f"🔧 Tools called: none (template mode engaged)",
                f"💭 {persona['name']}: \"I'll just use the safe template.\"",
            ],
            "memory": draft_memory,
            "tool_calls": [],
            "output": draft,
            "prompt_dependency": 95,
            "agent_quip": "That reply could've been written by a polite refrigerator. 🧊",
            "sensei": sensei_for("reflection_draft", 0),
            "sensei_bonus": sensei_bonus("reflection"),
        }
    ]

    reflection_rounds = _build_reflection_rounds(task, hints, persona)
    outputs = _build_improved_outputs(task, sector, hints)
    tool_sets = _reflection_tools(sector)

    for i, (critique, output, tools) in enumerate(zip(reflection_rounds, outputs, tool_sets)):
        # After iteration 2, LTM has playbook — show reuse
        if i == 1:
            ltm_store.append(f"{memory_label}: extension_request_draft (encoding...)")
        if i == 2:
            ltm_store = [
                f"{memory_label}: extension_request_v3 ✓",
                "playbook: perceive→pms_lookup→hold→upsell→reply",
                "auto_apply: true · prompt_tokens: ~25%",
            ]

        ltm_reads = list(ltm_store)
        ltm_writes: list[str] = []
        if i == 2:
            ltm_writes = [
                f"ENCODED → {memory_label}/extension_request_v3",
                "trigger: extension OR booking inquiry",
                "tools: pms_lookup, pricing_engine, whatsapp_send",
            ]

        mem = {
            "short_term": {
                "critique_focus": critique["focus"],
                "revision_notes": critique["changes"][:2],
                "session_task": task_short,
            },
            "long_term_reads": ltm_reads,
            "long_term_writes": ltm_writes,
            "prompt_tokens_required": [800, 450, 180][i],
            "reuse_note": (
                f"LTM hit: {memory_label} playbook loaded — skipped 75% of system prompt"
                if i >= 1 else None
            ),
        }
        memory_timeline.append({"phase": f"reflection_{i+1}", "memory": mem})

        sensei_key = "reflection_encode" if i == 2 else ("reflection_reuse" if i >= 1 else "reflection_iterate")

        phases.append(
            {
                "phase": "reflection",
                "iteration": i + 1,
                "label": critique["focus"],
                "thinking": critique["thinking"],
                "memory": mem,
                "tool_calls": tools,
                "critique": critique["text"],
                "focus": critique["focus"],
                "improved_output": output,
                "changes": critique["changes"],
                "prompt_dependency": [70, 45, 25][i],
                "agent_quip": critique["quip"],
                "sensei": sensei_for(sensei_key, i),
                "sensei_bonus": sensei_bonus("reflection"),
            }
        )

    replay = {
        "scenario": f"Same task again: \"{task_short}\"",
        "long_term_hit": f"{memory_label}: extension_request_v3",
        "prompt_before": "95%",
        "prompt_after": "25%",
        "message": "Playbook auto-loads. Agent skips re-explaining policies. That's memory ROI.",
    }

    return {
        "task": task,
        "sector": sector,
        "agent": persona,
        "phases": phases,
        "memory_timeline": memory_timeline,
        "memory_replay": replay,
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
                "memory": p["memory"],
                "tool_calls": p.get("tool_calls", []),
                "sensei": p.get("sensei", ""),
            }
            for p in phases
            if p["phase"] == "reflection"
        ],
        "final_output": outputs[-1],
        "final_prompt_dependency": 25,
        "memory_label": memory_label,
        "lesson": (
            f"Short-term memory held '{task_short}' during the session. "
            f"Reflections were encoded into '{memory_label}' (long-term). "
            "Next similar task: playbook loads automatically — ~75% less prompting."
        ),
        "closing_quip": (
            f"{persona['emoji']} {persona['name']}: \"STM for the moment. LTM for the compound interest.\""
        ),
        "closing_sensei": sensei_for("reflection_encode", 2),
        "closing_sensei_bonus": sensei_bonus("reflection"),
    }


def _reflection_tools(sector: str) -> list[list[dict]]:
    """Tool calls introduced as agent improves each iteration."""
    calls = get_tool_calls(sector, "act")
    plan_calls = get_tool_calls(sector, "plan")
    perceive_calls = get_tool_calls(sector, "perceive")
    return [
        plan_calls[:1] if plan_calls else [],
        (perceive_calls[:1] + plan_calls[:1]) if plan_calls else [],
        calls,
    ]


def _generate_initial_draft(task: str, persona: dict) -> str:
    return (
        f"Re: {task}\n\n"
        "Thank you for contacting us. We have received your message and "
        "will respond as soon as possible during business hours.\n\n"
        f"— {persona['name']} (no tools called · LTM empty)"
    )


def _build_improved_outputs(task: str, sector: str, hints: dict) -> list[str]:
    entity = hints["entity"]
    if sector == "hospitality":
        return [
            f"Hi! Re: {task}\n\n[pms_lookup ✓] Beach bunk available ₱1,200/night. Hold 2h?",
            f"Hey! El Nido vibes 🌴 Re: {task}\n[CRM ✓] Returning guest · kayak bundle 15% off. Hold 2h?",
            f"[LTM: hostel_ops_memory → auto_v3]\n🌴 {task}\nBunk held · bundle applied · reply YES.",
        ]
    if sector == "ecommerce":
        return [
            f"Sorry about: {task}\n[order_db ✓] Replacement or refund — your call.",
            f"Re: {task}\n[inventory_api ✓] Replace ships today. 10% credit added.",
            f"[LTM: support_playbook_memory → damage_v3]\n✓ {task} — replaced · credited · closed.",
        ]
    return [
        f"Re: {task}\n[help_kb ✓] Check spam or I resend invite + 90-sec video.",
        f"Re: {task}\n[analytics ✓] Step 3 walkthrough sent. Reply RESEND?",
        f"[LTM: growth_ops_memory → stuck_step3]\n⚡ {task} — video + invite queued.",
    ]


def _build_reflection_rounds(task: str, hints: dict, persona: dict) -> list[dict]:
    name = persona["name"]
    policies = ", ".join(hints["policies"])
    ml = hints["memory_label"]

    return [
        {
            "focus": "Specificity + tools",
            "thinking": [
                "🪞 STM: storing critique notes for this session",
                f"📚 LTM read: {ml} → (miss — no playbook match)",
                "🔧 Plan: call PMS/booking tool before replying",
                f"🎯 {name}: \"Corporate fog → concrete facts from tools\"",
            ],
            "text": f"Draft ignored '{task[:50]}...'. Call the booking/order tool. Add real data.",
            "changes": ["STM: critique logged", "Tool: PMS/order lookup added", "Specific offer in reply"],
            "quip": "First tool call! Agent hands unlocked. 🔧",
        },
        {
            "focus": "Policy, tone + LTM draft",
            "thinking": [
                f"📜 LTM read: policies for {hints['entity']}",
                f"📝 STM → LTM draft: encoding pattern (not final yet)",
                f"🎭 Policies: {policies}",
                "✨ Tone pass + proactive offer",
            ],
            "text": f"Apply {hints['entity']} voice. Draft playbook entry in {ml}.",
            "changes": ["LTM draft saved", "Brand tone applied", "CRM/history referenced"],
            "quip": "LTM draft saved. Next similar task will recognize this pattern.",
        },
        {
            "focus": "Encode to long-term memory",
            "thinking": [
                f"💾 LTM write: {ml}/pattern_v3",
                "📉 Prompt: 95% → 25% for future matches",
                "🔁 STM compressed — lesson now in LTM",
                f"🎉 {name}: \"I won't forget this. Literally. It's in memory.\"",
            ],
            "text": "Encode trigger → tools → reply → policies. Future tasks auto-load this.",
            "changes": [f"LTM: {ml} finalized", "Playbook auto-apply enabled", "Prompt dependency -75%"],
            "quip": "Long-term memory updated. Prompt dependency just filed for retirement.",
        },
    ]