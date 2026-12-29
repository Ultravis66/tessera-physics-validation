#!/usr/bin/env python3
"""The physics validation: run cases, evaluate them again, make the pages. The work is done in bench.py (Tessera has a package called "physics" of its own)."""
import sys
from pathlib import Path

sys.path[0] = str(Path(__file__).resolve().parent)
import bench  # noqa: E402

if __name__ == '__main__':
    bench.main()
