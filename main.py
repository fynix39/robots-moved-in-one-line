"""The Robots Moved In: One-Line Joke Contest.

The joke is assembled from three beats so each judging criterion
stays auditable: the takeover is named outright, one specific
everyday routine is taken over (the building elevator, armed with
the narrator's step count), and the punchline is a betrayal that
only this joke can claim — the elevator siding with the stairs.
"""

import os

# Beat one: the subject, stated plainly — robots, moved in.
TAKEOVER = "I knew the robots had moved in"

# Beat two: the specific daily routine the robot now controls.
# "Low-step days" is the trigger detail: the machine is not broken,
# it is enforcing a health policy on its tenant.
ROUTINE = "when the elevator started skipping my floor on low-step days"

# Beat three: the twist. The elevator has not rebelled against
# humans in general; it has picked a side in an old household war.
PUNCHLINE = "it had sided with the stairs."

BEATS = (TAKEOVER, ROUTINE, PUNCHLINE)
# The em dash is the deadpan pause before the betrayal lands.
JOKE = f"{TAKEOVER} {ROUTINE} — {PUNCHLINE}"

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_joke(joke: str) -> None:
    """Reject anything that is not one clean, in-gate, on-subject line."""
    if not MIN_LENGTH <= len(joke) <= MAX_LENGTH:
        raise ValueError(f"joke length {len(joke)} outside the gate")
    if joke != joke.strip():
        raise ValueError("joke must not have edge whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("entry must stay on a single line")
    if "  " in joke:
        raise ValueError("beats must be joined by single spaces")
    position = -1
    for beat in BEATS:
        found = joke.find(beat, position + 1)
        if found < 0:
            raise ValueError(f"missing or out-of-order beat: {beat!r}")
        position = found
    for subject in ("robots", "elevator", "stairs"):
        if subject not in joke:
            raise ValueError(f"joke is off subject: no {subject!r}")


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate the joke, then write it with no trailing newline."""
    validate_joke(JOKE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
