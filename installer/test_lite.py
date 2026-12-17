# Testa a versao LITE das apps (installer/payload/*-lite) no PC.
# Simula o utilizador: responde a cada input() pelo texto da pergunta.
#   python installer/build.py --sem-exe && python installer/test_lite.py
import builtins
import glob
import importlib
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PAYLOAD = os.path.join(AQUI, "payload")


class Fim(Exception):
    pass


class Utilizador:
    """Responde as perguntas da versao LITE. menus: fila de escolhas para os menus."""

    def __init__(self, W):
        self.W = W
        self.menus = []
        self.usou = False
        self.escolhas = 0      # vezes que viu a lista de exercicios de uma calculadora
        self.n = 0
        self.linhas = []
        self.largas = []

    def print(self, *a, **k):
        s = " ".join(str(x) for x in a)
        self.linhas.append(s)
        if len(s) > self.W and not s.endswith("? "):   # perguntas de campos podem ocupar 2 linhas
            self.largas.append(s)

    def input(self, p=""):
        self.n += 1
        if self.n > 5000:
            raise Fim("perguntas demais (ciclo?)")
        self.print(p)
        if p.startswith("Numero"):
            return self.menus.pop(0) if self.menus else "0"
        if p.startswith("0=sair?"):
            self.escolhas += 1
            self.usou = False
            return {1: "1", 2: ""}.get(self.escolhas, "0")
        if p.startswith("EXE=nao?"):
            self.usou = True
            return "1"
        if p.endswith("[]? "):
            return "" if self.usou else "2"
        if p.startswith("EXE=outra"):
            return "0"
        return ""


def correr(u, f):
    u.escolhas = 0
    try:
        f()
    except Fim:
        raise
    except IndexError:
        raise


def testar_app(base):
    """base: payload/<app>-lite; la dentro ha uma pasta <PASTA> com INICIO.py e sources/."""
    erros = []
    pasta = glob.glob(os.path.join(base, "*", "INICIO.py"))[0][:-len("INICIO.py") - 1]
    src = os.path.join(pasta, "sources")
    for f in os.listdir(pasta):
        if f not in ("INICIO.py", "sources"):
            erros.append("ficheiro a mais na pasta da app: " + f)
    importlib.invalidate_caches()
    sys.path.insert(0, pasta)      # como na calculadora: corre-se a partir da pasta da app
    motor = importlib.import_module("sources.cel" if os.path.exists(os.path.join(src, "cel.py")) else "sources.mal")
    u = Utilizador(motor.W)
    builtins_input, builtins_print = builtins.input, builtins.print
    builtins.input, builtins.print = u.input, u.print
    try:
        mods = sorted("sources." + os.path.basename(f)[:-3] for f in glob.glob(os.path.join(src, "*.py")))
        for nome in mods:
            m = importlib.import_module(nome)
            teo, pr, calc = getattr(m, "TEORIA", []), getattr(m, "PR", []), getattr(m, "CALC", [])
            try:
                if teo:
                    correr(u, lambda: motor.pages("T", teo, 0))
                for j in range(len(pr)):
                    u.menus = [str(j + 1)]
                    correr(u, lambda: motor.problems("P", pr))
                for c in calc:
                    antes = len(u.linhas)
                    correr(u, c[1])
                    novo = "\n".join(u.linhas[antes:])
                    if "Dados invalidos" in novo and "1=usar estes dados" in novo:
                        erros.append("%s / %s: dados do exemplo deram erro" % (nome, c[0]))
                if hasattr(m, "main") and nome != motor.__name__:
                    u.menus = ["1", "1", "0", "2", "1", "0", "3", "1", "0"]
                    correr(u, m.main)
            except Exception as e:  # noqa: BLE001
                erros.append("%s: %s: %s" % (nome, type(e).__name__, e))
        # o lancador: abre cada capitulo e volta
        lanc = "INICIO.py"
        u.menus = [str(i + 1) for i in range(20)]
        try:
            exec(compile(open(os.path.join(pasta, lanc)).read(), lanc, "exec"), {"__name__": "__main__"})
        except Exception as e:  # noqa: BLE001
            erros.append("%s: %s: %s" % (lanc, type(e).__name__, e))
        if any(l.startswith("Erro:") for l in u.linhas):
            erros += [l for l in u.linhas if l.startswith("Erro:")]
    finally:
        builtins.input, builtins.print = builtins_input, builtins_print
        sys.path.remove(pasta)
        for k in list(sys.modules):
            if k == "sources" or k.startswith("sources."):
                del sys.modules[k]
    erros += ["linha larga: %r" % s for s in u.largas[:5]]
    return erros, u.n, len(u.linhas)


def main():
    falhou = False
    pastas = sorted(glob.glob(os.path.join(PAYLOAD, "*-lite")))
    assert len(pastas) == 3, "faltam as pastas LITE: corre primeiro python installer/build.py --sem-exe"
    for pasta in pastas:
        erros, n, nl = testar_app(pasta)
        print("%-30s %5d perguntas %6d linhas  %s" % (os.path.basename(pasta), n, nl,
              "OK" if not erros else "%d ERROS" % len(erros)))
        for e in erros[:30]:
            print("   ", e)
        falhou = falhou or bool(erros)
    print("FALHOU" if falhou else "TUDO OK")
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
