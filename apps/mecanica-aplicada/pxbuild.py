"""Compacts the PythonExtra sources for the calculator.

px/*.py  ->  pxdist/*.py   (no comments/docstrings, 1-space indent, simple
statements joined with ';'). Every output is checked to have exactly the same
AST as the source, so behaviour cannot change. (.mpy bytecode was tested on the
device: PythonExtra 0.4 cannot import it, so compact source is the best option.)
Usage: python pxbuild.py
"""
import ast
import pathlib
import sys

import build  # reuse drop_docstrings / minify / pack from the stock-Python build

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "px"
OUT = ROOT / "pxdist"


def compact(code):
    nodoc = build.drop_docstrings(code)      # docstrings are removed on purpose
    out = build.pack(build.minify(nodoc))
    if ast.dump(ast.parse(out)) != ast.dump(ast.parse(nodoc)):
        raise ValueError("compactacao mudou o programa")
    return out


def main():
    OUT.mkdir(exist_ok=True)
    tot_in = tot_out = 0
    ok = True
    for p in sorted(SRC.glob("*.py")):
        if p.name.startswith("demo"):
            continue
        code = p.read_text(encoding="ascii")
        try:
            out = compact(code)
        except Exception as e:  # noqa: BLE001
            print("ERRO", p.name, e)
            ok = False
            out = code
        with open(OUT / p.name, "w", encoding="ascii", newline="\n") as f:  # Python 3.9 nao tem newline= em write_text
            f.write(out)
        a, b = len(code.encode()), len(out.encode())
        tot_in += a
        tot_out += b
        print("%-12s %6d -> %6d bytes (%2d%%)" % (p.name, a, b, 100 - 100 * b // a))
    print("TOTAL        %6d -> %6d bytes (%2d%% menos)" % (tot_in, tot_out, 100 - 100 * tot_out // tot_in))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
