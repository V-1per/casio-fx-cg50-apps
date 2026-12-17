# CE: menu inicial - Circuitos Eletronicos (PythonExtra, fx-CG50).
# Abre cada capitulo so quando e escolhido e liberta a memoria ao sair.
# Grava um registo em celog.txt (para diagnosticar problemas na calculadora).
from gint import *


def log(s):
    try:
        f = open("celog.txt", "a")
        f.write(s + "\n")
        f.close()
    except Exception:
        pass


try:
    f = open("celog.txt", "w")
    f.write("CE.py iniciado\n")
    f.close()
except Exception:
    pass

dclear(C_WHITE)
drect(0, 0, DWIDTH - 1, 19, C_RGB(3, 10, 22))
dtext(6, 5, C_WHITE, "Circuitos Eletronicos")
dtext(10, 40, C_BLACK, "A carregar...")
dupdate()

ITENS = [
    ("Simulador de circuitos", "sim"),
    ("TP1  Carga, tensao, corrente, AC", "c01"),
    ("TP2  Potencia, fontes, R, C", "c02"),
    ("TP3  Bobinas, Ohm, R(T), codigo", "c03"),
    ("TP4  Serie, paralelo, divisores", "c04"),
    ("TP5  Triangulo-estrela, KCL", "c05"),
    ("TP6  KVL (lei das malhas)", "c06"),
    ("TP7  KCL+KVL, divisores", "c07"),
    ("TP8  Metodo das malhas", "c08"),
    ("TP9  Metodo dos nos", "c09"),
    ("TP10 Sobreposicao, Thevenin", "c10"),
    ("TP12 Thevenin / Norton", "c12"),
    ("Aula 13 Revisoes comentadas", "c13"),
    ("TP15 Revisoes P1-P5", "c15"),
]


def erro(e):
    msg = type(e).__name__ + ": " + str(e)
    log("ERRO " + msg)
    try:
        import sys
        f = open("celog.txt", "a")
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
    dtext(6, 205, C_BLACK, "Detalhes em celog.txt. EXE p/ continuar")
    dupdate()
    getkey()


def abrir(nome):
    import gc
    import sys
    log("abrir " + nome)
    try:
        mod = __import__(nome)
        mod.main()
    except Exception as e:
        erro(e)
    if nome in sys.modules:
        del sys.modules[nome]
    gc.collect()


def main():
    try:
        from cel import menu
    except Exception as e:
        erro(e)
        return
    log("cel importado")
    sel = 0
    while True:
        k = menu("Circuitos Eletronicos", [t for t, n in ITENS], sel)
        log("menu -> %d" % k)
        if k < 0:
            return
        sel = k
        abrir(ITENS[k][1])


try:
    main()
except Exception as e:
    erro(e)
log("CE.py terminou")

# Ao sair (EXIT) o PythonExtra fica suspenso no menu da calculadora e, ao abrir o icone outra vez,
# volta a fazer "import CE". Esquecer este modulo faz esse import correr a app de novo.
try:
    import sys
    del sys.modules[__name__]
except Exception:
    pass
