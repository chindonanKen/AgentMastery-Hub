"""
Agent Sensei — humorous coaching comments for simulations.

Light wisdom dropped into loop and reflection demos.
"""

from __future__ import annotations

# Sensei comments keyed by context
SENSEI = {
    "reflection_draft": [
        "🥋 Sensei: Empty long-term memory + zero tools = template goblin. We've all been there.",
        "🥋 Sensei: Short-term memory holds the task. Long-term holds the *lessons*. Don't confuse them.",
    ],
    "reflection_iterate": [
        "🥋 Sensei: Reflection without memory storage is just journaling. Store the playbook!",
        "🥋 Sensei: Each critique should become a rule, not a longer prompt next time.",
        "🥋 Sensei: Your client doesn't need a bigger model — they need agents that remember.",
    ],
    "reflection_encode": [
        "🥋 Sensei: You just turned pain into procedure. That's consulting-grade agent design.",
        "🥋 Sensei: Long-term memory updated. Next guest gets VIP speed, not VIP prompting.",
    ],
    "reflection_reuse": [
        "🥋 Sensei: See that LTM hit? Playbook loaded in 2ms. Prompt shrank. Chef's kiss.",
    ],
    "loop_perceive": [
        "🥋 Sensei: Perceive with memory, not just eyes. Pull CRM history before you guess.",
    ],
    "loop_plan": [
        "🥋 Sensei: Planning is choosing tools. A chatbot plans nothing — it hopes.",
    ],
    "loop_act": [
        "🥋 Sensei: Tool calls are the proof. If nothing in the world changed, it wasn't an agent.",
    ],
    "loop_reflect": [
        "🥋 Sensei: Reflect like a manager, not a mirror. Rubrics beat vibes.",
    ],
    "loop_improve": [
        "🥋 Sensei: Write to long-term memory here. Future-you is lazy and will thank you.",
    ],
}


def sensei_for(key: str, index: int = 0) -> str:
    """Pick a Sensei comment for the given simulation context."""
    pool = SENSEI.get(key, ["🥋 Sensei: Observe the loop. Memory compounds. Tools act."])
    return pool[index % len(pool)]