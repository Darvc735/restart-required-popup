from pathlib import Path

ENTRY = (
    "Restart required to install updates. Yes, now. Yes, during your deadline. "
    "No, we won't say what changed. Yes, your 40 tabs are about to become a memory."
)

def write_entry() -> None:
    """Write the one-line popup to every output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
