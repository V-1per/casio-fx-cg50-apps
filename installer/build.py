# Gera o instalador: um so .exe (Windows) ou uma .app (Mac) com as 3 apps la dentro.
#
#   python installer/build.py          -> installer/payload/ e dist/Instalar-Apps-fxCG50.exe
#   python installer/build.py --sem-exe -> so installer/payload/ (para testar instalar.py)
#
# Para cada app: PythonExtra com arranque direto do script e nome e icone proprios (icon/patch_g3a.py),
# mais os .py de pxdist/ (com fim de linha LF).
# O PythonExtra com arranque direto vem de third_party/PythonExtra/autorun/PythonExtra-XX.g3a
# (compilado do codigo oficial com o gint novo, que suporta o OS 3.80; ver o README dessa pasta).
# Se nao existir, usa-se o PythonExtra.g3a antigo (pe-0.4.0-beta) com o patch binario icon/patch_autorun.py.
import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.join(RAIZ, "installer")
PAYLOAD = os.path.join(AQUI, "payload")
PYTHONEXTRA = os.path.join(RAIZ, "third_party", "PythonExtra", "PythonExtra.g3a")
AUTORUN = os.path.join(RAIZ, "third_party", "PythonExtra", "autorun")
LITE = os.path.join(AQUI, "lite")

# Versao LITE (texto, no Python da Casio, qualquer OS): modulos que precisam das setas ficam de fora,
# e o motor de cada app (mal.py ou cel.py) passa a ter os menus de texto de lite/lite.py.
SO_ICONE = {"sim", "simcore"}           # simulador de circuitos: so com setas
MOTOR = {"mal", "cel"}
# c08/c09: a grelha da matriz usa as setas; na versao LITE pergunta os campos um a um
MATFORM = """

def matform(tit, n, xs="I", un="A", bn="V", ex=None):
    campos = []
    for i in range(n):
        for j in range(n + 1):
            campos.append((("b%d (%s)" % (i + 1, bn)) if j == n else ("a%d%d (%s%d)" % (i + 1, j + 1, xs, j + 1)), "", ""))
    form(tit, campos, lambda v: msolve(v, n, xs, un), ex=ex, txt=tuple(range(len(campos))))
"""
LANCADOR = """# INICIO: %(titulo)s, versao LITE (texto, no Python da Casio, funciona em qualquer OS).
# Os outros ficheiros estao na pasta sources/. Escolhe-se escrevendo o numero e EXE; 0 volta atras.
try:
    from sources.%(motor)s import menu
    ok = True
except Exception as e:
    print("Erro ao abrir: " + repr(e))
    input("EXE ")
    ok = False

ITENS = %(itens)r


def abrir(nome):
    try:
        import gc
    except Exception:
        gc = None
    try:
        import sys
        antes = set(sys.modules)
    except Exception:
        sys = None
    try:
        m = __import__("sources." + nome, None, None, ["main"])
        if not hasattr(m, "main"):
            m = getattr(m, nome)
        m.main()
    except Exception as e:
        print("Erro: " + repr(e))
        input("EXE=continuar ")
    if sys:
        for k in list(sys.modules):
            if k not in antes and k not in ("sources", "sources.%(motor)s", "sources.gint"):
                del sys.modules[k]
    if gc:
        gc.collect()


def main():
    sel = 0
    while True:
        k = menu("%(titulo)s", [t for t, n in ITENS], sel)
        if k < 0:
            print("Adeus!")
            return
        sel = k
        abrir(ITENS[k][1])


if ok:
    main()
"""

# pasta, nome no menu da calculadora (max 16), nome interno (max 11, comeca por @), g3a, script
APPS = [
    ("circuitos-eletronicos", "Circuitos Eletronicos", "Circuitos", "@CIRCUITO", "Circuitos.g3a", "CE.py"),
    ("mecanica-aplicada", "Mecanica Aplicada", "Mec Aplicada", "@MECAPLIC", "MecApl.g3a", "MA.py"),
    ("materiais-metalicos", "Materiais Metalicos", "Materiais Met", "@MATMETAL", "MatMetal.g3a", "MM.py"),
]
# Versao LITE: pasta de cada app na calculadora (max 8 letras: nomes compridos aparecem cortados)
PASTA_LITE = {"circuitos-eletronicos": "Circuito", "mecanica-aplicada": "MecAplic",
              "materiais-metalicos": "MatMetal"}


def carregar(caminho, nome):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def renomear_imports(src, mods):
    """from X import ... -> from sources.X import ... ; import X -> import sources.X as X.
    (O Python da Casio so encontra ficheiros de uma subpasta assim: sources.X.)"""
    def f1(m):
        return m.group(1) + "from sources." + m.group(2) + " import" if m.group(2) in mods else m.group(0)

    def f2(m):
        if m.group(2) not in mods:
            return m.group(0)
        return "%simport sources.%s as %s" % (m.group(1), m.group(2), (m.group(3) or m.group(2)))
    # os ficheiros de pxdist juntam instrucoes com ";" na mesma linha
    src = re.sub(r"(?m)(^[ \t]*|;[ \t]*)from (\w+) import", f1, src)
    return re.sub(r"(?m)(^[ \t]*|;[ \t]*)import (\w+)(?: as (\w+))?(?=[ \t]*(?:;|$))", f2, src)


def itens_do_lancador(src):
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "ITENS":
            return ast.literal_eval(n.value)
    raise ValueError("ITENS nao encontrado")


def gerar_lite(pasta, titulo, script, dst):
    """Gera em dst a versao LITE da app: <PASTA>/INICIO.py e <PASTA>/sources/*.py.
    Devolve (caminho do INICIO, ficheiros com caminho relativo, modulos)."""
    pxd = os.path.join(RAIZ, "apps", pasta, "pxdist")
    srcs = {f[:-3]: open(os.path.join(pxd, f), encoding="ascii").read().replace("\r\n", "\n")
            for f in os.listdir(pxd) if f.endswith(".py")}
    lanc = script[:-3]
    mods = (set(srcs) - SO_ICONE - {lanc}) | {"gint"}
    motor = [m for m in MOTOR if m in srcs][0]
    texto = open(os.path.join(LITE, "lite.py"), encoding="ascii").read()
    out = {"sources/gint": open(os.path.join(LITE, "lgint.py"), encoding="ascii").read()}
    for m in sorted(mods - {"gint"}):
        s = renomear_imports(srcs[m], mods)
        if m == motor:
            s = s + "\n\n" + texto
        if "def matform(" in s:
            s = s + MATFORM
        out["sources/" + m] = s
    itens = [(t, n) for t, n in itens_do_lancador(srcs[lanc]) if n not in SO_ICONE]
    out["INICIO"] = LANCADOR % {"titulo": titulo, "itens": itens, "motor": motor}
    raiz = PASTA_LITE[pasta]
    assert len(raiz) <= 8
    ficheiros = []
    for m in sorted(out):
        assert len(m.split("/")[-1]) <= 8, "nome comprido demais para a calculadora: " + m
        out[m].encode("ascii")
        compile(out[m], m, "exec")
        rel = raiz + "/" + m + ".py"
        os.makedirs(os.path.dirname(os.path.join(dst, rel)), exist_ok=True)
        open(os.path.join(dst, rel), "w", encoding="ascii", newline="\n").write(out[m])
        ficheiros.append(rel)
    return raiz + "/INICIO.py", ficheiros, sorted(mods)


def antigos_de(lanc, mods):
    """Ficheiros de versoes anteriores desta app que o instalador apaga da calculadora, em grupos.
    O primeiro de cada grupo e o lancador: diz se essa versao antiga ainda esta instalada.
    v1.1: versao "de texto" na raiz (CEtexto.py, tc01.py, tgint.py...).
    teste de 2026-12-17: LITE na raiz (CElite.py, lc01.py, lgint.py...)."""
    return [[lanc + "texto.py"] + ["t%s.py" % m for m in mods],
            [lanc + "lite.py"] + ["l%s.py" % m for m in mods]]


def gerar_payload():
    if os.path.isdir(PAYLOAD):
        shutil.rmtree(PAYLOAD)
    os.makedirs(PAYLOAD)
    manifesto = []
    for pasta, titulo, menu, interno, g3a, script in APPS:
        app = os.path.join(RAIZ, "apps", pasta)
        dst = os.path.join(PAYLOAD, pasta)
        os.makedirs(dst)
        icon = os.path.join(app, "icon")
        pg = carregar(os.path.join(icon, "patch_g3a.py"), "patch_g3a_" + pasta.replace("-", "_"))
        icones = (os.path.join(icon, "icon-uns.png"), os.path.join(icon, "icon-sel.png"))
        novo = os.path.join(AUTORUN, "PythonExtra-%s.g3a" % script[:-3])
        if os.path.isfile(novo):
            pg.patch(novo, os.path.join(dst, g3a), menu, interno, *icones)
        else:
            pa = carregar(os.path.join(icon, "patch_autorun.py"), "patch_autorun_" + pasta.replace("-", "_"))
            tmp = os.path.join(dst, "icone.tmp")
            pg.patch(PYTHONEXTRA, tmp, menu, interno, *icones)
            pa.patch(tmp, os.path.join(dst, g3a), script)
            os.remove(tmp)
        ficheiros = [g3a]
        pxd = os.path.join(app, "pxdist")
        for f in sorted(os.listdir(pxd)):
            if f.endswith(".py"):
                dados = open(os.path.join(pxd, f), "rb").read().replace(b"\r\n", b"\n")
                dados.decode("ascii")  # a calculadora so aceita ASCII
                open(os.path.join(dst, f), "wb").write(dados)
                ficheiros.append(f)
        assert script in ficheiros, script
        dt = dst + "-lite"
        os.makedirs(dt)
        lanc, ft, mods = gerar_lite(pasta, titulo, script, dt)
        antigos = antigos_de(script[:-3], mods)
        manifesto.append({"pasta": pasta, "titulo": titulo, "menu": menu, "tipo": "icone",
                          "ficheiros": ficheiros, "antigos": antigos})
        print("%-22s %3d ficheiros  %7d bytes" % (titulo, len(ficheiros),
              sum(os.path.getsize(os.path.join(dst, f)) for f in ficheiros)))
        manifesto.append({"pasta": pasta + "-lite", "titulo": titulo, "menu": lanc[:-3], "tipo": "lite",
                          "ficheiros": ft, "antigos": antigos})
        print("%-22s %3d ficheiros  %7d bytes  (LITE)" % (titulo, len(ft),
              sum(os.path.getsize(os.path.join(dt, f)) for f in ft)))
    # ficheiros com o mesmo nome em apps diferentes tem de ser iguais (ex.: mal.py)
    vistos = {}
    for m in manifesto:
        for f in m["ficheiros"]:
            d = open(os.path.join(PAYLOAD, m["pasta"], f), "rb").read()
            k = f.lower()
            assert k not in vistos or vistos[k] == d, "conflito: %s difere entre apps" % f
            vistos[k] = d
    json.dump(manifesto, open(os.path.join(PAYLOAD, "apps.json"), "w"), indent=1)


def gerar_exe():
    # Windows: um so .exe. Mac: Instalar-Apps-fxCG50.app (o PyInstaller so faz .app em modo pasta).
    modo = ["--onedir", "--osx-bundle-identifier", "pt.fxcg50.instalar"] if sys.platform == "darwin" else ["--onefile"]
    subprocess.check_call([
        sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--windowed"] + modo + [
        "--name", "Instalar-Apps-fxCG50",
        "--add-data", PAYLOAD + os.pathsep + "payload",
        "--distpath", os.path.join(RAIZ, "dist"),
        "--workpath", os.path.join(RAIZ, "build"),
        "--specpath", os.path.join(RAIZ, "build"),
        os.path.join(AQUI, "instalar.py")])


if __name__ == "__main__":
    gerar_payload()
    if "--sem-exe" not in sys.argv:
        gerar_exe()
