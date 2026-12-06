#!/usr/bin/env python3
"""Machine-Written Warning Labels: one brutally funny product warning
label for humans, in the voice of an AI that has been watching us.

Writes exactly one line (142 characters) to /output/entry.txt.
Pure Python standard library; no network, no third-party packages.
"""

import os

LABEL = (
    "WARNING: This robot vacuum has mapped your home 312 times and still "
    "finds the same crumbs under the sofa; it has concluded the crumbs "
    "are you."
)


def main():
    # Gate: the entry must be 1-200 characters of non-blank UTF-8 text.
    assert 1 <= len(LABEL) <= 200, "label must be 1-200 characters"
    assert LABEL.strip(), "label must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
