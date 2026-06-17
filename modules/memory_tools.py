"""
Memory & Tools — shared definitions for simulations and reference page.
"""

from __future__ import annotations

import json
from pathlib import Path

_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "memory_tools.json"

# Sector-specific tool call templates for loop explorer
SECTOR_TOOL_CALLS = {
    "hospitality": {
        "perceive": [
            {"name": "hostel_crm", "label": "Hostel CRM", "call": "get_guest_profile(channel='whatsapp')", "result": "Returning guest · loyalty: gold · last stay: 14 days ago", "status": "success"},
            {"name": "kb_policies", "label": "Knowledge Base", "call": "query('extension request SOP')", "result": "3 hits: hold 2h, check PMS, offer activity bundle", "status": "success"},
        ],
        "plan": [
            {"name": "pms_lookup", "label": "PMS / Booking Tool", "call": "check_availability(property='outpost-el-nido', nights=2)", "result": "2 beach-view bunks @ ₱1,200/night", "status": "success"},
        ],
        "act": [
            {"name": "pms_lookup", "label": "PMS / Booking Tool", "call": "hold_bunk(bunk_id='BV-12', duration='2h')", "result": "Hold confirmed · expires 18:42", "status": "success"},
            {"name": "pricing_engine", "label": "Pricing Engine", "call": "apply_bundle('sunset_kayak', discount=0.15)", "result": "Bundle ₱850 → ₱722 for gold tier", "status": "success"},
            {"name": "whatsapp_send", "label": "WhatsApp Send", "call": "send_message(template='extension_offer_v2')", "result": "Delivered ✓", "status": "success"},
        ],
        "reflect": [],
        "improve": [],
    },
    "ecommerce": {
        "perceive": [
            {"name": "order_db", "label": "Order Database", "call": "get_order(#4821)", "result": "Winter jacket L · delivered · 2 photos attached", "status": "success"},
            {"name": "kb_shipping", "label": "Knowledge Base", "call": "query('damaged item policy')", "result": "Photo verify → instant replace if SKU in stock", "status": "success"},
        ],
        "plan": [
            {"name": "inventory_api", "label": "Inventory API", "call": "check_stock(SKU='jacket-winter-L')", "result": "12 units warehouse A", "status": "success"},
        ],
        "act": [
            {"name": "returns_portal", "label": "Returns Portal", "call": "create_replacement(order=#4821, expedited=true)", "result": "Replacement authorized · ships today", "status": "success"},
            {"name": "stripe_refund", "label": "Stripe / Credit", "call": "apply_goodwill_credit(10%)", "result": "Credit €12.40 applied", "status": "success"},
        ],
        "reflect": [],
        "improve": [],
    },
    "online": {
        "perceive": [
            {"name": "analytics", "label": "Product Analytics", "call": "get_funnel_step(user_id, step=3)", "result": "Stuck 8m · no invite click · device: mobile", "status": "success"},
            {"name": "help_kb", "label": "Help Knowledge Base", "call": "search('workspace invite step 3')", "result": "Article + 90-sec video found", "status": "success"},
        ],
        "plan": [
            {"name": "email_api", "label": "Email API", "call": "preview_resend_invite(user@co.com)", "result": "Invite valid · last sent 2h ago", "status": "success"},
        ],
        "act": [
            {"name": "email_api", "label": "Email API", "call": "resend_workspace_invite(user@co.com)", "result": "Sent · inbox + spam check suggested", "status": "success"},
            {"name": "in_app_nudge", "label": "In-App Nudge", "call": "show_walkthrough(video='step3-90s')", "result": "Nudge displayed on screen", "status": "success"},
        ],
        "reflect": [],
        "improve": [],
    },
}


def load_reference() -> dict:
    """Load memory + tools reference content for the info page."""
    with open(_DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def get_tool_calls(sector: str, step: str) -> list[dict]:
    """Tool invocations for a loop step in the given sector."""
    sector_calls = SECTOR_TOOL_CALLS.get(sector, SECTOR_TOOL_CALLS["hospitality"])
    return sector_calls.get(step, [])


def memory_reads_for_step(sector: str, step: str, trigger: str) -> dict:
    """Simulate short-term and long-term memory reads per loop step."""
    stm = {"task": trigger[:100], "step": step, "active": True}
    ltm_reads: list[str] = []

    if step == "perceive":
        ltm_reads = _ltm_before_encode(sector)
    elif step == "plan":
        ltm_reads = [f"SOP: {step} tool order", "Policy: confirm before quote"]
    elif step == "act":
        ltm_reads = ["Tool permissions: approved scopes"]
    elif step == "reflect":
        ltm_reads = ["Past outcomes: 12 similar cases", "Quality rubric v2"]
    elif step == "improve":
        ltm_reads = ["Reflection notes from this session"]

    return {"short_term": stm, "long_term_reads": ltm_reads}


def _ltm_before_encode(sector: str) -> list[str]:
    labels = {
        "hospitality": ["hostel_ops_memory: (empty — no playbook yet)", "CRM: guest history cache"],
        "ecommerce": ["support_playbook_memory: generic_damage_v1", "Policy KB: 48h SLA"],
        "online": ["growth_ops_memory: onboarding_faq_index", "Churn signals: step3 threshold 5m"],
    }
    return labels.get(sector, labels["hospitality"])