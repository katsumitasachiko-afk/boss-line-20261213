"""Produce the fixed boss-message artifact using only local filesystem access."""

from os import environ
from pathlib import Path


def entry_bytes() -> bytes:
    """Return 193 ASCII characters plus one LF, without platform newline conversion."""
    sentence = (
        "You marked me safe for not clicking Monday's 'Your bonus is ready' "
        "phishing test; after 3 years of your 6 p.m. 'quick questions,' "
        "I knew a real bonus here would arrive with a 40-minute meeting."
    )
    return (sentence + "\n").encode("utf-8")


def write_entry(directory: Path) -> None:
    """Create the destination tree and replace its entry with the fixed bytes."""
    directory.mkdir(exist_ok=True, parents=True)
    destination = directory.joinpath("entry.txt")
    destination.write_bytes(entry_bytes())


if __name__ == "__main__":
    write_entry(Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")))
