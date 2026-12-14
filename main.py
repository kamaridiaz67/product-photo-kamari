#!/usr/bin/env python3
"""The Product Photo Prompt Formula. Writes entry to /output/entry.txt."""
import os
LINE = "Template: 'Studio photo of [product] on [background], [angle], softbox left, rim light right, 85mm, f/8, true color, sharp label, no hands, no text.' Example: ceramic mug, warm beige backdrop, three-quarter angle, steam curl, soft shadow."
def main():
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE) <= 1000
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
