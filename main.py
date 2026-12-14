import os
from pathlib import Path

ENTRY = (
    "Understudy Mug Day: Give your favorite mug the day off "
    "and let the weird one hiding in the back play the lead."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
