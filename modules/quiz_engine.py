"""
Knowledge Checks — quiz loading, validation, and fun instant feedback.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "quiz_questions.json"

FUN_CORRECT = [
    "🎯 Nailed it! Your consulting clients would trust this answer.",
    "✨ Correct! You're thinking like an agent architect, not a chatbot installer.",
    "🚀 Yes! That one's going in your client workshop slides.",
    "🏆 Bingo! Marco, Nina, and Dex are impressed (they told me).",
]

FUN_WRONG = [
    "😅 Not quite — but this is exactly why agents need reflection loops!",
    "🤔 Close! Review the Loop Explorer and try again.",
    "📚 Good miss — this distinction matters in client meetings.",
    "🪞 Wrong answer detected. Activating reflection mode... try once more!",
]


def get_quiz() -> dict:
    """Load full quiz payload for the knowledge checks page."""
    with open(_DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def check_answer(question_id: str, answer_index: int) -> dict:
    """Validate answer and return explanation + fun instant feedback."""
    quiz = get_quiz()
    question = next(
        (q for q in quiz["questions"] if q["id"] == question_id),
        None,
    )

    if not question:
        return {"error": f"Question '{question_id}' not found."}

    correct_index = question["correct_index"]
    is_correct = answer_index == correct_index

    # Question-specific reactions override generic pool
    if is_correct:
        fun_msg = question.get("fun_correct") or random.choice(FUN_CORRECT)
    else:
        fun_msg = question.get("fun_wrong") or random.choice(FUN_WRONG)

    return {
        "question_id": question_id,
        "correct": is_correct,
        "correct_index": correct_index,
        "explanation": question["explanation"],
        "selected_index": answer_index,
        "fun_feedback": fun_msg,
        "sector": question.get("sector", "general"),
        "correct_option": question["options"][correct_index],
    }