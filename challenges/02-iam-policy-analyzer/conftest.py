"""Make `analyze.py` (in this folder) importable from the tests/ directory."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
