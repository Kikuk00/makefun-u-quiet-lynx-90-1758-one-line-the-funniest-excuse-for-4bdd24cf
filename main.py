"""One Line: The Funniest Excuse for Being Late to Work.

Joke craft: a manager-sayable apology with a miniature hostage
negotiation inside it. A specific time (8:05) and duration
(20 minutes) make it believable; the rent line reframes the cat
as a co-tenant with bargaining power.
"""

import os

# "Half the rent" makes her a roommate, not a pet, which is why the
# negotiation took 20 minutes instead of ending at the first treat.
LINE = (
    "Sorry I'm late: at 8:05 my cat sat on my car keys and "
    "negotiated treats for 20 minutes, like she pays half the rent here."
)

assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
