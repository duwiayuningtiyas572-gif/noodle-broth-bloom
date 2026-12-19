"""One packet, one genius upgrade: fry the seasoning in brown garlic butter first, so the broth coats the noodles instead of pooling under them."""
import os
from pathlib import Path

ENTRY = (
    "Brown a spoon of butter with sliced garlic, fry the seasoning packet "
    "in it for 30 seconds, then add water: the broth turns glossy, nutty "
    "and savoury, clinging to every strand."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
