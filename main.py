# Wi-Fi Excuse — one line, in the router's own voice, for the make.fun bounty.
import os
import stat
from pathlib import Path

LINE = "I blinked red and played dead until your microwave stopped screaming — with 23 devices yelling at once, I'm a router, not a hostage negotiator."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1..200 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent / "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
