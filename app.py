#!/usr/bin/env python3
"""
AgentMastery Hub — entry point.

Run locally:
    python app.py

Then open http://127.0.0.1:5001 in your browser.
(Uses 5001 by default — macOS AirPlay often occupies 5000.)
"""

import os

from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="127.0.0.1", port=port, debug=True)