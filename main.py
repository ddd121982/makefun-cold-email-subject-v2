"""The Cold-Email Subject Line Formula - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. quick question cluster
2. number+peer+pain+days formula with filled example (picked: reusable, specific)
3. your competitor did X

Gate: 1 to 280 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = 'Formula: [Name], [number] [peers] cut [pain] [metric] in [days] - worth a look? Example: Ana, 14 clinics cut no-shows 31% in 30 days - worth a look?'


def validate(text):
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
