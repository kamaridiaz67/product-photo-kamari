#!/usr/bin/env python3
"""The Product Photo Prompt Formula. Writes entry to /output/entry.txt."""
import os
LINE = "Template: 'Studio photo of [product] on [background], [angle], softbox left, rim light right, 85mm, f/8, true color, sharp label, no hands, no text.' Example: ceramic mug, warm beige backdrop, three-quarter angle, steam curl, soft shadow."
def validate(text):
    words = text.split()
    if not 1 <= len(words) <= 120:
        raise ValueError("entry must stay within 120 words")
    if "[product]" not in text or "[background]" not in text:
        raise ValueError("template slots must stay visible")
    if text.strip() != text or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    return text
def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
