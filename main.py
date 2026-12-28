"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = "Until you stop aiming the humidifier straight at my speaker grille, your 6:20 commute is canceled."
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
