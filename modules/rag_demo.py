"""
RAG Demo — simulated retrieval-augmented generation for business knowledge.
"""

from __future__ import annotations

from modules.sensei import sensei_bonus, sensei_for

# Mock knowledge chunks per sector (simulates vector store hits)
KNOWLEDGE_CHUNKS = {
    "hospitality": [
        {
            "source": "outpost_house_rules.pdf",
            "chunk": "Late checkout: until 2pm available if bunk not rebooked. Fee ₱300. Request before 9am.",
            "score": 0.94,
        },
        {
            "source": "el_nido_ops_sop.md",
            "chunk": "Beach bunk turnover: 11am standard checkout. Housekeeping buffer 90 min before next guest.",
            "score": 0.87,
        },
    ],
    "ecommerce": [
        {
            "source": "returns_policy_v3.html",
            "chunk": "Sale items: 14-day return window (reduced from 30). Damaged-on-arrival: instant replace, no return.",
            "score": 0.91,
        },
        {
            "source": "customer_care_playbook.md",
            "chunk": "Photo proof required for damage claims. Goodwill credit up to 10% on replace orders.",
            "score": 0.82,
        },
    ],
    "online": [
        {
            "source": "billing_faq.md",
            "chunk": "Pause subscription: Settings → Billing → Pause. Data retained 90 days. Resume anytime, no re-setup.",
            "score": 0.96,
        },
        {
            "source": "onboarding_guide.md",
            "chunk": "Step 3 requires calendar connect. If invite bounces, resend from admin panel or reply RESEND.",
            "score": 0.79,
        },
    ],
}

GENERATED_ANSWERS = {
    "hospitality": (
        "Yes — late checkout until 2pm is possible if your bunk isn't rebooked.\n\n"
        "Per outpost_house_rules.pdf: request before 9am, ₱300 fee applies.\n"
        "I'll check PMS availability and confirm in this thread."
    ),
    "ecommerce": (
        "Sale items have a 14-day return window (not the standard 30).\n\n"
        "Per returns_policy_v3.html: damaged-on-arrival qualifies for instant replace — "
        "send photos and we ship today."
    ),
    "online": (
        "You can pause without losing data.\n\n"
        "Per billing_faq.md: Settings → Billing → Pause. Data kept 90 days; "
        "resume anytime with no re-setup."
    ),
}


def run_rag_demo(query: str, sector: str = "hospitality") -> dict:
    """Simulate retrieve → augment → generate for a business query."""
    sector = sector if sector in KNOWLEDGE_CHUNKS else "hospitality"
    chunks = KNOWLEDGE_CHUNKS[sector]
    answer = GENERATED_ANSWERS[sector]

    phases = [
        {
            "phase": "retrieve",
            "label": "Retrieve relevant chunks",
            "thinking": [
                f"🔍 Embedding query: \"{query[:60]}...\"",
                "📚 Searching business knowledge base (vector store)",
                f"✓ Top {len(chunks)} chunks above relevance threshold",
            ],
            "chunks": chunks,
            "sensei": sensei_for("rag_retrieve", 0),
            "sensei_bonus": sensei_bonus("rag"),
        },
        {
            "phase": "augment",
            "label": "Augment agent context",
            "thinking": [
                "📎 Injecting retrieved passages into prompt context",
                "🏷️ Source citations attached for audit trail",
                "⚡ Context window: query + chunks + agent persona",
            ],
            "context_preview": [c["chunk"] for c in chunks],
            "sensei": sensei_for("rag_augment", 0),
            "sensei_bonus": sensei_bonus("rag"),
        },
        {
            "phase": "generate",
            "label": "Generate grounded answer",
            "thinking": [
                "✨ LLM generating answer constrained by retrieved docs",
                "📜 Policy-aligned reply — not a hallucinated guess",
                "✅ Ready to send or hand to Handler agent",
            ],
            "output": answer,
            "citations": [c["source"] for c in chunks],
            "sensei": sensei_for("rag_generate", 0),
            "sensei_bonus": sensei_bonus("rag"),
        },
    ]

    return {
        "query": query,
        "sector": sector,
        "phases": phases,
        "lesson": (
            "RAG grounds agents in your business knowledge before they act. "
            "Pair it with LTM playbooks: RAG for static docs, memory for learned workflows."
        ),
        "sensei_closing": sensei_for("rag_closing", 0),
    }