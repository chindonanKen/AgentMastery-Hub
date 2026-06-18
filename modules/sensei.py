"""
Agent Sensei — witty coaching comments for simulations.

Used in Reflection Demo, Loop Explorer, and Multi-Agent Teaser.
"""

from __future__ import annotations

import random

SENSEI = {
    "reflection_draft": [
        "🥋 Sensei: Empty long-term memory + zero tools = template goblin. We've all been there.",
        "🥋 Sensei: Short-term memory holds the task. Long-term holds the *lessons*. Don't confuse them.",
        "🥋 Sensei: That draft had the energy of a terms-of-service PDF. We can do better.",
    ],
    "reflection_iterate": [
        "🥋 Sensei: Reflection without memory storage is just journaling. Store the playbook!",
        "🥋 Sensei: Each critique should become a rule, not a longer prompt next time.",
        "🥋 Sensei: Your client doesn't need a bigger model — they need agents that remember.",
        "🥋 Sensei: Iteration 2 and we're already leaving chatbot country. Passport stamped.",
    ],
    "reflection_encode": [
        "🥋 Sensei: You just turned pain into procedure. That's consulting-grade agent design.",
        "🥋 Sensei: Long-term memory updated. Next guest gets VIP speed, not VIP prompting.",
        "🥋 Sensei: Encode it once, reuse forever. That's the business case in one sentence.",
    ],
    "reflection_reuse": [
        "🥋 Sensei: See that LTM hit? Playbook loaded in 2ms. Prompt shrank. Chef's kiss.",
        "🥋 Sensei: The agent remembered so you didn't have to re-prompt. Bill that.",
    ],
    "loop_perceive": [
        "🥋 Sensei: Perceive with memory, not just eyes. Pull CRM history before you guess.",
        "🥋 Sensei: A chatbot reads the message. An agent reads the message *and* the guest file.",
    ],
    "loop_plan": [
        "🥋 Sensei: Planning is choosing tools. A chatbot plans nothing — it hopes.",
        "🥋 Sensei: If your plan doesn't name a tool, it's probably just a reply template.",
    ],
    "loop_act": [
        "🥋 Sensei: Tool calls are the proof. If nothing in the world changed, it wasn't an agent.",
        "🥋 Sensei: PMS updated? CRM touched? Good. That's billable automation.",
    ],
    "loop_reflect": [
        "🥋 Sensei: Reflect like a manager, not a mirror. Rubrics beat vibes.",
        "🥋 Sensei: 'Sounds fine' is not a reflection. Compare to outcomes.",
    ],
    "loop_improve": [
        "🥋 Sensei: Write to long-term memory here. Future-you is lazy and will thank you.",
        "🥋 Sensei: This playbook just made next Tuesday's you 75% less caffeinated.",
    ],
    "multi_handler": [
        "🥋 Sensei: Handler agents do the work. Don't make one agent be handler AND critic AND therapist.",
    ],
    "multi_critic": [
        "🥋 Sensei: Critic agents are the quality gate. Cheaper than a bad customer reply.",
    ],
    "multi_final": [
        "🥋 Sensei: Critic approved. Customer gets quality — Handler gets credit. Teamwork.",
    ],
    "multi_memory": [
        "🥋 Sensei: Memory Updater is the unsung hero. Without LTM writes, you just re-prompt forever.",
        "🥋 Sensei: Three agents, one outcome, one playbook. That's how ops scale without chaos.",
    ],
    "multi_closing": [
        "🥋 Sensei: Handler + Critic + Memory Updater — quality out, lessons in. Week 2 builds on this.",
    ],
    "rag_retrieve": [
        "🥋 Sensei: Retrieval first. If the answer isn't in your docs, don't let the model improvise.",
    ],
    "rag_augment": [
        "🥋 Sensei: Augment means cite your sources. Clients trust agents that show their homework.",
    ],
    "rag_generate": [
        "🥋 Sensei: Grounded beats clever. A boring accurate reply beats a creative wrong one.",
    ],
    "rag_closing": [
        "🥋 Sensei: RAG for static knowledge. LTM for learned workflows. Use both — they're teammates.",
    ],
}

# Extra witty one-liners — shown occasionally (~40% of iterations)
SENSEI_BONUS = {
    "reflection": [
        "🥋 Sensei whispers: 'Prompt engineering is a tax. Memory is an asset.'",
        "🥋 Sensei whispers: 'If Marco needs a 3-page system prompt again, the playbook failed.'",
        "🥋 Sensei whispers: 'Consulting tip: draw STM vs LTM on a napkin. Clients get it instantly.'",
    ],
    "loop": [
        "🥋 Sensei whispers: 'No tool call? No agent. Just a very confident autocomplete.'",
        "🥋 Sensei whispers: 'Outpost doesn't need magic — it needs PMS + memory + warmth.'",
        "🥋 Sensei whispers: 'The Improve step is where your SaaS moat actually lives.'",
    ],
    "multi": [
        "🥋 Sensei whispers: 'Handler rushes. Critic saves. Memory Updater remembers.'",
        "🥋 Sensei whispers: 'Three agents today. Five tomorrow. Still cheaper than one bad reply.'",
    ],
    "rag": [
        "🥋 Sensei whispers: 'Your cancellation policy is not training data. Index it.'",
        "🥋 Sensei whispers: 'RAG + tools + memory = consulting stack. Sell the trio.'",
    ],
}


def sensei_for(key: str, index: int = 0) -> str:
    """Pick a Sensei comment for the given simulation context."""
    pool = SENSEI.get(key, ["🥋 Sensei: Observe the loop. Memory compounds. Tools act."])
    return pool[index % len(pool)]


def sensei_bonus(context: str = "reflection", chance: float = 0.45) -> str | None:
    """Occasionally return an extra witty Sensei line (or None)."""
    if random.random() > chance:
        return None
    pool = SENSEI_BONUS.get(context, SENSEI_BONUS["reflection"])
    return random.choice(pool)