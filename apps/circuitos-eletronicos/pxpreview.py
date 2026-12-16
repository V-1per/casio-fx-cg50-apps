"""Renders screens of the PythonExtra programs with the PC emulator.

Usage: python pxpreview.py <module> <outdir> <key> [<key> ...]
Each dupdate() becomes outdir/NN.png. Keys use emulator names
(UP, DOWN, LEFT, RIGHT, EXE, EXIT, F1..F6, 0-9, DOT, DIV, ADD, ...).
"""
import importlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "pxemu"))
sys.path.insert(0, str(ROOT / "px"))

import gint  # noqa: E402  (the emulator)


def run(module, keys):
    gint.reset()
    gint.feed(*keys)
    mod = importlib.import_module(module)
    try:
        mod.main()
    except gint.OutOfKeys:
        pass
    return gint.frames


if __name__ == "__main__":
    module, outdir, keys = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3:]
    outdir.mkdir(parents=True, exist_ok=True)
    for f in outdir.glob("*.png"):
        f.unlink()
    frames = run(module, keys)
    for i, fr in enumerate(frames):
        fr.resize((gint.DWIDTH * 2, gint.DHEIGHT * 2)).save(outdir / ("%02d.png" % i))
    print(len(frames), "ecras em", outdir)
