"""Write the one-line excuse for eating the last Christmas cookie."""

import os

LINE = (
    "Grandma baked exactly enough without counting me, so I ate the "
    "last cookie rather than be a rounding error."
)


def main() -> None:
    # Gate self-check: one line, 1-120 characters, no surrounding whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip() and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Exactly the line, no trailing newline: the gate counts characters.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
