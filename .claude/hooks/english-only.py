#!/usr/bin/env python3
"""Block prompts containing Korean characters. Forces English-only input."""

import json
import re
import sys


def contains_korean(text: str) -> bool:
    """Check if text contains Korean (Hangul) characters."""
    return bool(re.search(r'[\uac00-\ud7a3\u1100-\u11ff\u3130-\u318f\ua960-\ua97f\ud7b0-\ud7ff]', text))


def main():
    raw = sys.stdin.read()
    data = json.loads(raw)
    prompt = data.get("prompt", "")

    if contains_korean(prompt):
        print(
            "\n"
            "  ==========================================\n"
            "  English Only Mode!\n"
            "  ==========================================\n"
            "  Korean detected in your prompt.\n"
            "  Please rewrite it in English.\n"
            "\n"
            "  Tip: Even broken English is fine.\n"
            "  The goal is practice, not perfection!\n"
            "  ==========================================\n",
            file=sys.stderr,
        )
        sys.exit(2)

    sys.exit(0)


if __name__ == "__main__":
    main()
