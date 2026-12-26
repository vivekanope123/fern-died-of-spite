"""The Fern Died of Spite: one sentence, 200 characters max.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Judge order: on-subject houseplant excuse for dying while the
owner was on holiday, laugh-out-loud surprise, the plant's own
petty/wounded voice (water, sunlight, neglect), one clean fast
sentence, fresh specific wording over stock plant puns.
Drafts are scored in that order. The winner stacks three
specific neglects -- the plastic fern watered twice, curtains
never opened, holiday bragging relayed to a dying plant -- and
lands on spite plus the leaf pointing at the suitcase, so the
plant reads as a witness giving evidence, not a pun delivery.
"""

import os

# (line, on_subject, laugh, plant_voice, single_sentence, fresh)
DRAFTS = [
    (
        "You left me with a sitter who watered the plastic fern "
        "twice, never opened my curtains, and read me your beach "
        "captions, so I died out of spite with one leaf still "
        "pointing at your suitcase.",
        5, 5, 5, 5, 5,
    ),
    (
        "In my defence, you went on holiday, left me with your "
        "cousin who watered the fake plant, and came home tanned "
        "asking why I looked thirsty.",
        5, 4, 4, 5, 4,
    ),
    (
        "You told the sitter I was low maintenance, so she "
        "watered the plastic fern, shut my curtains for a "
        "heatwave, and I died politely so one of us would get "
        "noticed.",
        5, 4, 5, 5, 4,
    ),
    (
        "Sorry I died while you were away, but even a houseplant "
        "needs water, sunlight and a little love.",
        5, 1, 2, 5, 1,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    assert line.endswith(".") and line.count(".") == 1
    # Specificity guard: every neglect and the spite landing
    # must survive any future edit, or the joke goes generic.
    for marker in ("plastic fern", "curtains", "beach captions",
                   "spite", "suitcase"):
        assert marker in line, marker
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
