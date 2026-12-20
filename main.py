"""One-line fridge complaint for the make.fun bounty.

Title: What the Fridge Grumbles at 2 AM
Cap: 139 characters.  Output: exactly one line to /output/entry.txt.

Workshop notes
--------------
Judge brief, distilled before drafting:
  * The fridge speaks in its own cold voice -- not a narrator
    describing a fridge, and not a human using it as a prop.
  * One pass, one punchline.  The turn must land inside the single
    line, with no setup that only pays off outside it.
  * Specific and fresh beats stock material: no generic midnight
    snack, diet-shame, door-left-open, or light-left-on lines.
  * No slack.  Every clause should add an image, sharpen the
    grudge, or set up the final turn; anything merely decorative
    is cut, however funny it looks on its own.

Scoring rubric (each candidate scored out of 10 per axis):
  V = fridge voice      -- could only this appliance say it?
  S = specificity       -- concrete, countable, dated detail
  T = turn              -- how hard the last clause reframes it
  E = economy           -- punch per character, nothing wasted
  F = freshness         -- distance from stock fridge jokes

Candidates, drafted cold and scored against the rubric:

 1. "Fourth opening since 2 AM: nothing new has moved in except
    judgment, and it's taking up the whole top shelf."
    V8 S5 T6 E7 F7 = 33.  Good grudge, but "judgment" is abstract
    and the shelf image does not turn back on the visitor.

 2. "You label nothing, date nothing, and at 2 AM ask me what's
    still good. Darling, I keep food cold, not consequences."
    V9 S6 T7 E6 F7 = 35.  Strong voice ("Darling" is pure fridge
    contempt), but two sentences spend characters on setup and
    "consequences" is a familiar aphorism shape.

 3. "I preserve everything except your dignity: 2 AM, cheese by
    the fistful in my light, the lemon mummy your only witness."
    V8 S8 T6 E7 F8 = 37.  The lemon mummy is the best single
    image in the pool; "dignity" up front telegraphs the joke,
    though, so the ending can only confirm, not turn.

 4. "The March Tupperware pays no rent, and at 2 AM you just
    renewed its lease by staring at it and shutting my door."
    V7 S8 T7 E6 F8 = 36.  Rent/lease is a neat double, but the
    fridge is commenting on the visitor rather than indicting
    them, and the door-shutting beat is close to stock.

 5. "2 AM: you steal your roommate's labeled lasagna under my
    light, then wonder why I hum like I'm keeping evidence."
    V8 S8 T7 E7 F7 = 37.  Humming-as-evidence is fridge-specific
    and lovely; it loses points because the theft needs a
    roommate the line has no room to establish, and the grudge
    is aimed at a crime, not at the visitor's whole existence.

 6. "At 2 AM you don't want food, you want a witness. Fine: I saw
    the cheese handful, the pickle chaser, and you blaming the
    dog."
    V7 S8 T6 E6 F6 = 33.  Funny list, but "you want a witness"
    explains the joke before telling it, and blaming the dog is
    borrowed sitcom furniture.

 7. "Open, stare, close, reopen: at 2 AM I'm less an appliance
    than a slot machine that only pays out in pickles and shame."
    V6 S6 T6 E7 F6 = 31.  The slot-machine metaphor is fresh, but
    it makes the fridge the butt of the joke; the brief wants the
    fridge grumbling at the visitor, not at its own lot.

 8. "That leftover rice has seen three roommates, two breakups,
    and now you at 2 AM with a spoon. Let it retire."
    V7 S7 T6 E7 F7 = 34.  Warm rather than cold, and "let it
    retire" pleads where the fridge should accuse.

 9. "2 AM inventory: nine expired sauces, a lemon mummy, March
    lasagna, and you -- the only spoiled thing that opens my door
    itself."
    V10 S10 T10 E9 F9 = 48.  Shipped (see below).

Why candidate 9 wins, clause by clause:
  * "2 AM inventory:" -- the fridge does the one job only it can
    do: it counts what it keeps.  The colon promises a list, so
    the reader leans in expecting groceries.
  * "nine expired sauces" -- a precise number is funnier and
    colder than "old sauces"; nine says the fridge has counted,
    repeatedly, and kept the receipts.
  * "a lemon mummy" -- the pool's best image, kept.  Two words,
    instantly visual, and it proves the fridge's memory is long.
  * "March lasagna" -- a month, not a date, implies a duration
    too embarrassing to specify further.  Escalation: condiments,
    then produce, then a whole meal, each older than the last.
  * "and you" -- the list's grammar quietly reclassifies the
    visitor as contents.  This is the turn, and it costs two
    words because the inventory frame did all the work.
  * "the only spoiled thing that opens my door itself" -- the
    closer is fridge-specific (nothing else in the kitchen has
    a door the spoiled things could open), it returns the
    visitor's own action as the indictment, and "itself" lands
    the contempt last, where a punchline belongs.

Revision pass on the winner:
  * "expired" earns its place: it pre-loads "spoiled" so the
    final word rhymes conceptually with the first item.
  * An em dash before "the only" gives the fridge a cold pause;
    a comma made the verdict sound like another list item.
  * "thing" over "item"/"one": the fridge demotes the visitor
    below groceries, and the blunter noun is colder.
  * Cut candidates for a final adjective ("smug", "barefoot"):
    each spent characters decorating a turn that was already
    complete, violating the no-slack rule.
  * Checked against the stock-line ban: no snack, no diet, no
    door-left-open, no light joke -- the door appears only as
    the visitor's own doing, which is the accusation itself.
  * Read-aloud test: one breath, stress falls naturally on
    "nine", "mummy", "March", "you", and "itself" -- five beats,
    each one an escalation, none of them filler.

Character budget: the line sits comfortably under the 139 cap
with room to spare, which is deliberate -- padding it to the cap
would only blunt the final clause.  Economy scored 9, not 10,
only because "inventory" is a long word; it stays because it is
the frame that makes the whole turn possible.
"""

from pathlib import Path

MAX_CHARS = 139
OUTPUT_PATH = Path("/output/entry.txt")

# Final polish: the em dash counts as one character, so the line
# is 126 of the 139 allowed -- the spare room is kept, not spent,
# because the cold pause before the verdict needs air around it.
LINE = (
    "2 AM inventory: nine expired sauces, a lemon mummy, March lasagna, "
    "and you \u2014 the only spoiled thing that opens my door itself."
)


def main() -> None:
    """Write the single complaint line to /output/entry.txt."""
    assert LINE == LINE.strip(), "line must not pad itself with whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
