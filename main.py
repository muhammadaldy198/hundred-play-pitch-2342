from pathlib import Path

# Writes the four-line pitch to the required output file.

PITCH = """Name: Ten-Second Ghost Crew
Hook: Rob a clockwork bank by getting caught on purpose, because every failed run returns as a ghost repeating your last ten seconds.
Core loop: Sprint past a guard, yank a lever, and get caught; next run, your ghost yanks it again while you slip through the vault door, then a third ghost stands on the alarm bell.
Why replay: Vault layouts, patrols, and lever order shuffle nightly, but your clumsy ghosts are the real puzzle: each near-miss becomes a teammate, and clearing a vault with fewer ghosts begs another attempt.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
