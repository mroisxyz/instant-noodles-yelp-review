import os
from pathlib import Path

ENTRY = (
    "2 stars: 2:04 a.m., third packet this week, same unwashed mug -- service attentive, ambience "
    "sticky, and I'm not "
    "even dinner, I'm just the warmest excuse you own for not going to bed."
)

MAX_LEN = 199


def render() -> str:
    entry = ENTRY.strip()
    if not entry:
        raise SystemExit("ENTRY is empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("ENTRY must be a single line")
    if len(entry) > MAX_LEN:
        raise SystemExit(f"ENTRY is {len(entry)} characters; the limit is {MAX_LEN}")
    return entry


def main() -> None:
    entry = render()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
