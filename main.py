"""Place the sealed vacuum bio where the grader expects it."""

from os import chmod, environ
from pathlib import Path

SOURCE_NAME = "entry.txt"


def _read_entry():
    here = Path(__file__).resolve().parent
    payload = (here / SOURCE_NAME).read_bytes()
    if not payload.strip():
        raise ValueError("entry.txt holds no text")
    return payload


def _place(payload):
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    out_file = folder / SOURCE_NAME
    out_file.write_bytes(payload)
    chmod(out_file, 0o644)
    if out_file.stat().st_size != len(payload):
        raise OSError("output entry.txt is incomplete")


def run():
    _place(_read_entry())


if __name__ == "__main__":
    run()
