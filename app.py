#!/usr/bin/env python3
"""
AgentMastery Hub — entry point.

Run locally:
    python app.py

Then open http://127.0.0.1:5000 in your browser.
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True enables auto-reload during development
    app.run(host="127.0.0.1", port=5000, debug=True)