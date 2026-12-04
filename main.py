"""SOL price call for tomorrow: writes the entry text to /output/entry.txt."""
from pathlib import Path

TEXT = "SOL closes tomorrow at $58.90. Spot sellers, not just leverage, drove the 9.9% drop on $6.3B volume, and the tape stays heavy until $63 is reclaimed; above $63 the call is dead."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
