"""
Reflection & Self-Improvement Demo engine.

Simulates 2–3 critique iterations showing visible output improvements
and decreasing reliance on verbose prompts.
"""

from __future__ import annotations

SECTOR_HINTS = {
    "hospitality": {
        "policies": ["warm island hospitality tone", "confirm dates before quoting", "mention dive packages"],
        "memory_label": "hostel_ops_memory",
    },
    "ecommerce": {
        "policies": ["empathetic damage apology", "offer replacement before refund", "48h SLA"],
        "memory_label": "support_playbook_memory",
    },
    "online": {
        "policies": ["concise onboarding nudge", "link to video walkthrough", "avoid jargon"],
        "memory_label": "growth_ops_memory",
    },
}

# Sector-specific improved outputs per iteration
IMPROVED_OUTPUTS = {
    "hospitality": [
        "Hi! Thanks for reaching out about your stay.\n\n"
        "I checked our system — we have a beach-view bunk available for your dates "
        "at ₱1,200/night. Shall I hold it for 2 hours while you confirm?",
        "Hi! Great to hear from you — hope you're enjoying El Nido! 🌴\n\n"
        "I checked our PMS: beach-view bunk available for your extension (₱1,200/night). "
        "As a returning guest, I can add tomorrow's sunset kayak trip at 15% off.\n\n"
        "Want me to hold the bunk for 2 hours while you confirm?",
        "[Memory: hostel_ops_memory → extension_request_v2]\n"
        "Hi! Hope El Nido is treating you well 🌴\n"
        "Extension: beach bunk @ ₱1,200/night + returning-guest kayak bundle (15% off). "
        "Holding 2h — reply YES to confirm.\n"
        "— Auto-applied playbook: loyalty_check + activity_upsell",
    ],
    "ecommerce": [
        "Hi — I'm sorry your order arrived damaged.\n\n"
        "I've pulled up order details and can ship a replacement right away. "
        "Would you prefer a new item or a full refund?",
        "Hi — I'm really sorry your order arrived damaged. That's frustrating.\n\n"
        "I've authorized an immediate replacement (no return needed for photos you've sent). "
        "Your new item ships today with 48h delivery. I've also added a 10% credit for the hassle.\n\n"
        "Anything else I can fix while I'm here?",
        "[Memory: support_playbook_memory → damage_claim_v3]\n"
        "Sorry about the damaged item — replacement authorized & shipping today (48h).\n"
        "10% credit applied. No return needed.\n"
        "— Auto-applied playbook: photo_verify → instant_replace + goodwill_credit",
    ],
    "online": [
        "Hey! I noticed you might be stuck on the workspace invite step.\n\n"
        "Try checking spam for the invite email, or I can resend it now. "
        "Want a quick link to our help article for this step?",
        "Hey! Noticed you've been on Step 3 for a bit — totally normal.\n\n"
        "Quick fix: check spam for the workspace invite, or click here for a 90-sec walkthrough "
        "of that screen.\n\n"
        "Want me to resend the invite to your email now?",
        "[Memory: growth_ops_memory → onboarding_stuck_step3]\n"
        "Stuck on Step 3? 90-sec video + invite resend ready.\n"
        "Reply RESEND or watch: [walkthrough_link]\n"
        "— Auto-applied playbook: friction_detect → video_nudge + invite_resend",
    ],
}


def run_reflection_demo(task: str, sector: str = "hospitality") -> dict:
    """Run a multi-iteration reflection simulation."""
    hints = SECTOR_HINTS.get(sector, SECTOR_HINTS["hospitality"])
    memory_label = hints["memory_label"]
    outputs = IMPROVED_OUTPUTS.get(sector, IMPROVED_OUTPUTS["hospitality"])

    draft_v0 = _generate_initial_draft(task, sector)
    critiques = _build_critiques(task, hints["policies"])
    iterations = []

    for i, critique in enumerate(critiques):
        prompt_tokens = [70, 45, 25][i]
        changes = [
            ["Added concrete next step", "Included specific offer/action"],
            ["Brand-appropriate tone", "Policy-compliant offer", "Proactive upsell"],
            [
                f"Encoded pattern to {memory_label}",
                "Compressed prompt — playbook auto-applied",
                "Future similar tasks need ~25% of original prompt tokens",
            ],
        ][i]

        iterations.append(
            {
                "iteration": i + 1,
                "critique": critique["text"],
                "focus": critique["focus"],
                "improved_output": outputs[i],
                "changes": changes,
                "prompt_tokens_needed": prompt_tokens,
            }
        )

    return {
        "task": task,
        "sector": sector,
        "initial_output": draft_v0,
        "initial_prompt_dependency": 95,
        "iterations": iterations,
        "final_output": outputs[2],
        "final_prompt_dependency": 25,
        "memory_label": memory_label,
        "lesson": (
            "After reflection loops, the agent leans on stored procedures and "
            f"'{memory_label}' instead of long system prompts. "
            "Prompt dependency drops as procedural memory grows."
        ),
    }


def _generate_initial_draft(task: str, sector: str) -> str:
    """First-pass output — intentionally generic to show room for improvement."""
    templates = {
        "hospitality": (
            f"Re: {task}\n\n"
            "Thank you for your message. We can help with your request. "
            "Please provide more details and we will get back to you soon."
        ),
        "ecommerce": (
            f"Re: {task}\n\n"
            "We are sorry for the inconvenience. Our team will review your case "
            "and respond within our standard timeframe."
        ),
        "online": (
            f"Re: {task}\n\n"
            "Thanks for reaching out. Please try the steps in our help center. "
            "Let us know if you need further assistance."
        ),
    }
    return templates.get(sector, templates["hospitality"])


def _build_critiques(task: str, policies: list[str]) -> list[dict]:
    """Define 2–3 reflection rounds with specific improvement focus."""
    return [
        {
            "focus": "Specificity & context",
            "text": (
                f"Too generic for '{task}'. Missing concrete next steps, "
                "dates, and personalized details. Add actionable items."
            ),
        },
        {
            "focus": "Policy & tone",
            "text": (
                f"Apply sector policies: {', '.join(policies)}. "
                "Tone should match brand voice, not template-speak."
            ),
        },
        {
            "focus": "Memory encoding",
            "text": (
                "Extract reusable pattern for future similar tasks. "
                "Reduce need for long instructions next time."
            ),
        },
    ]