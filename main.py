"""One-star review, written by the cat.

Writes the fixed 20-word entry to /output/entry.txt with no trailing
newline, then reads the file back and checks it byte for byte.
"""

import os
from pathlib import Path

ENTRY = "One star. My office is a laptop on a bed, the food bowl stays half empty, he types during naps."
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_WORDS = 20
EXPECTED_BYTES = 95


def main() -> None:
    # The entry must be present and exactly as submitted: no padding
    # around it and no line breaks hiding inside it.
    assert ENTRY, "entry must not be empty"
    assert ENTRY == ENTRY.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "entry must be a single line: found a newline character "
        f"('\\n' present: {'\n' in ENTRY}, '\\r' present: {'\r' in ENTRY})"
    )

    # Word count and byte length are part of the submission spec.
    words = ENTRY.split()
    assert len(words) == EXPECTED_WORDS, (
        f"entry must contain exactly {EXPECTED_WORDS} words, found {len(words)}"
    )
    encoded = ENTRY.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, (
        f"entry must be exactly {EXPECTED_BYTES} UTF-8 bytes, found {len(encoded)}"
    )

    # Write the raw bytes so no newline is ever appended.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(encoded)

    # Read the file back and compare every byte against the entry.
    round_tripped = OUTPUT_PATH.read_bytes()
    assert round_tripped == encoded, "entry.txt on disk does not match the entry byte for byte"
    assert len(round_tripped) == EXPECTED_BYTES, (
        f"entry.txt must be exactly {EXPECTED_BYTES} bytes, found {len(round_tripped)}"
    )

    os.chmod(OUTPUT_PATH, 0o644)

    print(f"verified: {OUTPUT_PATH} holds {len(round_tripped)} bytes, {len(words)} words")
    print(ENTRY)


if __name__ == "__main__":
    main()
