#!/usr/bin/env python3
"""Carry the phone's last words from the bundle to the output directory."""

import os

NAME = "entry.txt"


def _read_entry():
    base = os.path.dirname(os.path.realpath(__file__))
    with open(os.path.join(base, NAME), "rb") as handle:
        payload = handle.read()
    if not payload or b"\x00" in payload:
        raise ValueError("entry payload is empty or contains NUL bytes")
    return payload


def _write_output(payload):
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, NAME)
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


def main():
    _write_output(_read_entry())


if __name__ == "__main__":
    main()
