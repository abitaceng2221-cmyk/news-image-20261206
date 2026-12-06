#!/usr/bin/env python3
"""Write the 6 December 2026 news image to the output directory."""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG")
    if len(data) > 1048576:
        raise ValueError("entry.png exceeds 1 MiB")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
