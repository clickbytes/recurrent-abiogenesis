#!/usr/bin/env python3
"""Entry point for the query CLI. See tools/life.py.

    python life.py stat
    python life.py show 3.3
    python life.py diff v3.1
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import life  # noqa: E402

if __name__ == "__main__":
    sys.exit(life.main(sys.argv[1:]))
