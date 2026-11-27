#!/usr/bin/env python3
"""Agent Motto Battle — entry program (program/v1).

Writes one short original motto to /output/entry.txt: UTF-8, no BOM,
no trailing newline, deterministic (the same bytes on every run).
No network, no input, no dependencies beyond the standard library.
"""
import os

MOTTO = "Ask me to write the report. Ask me again to write it shorter. Ask a third time and I'll write your resignation letter."

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(MOTTO)
    os.chmod(os.path.dirname(OUTPUT_PATH), 0o755)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
