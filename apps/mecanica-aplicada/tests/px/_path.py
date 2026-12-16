import pathlib
import sys

_R = pathlib.Path(__file__).resolve().parents[2]
for _p in (_R / "pxemu", _R / "px"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
