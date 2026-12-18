"""Write the umbrella's resignation to entry.txt.

The umbrella did not vanish; it resigned, and it has
the service record to justify the decision. Fixed
text, produced identically on every run.
"""

import os

# A formal resignation in three beats: the denial, the
# record and insult, then the better offer.
DENIAL = "I did not vanish, I resigned: "
RECORD = (
    "after 214 storms keeping your hair dry, one gust bent "
    "three of my ribs, you called me 'the cheap one,' "
)
OFFER = "and a taxi offered me a dry seat and respect."
ENTRY_TEXT = DENIAL + RECORD + OFFER  # 178 chars, cap 280


def umbrella_folder():
    """Directory the runner assigned for outputs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = umbrella_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)
    # Round-trip check: what is on disk must be the
    # whole resignation, not a torn-off first half.
    with open(path, encoding="utf-8") as stream:
        saved = stream.read()
    assert saved == ENTRY_TEXT, "resignation was truncated"
    print(f"resignation filed: {len(saved)} characters")


if __name__ == "__main__":
    main()
