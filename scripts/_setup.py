"""Lets the scripts find the package in src/ without installing it. Import it first. (Provided)"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
