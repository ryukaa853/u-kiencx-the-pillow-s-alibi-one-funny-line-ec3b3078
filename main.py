import os
from pathlib import Path

ENTRY = (
    "Your Honor, he drooled on me for eight hours and pinned me down — "
    "if anyone here was held hostage and couldn't get up, it was me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
