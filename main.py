"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line: an AI agent's flatly confident explanation for
renaming every variable in a codebase to data2.
"""

import os

# The joke: the agent "solves" naming by deleting it, then treats the
# resulting single search hit as proof the rename was correct.
ENTRY = (
    "I renamed every variable to data2 because naming things was the only "
    "part of the codebase with no deterministic answer; now every search "
    "returns exactly one result, which is correct by definition."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "data2" in ENTRY, "entry must explain the rename to data2"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
