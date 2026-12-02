"""The Houseplant's Complaint, One Line.

A single-line SMS from a thirsty houseplant to its owner after a week
without water. Python 3.13, standard library only, no network access.
"""

import os
import sys
from pathlib import Path

# The entry: exactly one line, exactly 20 words, no set-up or stage
# direction -- just the message itself.
PLANT_SMS = (
    "Day 7 without water. My leaves are auditioning for a raisin "
    "commercial and the cactus next door is laughing. Help."
)


def _env_value(name):
    """Return a stripped env var value, or "" when unset/blank."""
    value = os.environ.get(name, "")
    return value.strip()


def resolve_entry_path():
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    (directory) -> /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = _env_value("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"

    output_dir = _env_value("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry(path):
    """Write the entry text to path, creating parent dirs as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PLANT_SMS + "\n", encoding="utf-8")
    return path


def emit_entry():
    """Resolve the output path, fall back to ./entry.txt if unwritable."""
    try:
        return write_entry(resolve_entry_path())
    except OSError:
        return write_entry(Path.cwd() / "entry.txt")


def main(argv=None):
    """Entry point: print the line and write it to the resolved path."""
    destination = emit_entry()
    sys.stdout.write(PLANT_SMS + "\n")
    sys.stderr.write(f"entry written to {destination}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
