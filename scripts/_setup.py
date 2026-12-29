"""Import this first, so the scripts find the package in src/ without installing it. (given)"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
