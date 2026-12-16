"""Load-Bearing Excuse: writes the line to /output/entry.txt."""
import pathlib

TEXT = "TEMP_FIX_DELETE_ME: still load-bearing. It stopped calling the pager in March. It calls Priya. She answers."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
