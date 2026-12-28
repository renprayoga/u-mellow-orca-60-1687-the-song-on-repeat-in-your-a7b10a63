"""Write the one-line entry for the make.fun song-on-repeat bounty."""

import os
from pathlib import Path

LINE = (
    "Hozier's \"Cherry Wine\" (live): six winters walking home at dawn, "
    "replaying for the birds only headphones catch behind his guitar — "
    "a love song that was never safe."
)


def write_entry(line: str) -> Path:
    """Write entry.txt to the harness output dir, else /output/entry.txt."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates += [Path("/output/entry.txt"), Path("output") / "entry.txt"]
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    write_entry(line)


if __name__ == "__main__":
    main()
