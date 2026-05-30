from __future__ import annotations

import logging

LOG = logging.getLogger(__name__)

def get_input(filename: str) -> str:
    input: str = ""
    with open(filename, "r") as file:
        for line in file:
            stripped = line.strip()
            if stripped:
                input = stripped
                break
    return input
