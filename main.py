"""One-line fridge complaint for the make.fun bounty.

Workshop, weighed against the judge brief (fridge's own cold voice,
a punchline in one pass, specific and fresh over stock snack/diet/
left-open lines, no slack):

- Fourth opening since 2 AM: nothing new has moved in except
  judgment, and it's taking up the whole top shelf.
- You label nothing, date nothing, and at 2 AM ask me what's still
  good. Darling, I keep food cold, not consequences.
- I preserve everything except your dignity: 2 AM, cheese by the
  fistful in my light, the lemon mummy your only witness.
- The March Tupperware pays no rent, and at 2 AM you just renewed
  its lease by staring at it and shutting my door.
- 2 AM: you steal your roommate's labeled lasagna under my light,
  then wonder why I hum like I'm keeping evidence.
- At 2 AM you don't want food, you want a witness. Fine: I saw the
  cheese handful, the pickle chaser, and you blaming the dog.
- Open, stare, close, reopen: at 2 AM I'm less an appliance than a
  slot machine that only pays out in pickles and shame.
- That leftover rice has seen three roommates, two breakups, and
  now you at 2 AM with a spoon. Let it retire.

The shipped line wins because the fridge literally counts what it
keeps (nine expired sauces, a lemon mummy, March lasagna), then the
inventory itself turns: the visitor is the spoiled item, and the
final clause is fridge-specific -- it opens the door itself. One
breath, no setup wasted, grudge intact.
"""

import os

LINE = (
    "2 AM inventory: nine expired sauces, a lemon mummy, March lasagna, "
    "and you \u2014 the only spoiled thing that opens my door itself."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
