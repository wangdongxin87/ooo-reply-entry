"""The Funniest One-Line Out-of-Office Auto-Reply.

Draft thinking: most away messages are polite fiction about limited
access to email. The honest version admits nobody is watching, then
gives the sender a useless emergency protocol. Specificity sells it:
plants, optimism, and quiet panic are details anyone who has left an
inbox unattended will recognize.
"""

import os

# Final: the quoted corporate lie, the honest translation, and a
# closing protocol that helps absolutely no one.
LINE = (
    "I'm out of office with 'limited access to email' — meaning "
    "none. My inbox is monitored by nobody, my plants are "
    "watered by optimism. Emergencies: panic quietly."
)

MAX_CHARS = 200


def main() -> None:
    # Normalize whitespace so the entry is exactly one clean line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
