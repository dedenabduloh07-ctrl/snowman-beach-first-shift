#!/usr/bin/env python3
"""Copy the snowman beach-job picture to /output/entry.png."""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "snowman.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
