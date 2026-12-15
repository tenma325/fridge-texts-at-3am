"""The Fridge Texts at 3AM - one message, sent at the worst hour.

If a fridge could text at three in the morning, it would not
send a greeting. It would send the bill for the whole night:
the milk abandoned on the counter, the cheese quietly ageing
in the dark, and the long minute someone stood in its light
staring at the shelves as if answers were kept next to eggs.

This entry leans into that witness role. The fridge is not a
mascot and not a poet; it is tired appliance staff with perfect
memory and no days off, so its complaints arrive dry, specific,
and in one breath, because a second message would be needy.

The closing turn is the whole joke's hinge. After listing what
it endured, the fridge does not ask for thanks or repairs. It
asks only for the door to be closed, a tiny request that lands
because everyone reading it has been the person holding it open.
"""

from pathlib import Path

ENTRY = (
    "It's 3 a.m. - you left the milk on the counter again, the cheese "
    "is ageing faster than your life choices, and I'm not a nightlight, "
    "so close the door."
)


def fridge_text_stays_in_voice(line: str) -> bool:
    """Check the text really sounds like the fridge sending it.

    A generic joke about food would not pass here. The line has
    to name the hour, call out the milk left on the counter, and
    end with the fridge's own small demand about the door, all
    inside a single line with no extra messages after it.
    """
    return (
        line.count("\n") == 0
        and "3 a.m." in line
        and "milk on the counter" in line
        and "close the door" in line
    )


def fridge_texts_signature(line: str) -> str:
    """Build a short signature from the entry's length and word count.

    The signature keeps the fridge's own shorthand: the hour it
    sent the text, how many words it managed at 3 a.m., and how
    many characters it spent doing so, joined into one compact
    label that could sit under the message like a read receipt.
    """
    words = len(line.split())
    chars = len(line)
    return f"fridge@3am:{words}w/{chars}c"


def door_was_left_open(line: str) -> bool:
    """Return True when the line ends with the fridge's door demand.

    The whole text builds towards one small, needy request, so
    checking the ending separately keeps that punchline intact
    if the opening of the line is ever reworded later.
    """
    return line.rstrip(".").endswith("close the door")


def count_midnight_grievances(line: str) -> int:
    """Count how many after-midnight grievances the fridge raises.

    The forgotten milk, the ageing cheese, and being used as a
    nightlight are three separate complaints; a fridge that has
    been awake all night should manage to raise all three in
    the one text it finally decides to send.
    """
    markers = ("milk on the counter", "cheese", "nightlight")
    return sum(1 for marker in markers if marker in line)


def main() -> None:
    # One text only: the fridge sends it, prints it, and goes quiet again.
    assert fridge_text_stays_in_voice(ENTRY), "the text must stay in the fridge's voice"
    assert door_was_left_open(ENTRY), "the text must end by asking for the door back"
    assert count_midnight_grievances(ENTRY) == 3, "all three grievances must survive"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
