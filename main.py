"""Subject-line formula: swap the brackets, keep the shape.

Rejected: 'quick question' (dead), competitor bait (spam).
Kept: a bracket formula plus a filled example carrying
proof numbers, 14 clinics and 31 percent in 30 days.
Under 40 words in total; the gate allows 280 characters.
"""

import os

SLOTS = ("[Name]", "[number]", "[peers]", "[pain]",
         "[metric]", "[days]")

# The example must read like a subject a stranger opens.
FORMULA = (
    "Formula: [Name], [number] [peers] cut [pain] [metric] "
    "in [days] - worth a look? Example: Ana, 14 clinics cut "
    "no-shows 31% in 30 days - worth a look?"
)


def audit_formula(text):
    assert len(text.split()) < 40, len(text.split())
    assert len(text) <= 280, len(text)
    for slot in SLOTS:
        assert slot in text, slot
    assert "14 clinics" in text and "31%" in text
    return text


def file_it(text):
    directory = "/output"
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        directory = "./output"
        os.makedirs(directory, exist_ok=True)
    location = os.path.join(directory, "entry.txt")
    with open(location, "w", encoding="utf-8") as sink:
        sink.write(text)
    return location


if __name__ == "__main__":
    entry = audit_formula(FORMULA)
    print(entry)
    # Revised: count the brackets a sender must fill.
    print(len(entry.split()), "words,", len(SLOTS),
          "slots, saved:", file_it(entry))
