"""Place this repository's phone line in the make.fun submission directory."""

from pathlib import Path
import os

# Locate the source beside this script, independent of the caller's working directory.
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"

# Use the runner-provided destination, falling back to its standard output path.
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)

def copy_entry(source: Path, destination: Path) -> None:
    """Copy the entry exactly and make the output readable by everyone."""
    destination.write_bytes(source.read_bytes())
    destination.chmod(0o644)


# Preserve the entry's bytes, including its UTF-8 encoding and final newline.
entry_path = output_dir / "entry.txt"
copy_entry(line_path, entry_path)
