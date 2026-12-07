"""One Line, No Mercy — a roast of a messy codebase in a single line.

At most 180 characters, one sentence. The program scores its candidates
the way the brief's judge does: a specific mess a developer would
recognise first, then a sharp turn that lands on the first read, then a
real named flaw instead of a vague insult, then no filler and no second
sentence, then clean phrasing.
"""

import os

CANDIDATES = [
    "Your codebase has a README that says 'see the wiki', a wiki that says 'ask Dave', and Dave left in 2021.",
    "Your codebase runs on 47 TODOs older than your interns, three "
    "utils folders, and one function named final_v2_REAL that the "
    "whole company quietly depends on.",
    "The README says 'easy to extend'; the code says otherwise, in "
    "4,000 lines of copy-pasted if-else that nobody dares to touch.",
    "Your 'temporary' workaround from 2019 now has its own workaround, "
    "a test that asserts true, and seniority over half the team.",
    "Somewhere in here is a function called doStuff2 that handles "
    "payments, auth and emails, and its only documentation is a "
    "comment saying 'sorry'.",
    "Your codebase is not legacy, it is archaeology: every layer is a "
    "different framework, and the newest one is already deprecated.",
    "Git blame says 'fix later' in 2019; it is now load-bearing, "
    "undocumented, and the only thing between prod and a quiet Tuesday.",
    "Your tests all pass because they assert the mock returns what "
    "the mock was told to return; the actual bug has tenure.",
    "This project has more dead code than features, and the dead code "
    "is the only part with comments.",
    "Your architecture diagram is a screenshot of 'works on my "
    "machine', and the machine retired in 2021.",
]

# A human consequence makes the sting ring true: a team, a company, prod.
PEOPLE = ("interns", "team", "company", "prod", "nobody", "everyone",
          "quietly")

# Specific messes a developer recognises on sight.
MESS = ("todo", "utils", "final_v2", "copy-pasted", "if-else",
        "workaround", "asserts true", "dostuff2", "git blame",
        "dead code", "mock", "deprecated", "load-bearing")
# Turns and punch endings: the sting lands on the last words.
PUNCH = ("depends on.", "touch.", "team.", "'sorry'.", "deprecated.",
         "tuesday.", "tenure.", "comments.")
TURNS = (";", ":", "now has", "secretly", "only part", "archaeology")
VAGUE = ("bad code", "messy code", "spaghetti", "terrible", "awful",
         "garbage", "sucks")


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in MESS)      # specific mess first
    points += 3 * sum(w in low for w in PEOPLE)    # someone pays for it
    if text.endswith(PUNCH):
        points += 6                                # sting on last words
    points += 3 * sum(w in low for w in TURNS)     # the turn of phrase
    if text.count(".") > 1 or text.count("!") > 0:
        points -= 12                               # no second sentence
    points -= 8 * sum(w in low for w in VAGUE)     # vague insult, no score
    if "\n" in text:
        points -= 50                               # a single line
    if len(text) > 180:
        points -= 100                              # hard gate
    points -= abs(len(text) - 130) // 20           # dense, not padded
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 180, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
