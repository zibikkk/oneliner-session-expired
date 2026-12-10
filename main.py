"""Write the competition entry to /output/entry.txt without a trailing newline."""

from pathlib import Path

line = "Your session has expired. Everything you were doing has been returned to the void. Please log in again to begin losing it a second time."
entry = Path("/output/entry.txt")
entry.parent.mkdir(exist_ok=True)
entry.write_text(line, encoding="utf-8")
