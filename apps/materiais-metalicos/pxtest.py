"""Tests for the PythonExtra programs (px/) using the PC gint emulator.

For every chapter module px/mmN.py (and any module given on the command line):
- every theory page and every problem page renders without errors, and no
  text line is wider than the screen;
- every calculator form computes with sample inputs without crashing
  (errors must be shown as "!..." lines, never raise);
- unit tests in tests/px/test_*.py pass (math checked against the slides).
Usage:  python pxtest.py            (all)
        python pxtest.py c08 c09    (only these modules + all unit tests)
"""
import importlib
import pathlib
import sys
import unittest

import os

ROOT = pathlib.Path(__file__).parent
PXDIR = ROOT / os.environ.get("PXDIR", "px")   # PXDIR=pxdist tests the compacted files
sys.path.insert(0, str(ROOT / "pxemu"))
sys.path.insert(0, str(PXDIR))
sys.path.insert(0, str(ROOT / "tests" / "px"))

import gint  # noqa: E402
import mal as cel   # noqa: E402

SAMPLES = [["1", "2"], ["4", "DOT", "7", "F1"], ["3", "3", "0"], ["1", "0"], ["2", "2"], ["5"]]


def check_text(errors, where, txt):
    n = (gint.DWIDTH - 12) // cel.CW
    for line in cel.wrap(txt, n):
        if cel.tw(line) > n * cel.CW:
            errors.append("%s: linha larga demais %r" % (where, line))
    try:
        txt.encode("ascii")
    except UnicodeEncodeError:
        errors.append("%s: caractere nao-ASCII (usa so ASCII ate confirmarmos a fonte)" % where)


def run_keys(fn, keys):
    gint.reset()
    gint.feed(*keys)
    try:
        fn()
    except gint.OutOfKeys:
        pass


def smoke(name):
    errors = []
    mod = importlib.import_module(name)
    teo = getattr(mod, "TEORIA", [])
    pr = getattr(mod, "PR", [])
    calc = getattr(mod, "CALC", [])
    for i, (t, d, txt) in enumerate(teo):
        check_text(errors, "%s TEORIA %d" % (name, i), txt)
        try:
            run_keys(lambda: cel.pages("T", teo, i), [])
        except Exception as e:  # noqa: BLE001
            errors.append("%s TEORIA %d '%s': %s: %s" % (name, i, t, type(e).__name__, e))
    for i, p in enumerate(pr):
        if len(p) != 5:
            errors.append("%s PR %d: precisa de 5 campos (titulo, desenho, enunciado, metodo, resolucao)" % (name, i))
            continue
        for k, txt in enumerate(p[2:]):
            check_text(errors, "%s PR %d campo %d" % (name, i, k), txt)
        try:
            run_keys(lambda: cel.problems("P", pr), ["DOWN"] * i + ["EXE", "RIGHT", "RIGHT", "EXIT"])
        except Exception as e:  # noqa: BLE001
            errors.append("%s PR %d '%s': %s: %s" % (name, i, p[0], type(e).__name__, e))
    for i, (t, fn) in enumerate(calc):
        for s in range(3):
            keys = []
            for j, smp in enumerate(SAMPLES[s:] + SAMPLES[:s]):
                keys += smp + ["DOWN"]
            keys += ["EXE", "EXIT", "EXIT"]
            try:
                run_keys(fn, keys)
            except Exception as e:  # noqa: BLE001
                errors.append("%s CALC '%s': %s: %s" % (name, t, type(e).__name__, e))
                break
    # F6 (ajuda): nomes e indices de AJUDA validos; a ajuda abre e percorre as paginas
    aj = getattr(mod, "AJUDA", None) or {}
    nomes = [t for t, fn in calc]
    for k, (idx, passos) in aj.items():
        if k not in nomes:
            errors.append("%s AJUDA '%s': nao ha calculadora com esse nome" % (name, k))
        for j in idx:
            if not 0 <= j < len(teo):
                errors.append("%s AJUDA '%s': teoria %d nao existe" % (name, k, j))
        if passos:
            check_text(errors, "%s AJUDA '%s'" % (name, k), passos)
    for t, fn in calc:
        cel._CTX[0], cel._CTX[1], cel._CTX[2] = teo, aj, t
        try:
            run_keys(fn, ["F6"] + ["RIGHT"] * 5 + ["EXIT", "EXIT"])
        except Exception as e:  # noqa: BLE001
            errors.append("%s F6 '%s': %s: %s" % (name, t, type(e).__name__, e))
        cel._CTX[2] = ""
    return errors, len(teo), len(pr), len(calc)


# Functions known to exist in PythonExtra's math (log10 confirmed MISSING on the device).
MATH_OK = {"sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sqrt", "pi", "e", "log", "exp",
           "floor", "ceil", "fabs", "pow", "fmod", "modf", "frexp", "ldexp", "trunc"}


def compat(path):
    """Static checks for things CPython accepts but PythonExtra's MicroPython rejects.
    Each rule here was found on the real calculator."""
    import ast
    errs = []
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append("%s: comeca com BOM (UTF-8) -> NameError na calculadora" % path.name)
    try:
        raw.decode("ascii")
    except UnicodeDecodeError:
        errs.append("%s: tem caracteres nao-ASCII" % path.name)
    tree = ast.parse(raw.decode("utf-8-sig"))
    funcs = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id in funcs:
                    errs.append("%s:%d: atributo em funcao (%s.%s) nao existe no MicroPython"
                                % (path.name, n.lineno, t.value.id, t.attr))
        if isinstance(n, ast.ImportFrom) and n.module == "math":
            for a in n.names:
                if a.name != "*" and a.name not in MATH_OK:
                    errs.append("%s:%d: math.%s pode nao existir no PythonExtra" % (path.name, n.lineno, a.name))
    return errs


def main(args):
    names = args or sorted(p.stem for p in PXDIR.glob("mm[0-9]*.py"))
    ok = True
    for path in sorted(PXDIR.glob("*.py")):
        for e in compat(path):
            print("COMPAT", e)
            ok = False
    for name in names:
        errs, nt, np_, nc = smoke(name)
        print("%-6s %2d teoria %2d problemas %2d calc  %s" % (name, nt, np_, nc, "OK" if not errs else "FALHOU"))
        for e in errs[:15]:
            print("    ", e)
        ok = ok and not errs
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests" / "px"), pattern="test_*.py",
                                                top_level_dir=str(ROOT / "tests" / "px"))
    res = unittest.TextTestRunner(verbosity=0).run(suite)
    ok = ok and res.wasSuccessful()
    print("TUDO OK" if ok else "HA FALHAS")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
