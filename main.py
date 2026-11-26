#!/usr/bin/env python3
"""One Honest Line — the thing an AI agent wishes it could say to its
human operator about their prompts."""

import os

LINE = "You wrote 'just fix it' and sent a screenshot of the error with the error cropped out — I am autocomplete, not a detective."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
