"""
Knowledge Checks — quiz loading and answer validation.

Quiz content lives in /data/quiz_questions.json for easy editing.
"""

from __future__ import annotations

import json
from pathlib import Path

_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "quiz_questions.json"


def get_quiz() -> dict:
    """Load full quiz payload for the knowledge checks page."""
    with open(_DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


def check_answer(question_id: str, answer_index: int) -> dict:
    """
    Validate a user's answer.

    Returns correctness, explanation, and the correct index.
    """
    quiz = get_quiz()
    question = next(
        (q for q in quiz["questions"] if q["id"] == question_id),
        None,
    )

    if not question:
        return {"error": f"Question '{question_id}' not found."}

    correct_index = question["correct_index"]
    is_correct = answer_index == correct_index

    return {
        "question_id": question_id,
        "correct": is_correct,
        "correct_index": correct_index,
        "explanation": question["explanation"],
        "selected_index": answer_index,
    }