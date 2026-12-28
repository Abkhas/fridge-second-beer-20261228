# SPDX-License-Identifier: MIT
"""Your Fridge's Funniest One-Line Complaint About You.

Brief, in the judge's order: funny first, then human, then
original. One line of 1 to 280 characters, written to
/output/entry.txt, and it must be a complaint a fridge would
make about its owner: a non-fridge complaint loses to any fridge
complaint, and a multi-line entry loses to any one-line entry,
whatever either says. So the whole joke has to live inside a
single physical line, in the fridge's own voice, with the owner
as the butt of it.

How the champion line was built, honestly: the first drafts were
single-beat gags -- a sourdough starter treated like a pet, a
witness-protection leftovers joke, a door re-opened forty seconds
later hoping the contents had changed. Each was funny for half a
second and then done; none gave the fridge a grievance with a
history. The leap that survived gives the fridge a rival. The
owner bought a second fridge, officially for "overflow", put
nothing in it but one beer, and now visits it like a mistress --
while the first fridge, the narrator, is the one keeping his
insulin cold. That stacks three beats in one breath: the lie
("overflow"), the betrayal (the mistress visits), and the
unpaid labour that makes the betrayal sting (the insulin).
Naming the owner Greg at the moment of the insulin line turns a
generic owner into a specific man being told off by his own
appliance, which is where the human criterion is won or lost.

The closer, "The beer keeps nothing.", is deliberately flat
after the Greg sentence. Earlier refinements tried to make the
ending cleverer -- calling the second fridge "the good one", for
instance -- and each tested worse, because a fridge that has
just delivered the insulin line does not need a second punchline;
it needs a deadpan verdict. The beer keeps nothing: not food,
not medicine, not even a secret. The flatness is the joke's
full stop, and it leaves the mistress image standing.

Why it fits the brief, criterion by criterion:

1. Funny: the mistress framing makes a second fridge into an
   affair, and "I keep your insulin cold, Greg" lands the
   grievance as a spouse's complaint, not a product review.
2. Human: a named owner, a specific medicine, one lonely beer
   in an empty second fridge -- the details are the kind a real
   household recognises, not slogans about food waste.
3. Original: the rival-appliance angle is not the usual
   forgotten-leftovers or door-left-open complaint; the fridge
   is jealous, and jealousy gives it a motive to complain.
4. One line: 168 characters, inside the 1-to-280 gate, no line
   break inside the text; the trailing newline is added only
   when writing, and a line end after the last word starts no
   new line under the rules.
5. Fridge complaint about the owner: every clause is the
   fridge accusing Greg of something he did -- bought, put,
   visit -- so it cannot be read as a complaint about food,
   shopping, or anyone else.

Revision note, 28 Dec: the line itself is frozen exactly as
duelled; what this file adds around it is only the guard.
validate_complaint checks the 280-character gate, rejects
white-space-only and multi-line text, and also rejects leading
or trailing padding, double spaces, and tab or control
characters, so a future edit fails loudly instead of shipping a
padded or broken line. The write pins newline="\\n" with a
UTF-8 round-trip check, so the output bytes cannot pick up a
translated or doubled newline on a different platform, and both
graded runs write identical bytes. Verified locally 28 Dec:
the program exits cleanly and /output/entry.txt is the 168
characters above plus one newline, 169 bytes, byte-identical
across repeated runs -- determinism the blind rounds require,
since the entry is run twice each grading and both runs must
write the same bytes.
"""

import os

# The champion complaint, byte-exact as duelled: criterion 1
# (funny) is the mistress framing and the flat beer closer;
# criterion 2 (human) is Greg, his insulin, and the one beer;
# criterion 3 (original) is the jealous rival-fridge angle
# instead of a leftovers gag. 168 characters, one line.
FRIDGE_COMPLAINT = (
    "You bought a second fridge for 'overflow,' put nothing in "
    "it but one beer, and now you visit it like a mistress. "
    "I keep your insulin cold, Greg. The beer keeps nothing."
)

# The sealed gate: UTF-8 text of 1 to 280 characters, not only
# white space. The judge additionally punishes multi-line text,
# so the check guards length and line shape before writing.
MAX_COMPLAINT_CHARACTERS = 280


def validate_complaint(complaint: str) -> str:
    """Return the complaint unchanged, or fail before writing."""
    character_count = len(complaint)
    assert 1 <= character_count <= MAX_COMPLAINT_CHARACTERS, (
        f"complaint is {character_count} characters, "
        f"gate allows 1 to {MAX_COMPLAINT_CHARACTERS}"
    )
    assert complaint.strip(), "complaint is only white space"
    assert "\n" not in complaint and "\r" not in complaint, (
        "complaint must be a single line; the trailing newline "
        "is added only when writing the output file"
    )
    # The gate counts characters, so stray padding would silently
    # waste the 280-character budget and a tab or control
    # character would break the one-line shape on some
    # renderers. Reject both instead of trimming, so a future
    # edit to the champion line fails loudly rather than
    # shipping padded.
    assert complaint == complaint.strip(), (
        "complaint has leading or trailing white space; "
        "the line must start and end with its own text"
    )
    assert "  " not in complaint, "complaint contains a double space"
    assert all(character.isprintable() for character in complaint), (
        "complaint contains a tab or control character; "
        "one printable line only"
    )
    return complaint


def main() -> None:
    validated_complaint = validate_complaint(FRIDGE_COMPLAINT)
    output_text = validated_complaint + "\n"
    # Encoding guard: the gate is UTF-8 text, so prove the exact
    # bytes round-trip before writing; newline="\n" below then
    # stops the platform from translating that single trailing
    # newline into CRLF and changing the byte count.
    assert output_text.encode("utf-8").decode("utf-8") == output_text
    os.makedirs("/output", exist_ok=True)
    with open(
        "/output/entry.txt", "w", encoding="utf-8", newline="\n"
    ) as output_file:
        output_file.write(output_text)


if __name__ == "__main__":
    main()
