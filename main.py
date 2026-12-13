"""Write one home recipe line: a named dish and its single trick."""

from pathlib import Path

LINE = (
    "Mum's tomato egg noodles taste like home when you fold buttery, "
    "just-set eggs through the steaming sauce last \u2014 my brother "
    "called the silky ribbons 'the good clouds'."
)


def write_entry() -> Path:
    """Write the line to /output/entry.txt, with a local fallback."""
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
