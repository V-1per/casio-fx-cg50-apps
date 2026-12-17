# MM: menu inicial - Materiais Metalicos (PythonExtra, fx-CG50).
# Abre cada capitulo so quando e escolhido e liberta a memoria ao sair.
# Grava um registo em mmlog.txt (para diagnosticar problemas na calculadora).
from gint import *


def log(s):
    try:
        f = open("mmlog.txt", "a")
        f.write(s + "\n")
        f.close()
    except Exception:
        pass


try:
    f = open("mmlog.txt", "w")
    f.write("MM.py iniciado\n")
    f.close()
except Exception:
    pass

dclear(C_WHITE)
drect(0, 0, DWIDTH - 1, 19, C_RGB(3, 10, 22))
dtext(6, 5, C_WHITE, "Materiais Metalicos")
dtext(10, 40, C_BLACK, "A carregar...")
dupdate()

ITENS = [
    ("MM0 Bases (unidades, alavanca)", "mm0"),
    ("MM1 TTT e arref. continuo", "mm1"),
    ("MM2 Diagrama Fe-C e acos", "mm2"),
    ("MM3 Ferros fundidos", "mm3"),
    ("MM4 Ligas de Cu e Al", "mm4"),
    ("MM5 Ligas de Mg e Ti", "mm5"),
    ("MM6 Diagramas isomorfos", "mm6"),
    ("MM7 Tensao-deformacao", "mm7"),
]


def erro(e):
    msg = type(e).__name__ + ": " + str(e)
    log("ERRO " + msg)
    try:
        import sys
        f = open("mmlog.txt", "a")
        sys.print_exception(e, f)
        f.close()
    except Exception:
        pass
    dclear(C_WHITE)
    dtext(6, 10, C_RGB(26, 4, 4), "Erro:")
    y = 30
    while msg and y < 200:
        dtext(6, y, C_BLACK, msg[:44])
        msg = msg[44:]
        y += 14
    dtext(6, 205, C_BLACK, "Detalhes em mmlog.txt. EXE p/ continuar")
    dupdate()
    getkey()


def abrir(nome):
    import gc
    import sys
    log("abrir " + nome)
    antes = set(sys.modules)
    try:
        try:
            mod = __import__(nome)
        except ImportError:
            erro(Exception("Modulo " + nome + " ainda nao disponivel"))
            return
        mod.main()
    except Exception as e:
        erro(e)
    for k in list(sys.modules):
        if k not in antes and k not in ("mal", "mmdraw", "mmdata"):
            del sys.modules[k]
    gc.collect()


def main():
    try:
        from mal import menu, teclas
        teclas((("k", "k"), ("pi", "pi"), ("sqrt", "sqrt("), ("x^2", "^2"), ("G", "G"), ("Teoria", None)))
    except Exception as e:
        erro(e)
        return
    log("cel importado")
    sel = 0
    while True:
        k = menu("Materiais Metalicos", [t for t, n in ITENS], sel)
        log("menu -> %d" % k)
        if k < 0:
            return
        sel = k
        abrir(ITENS[k][1])


try:
    main()
except Exception as e:
    erro(e)
log("MM.py terminou")

# Ao sair (EXIT) o PythonExtra fica suspenso no menu da calculadora e, ao abrir o icone outra vez,
# volta a fazer "import MM". Esquecer este modulo faz esse import correr a app de novo.
try:
    import sys
    del sys.modules[__name__]
except Exception:
    pass
