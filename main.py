#!/usr/bin/env python3
"""Save the Oversalted Soup: write the rescue plan to entry.txt."""
import os
from pathlib import Path

ENTRY = """1. Minutes 0-2: Ladle one-third of broth, about 4 cups (1 litre), into a jar; cool, then freeze as seasoning stock; waste nothing.
2. Add 4 cups hot unsalted water, 1 rinsed can beans, and 1 cup frozen peas. Simmer.
3. Simmer 8 minutes, stirring twice. Taste. Still too salty? Swap 2 cups broth for 2 cups water; simmer 3 minutes.
4. Off heat, stir in 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, 1 tablespoon butter or olive oil. Wait 1 minute, taste, adjust lemon.
5. Serve over plain rice, noodles, or bread.
Why: Replacing salty broth with unsalted liquid and food truly dilutes salt; acid, sugar, and fat only soften its bite.
"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
