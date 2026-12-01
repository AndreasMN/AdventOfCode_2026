import os, sys
from pathlib import Path

parrent_dir = Path(__file__).resolve().parent.parent
if str(parrent_dir) not in sys.path:
    sys.path.insert(0, str(parrent_dir))

