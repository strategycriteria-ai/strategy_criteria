"""Package the skill and its references as one plain-text chat attachment."""

from __future__ import annotations

import argparse
from pathlib import Path

from validate import DOMAINS, INDEX, LAY_PATH, LICENSE, NOTICE, OUTPUT_FORMATS, ROOT, SKILL


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=ROOT.parent / "strategy-is-criteria.txt")
    output = parser.parse_args().output.resolve()
    if output.is_relative_to(ROOT) or output.suffix != ".txt":
        parser.error("Choose a .txt file outside the skill folder.")

    sources = (SKILL, LAY_PATH, OUTPUT_FORMATS, INDEX, *DOMAINS, LICENSE, NOTICE)
    parts = [
        "Strategy Is Criteria — chat edition\n"
        "Start with SKILL.md, including its Output format section. Its relative links refer to sections of this same file. "
        "Look up only the references needed for the question. "
        "If a required section is unavailable, ask for it instead of guessing."
    ]
    for path in sources:
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            parser.error(f"Expected a local source file: {path.name}")
        body = path.read_text(encoding="utf-8")
        parts.append(f"=== {path.relative_to(ROOT).as_posix()} ===\n{body}")
    try:
        with output.open("x", encoding="utf-8", newline="\n") as file:
            file.write("\n\n".join(parts))
    except FileExistsError:
        parser.error(f"{output} already exists. Choose a new filename.")
    print(output)


if __name__ == "__main__":
    main()
