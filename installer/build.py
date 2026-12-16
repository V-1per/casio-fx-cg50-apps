# Gera o instalador: um so .exe (Windows) ou uma .app (Mac) com as 3 apps la dentro.
#
#   python installer/build.py          -> installer/payload/ e dist/Instalar-Apps-fxCG50.exe
#   python installer/build.py --sem-exe -> so installer/payload/ (para testar instalar.py)
#
# Para cada app: copia do PythonExtra.g3a com nome e icone proprios (icon/patch_g3a.py) e
# arranque direto do script (icon/patch_autorun.py), mais os .py de pxdist/ (com fim de linha LF).
import importlib.util
import json
import os
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AQUI = os.path.join(RAIZ, "installer")
PAYLOAD = os.path.join(AQUI, "payload")
PYTHONEXTRA = os.path.join(RAIZ, "third_party", "PythonExtra", "PythonExtra.g3a")

# pasta, nome no menu da calculadora (max 16), nome interno (max 11, comeca por @), g3a, script
APPS = [
    ("circuitos-eletronicos", "Circuitos Eletronicos", "Circuitos", "@CIRCUITO", "Circuitos.g3a", "CE.py"),
    ("mecanica-aplicada", "Mecanica Aplicada", "Mec Aplicada", "@MECAPLIC", "MecApl.g3a", "MA.py"),
    ("materiais-metalicos", "Materiais Metalicos", "Materiais Met", "@MATMETAL", "MatMetal.g3a", "MM.py"),
]


def carregar(caminho, nome):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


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
        pa = carregar(os.path.join(icon, "patch_autorun.py"), "patch_autorun_" + pasta.replace("-", "_"))
        tmp = os.path.join(dst, "icone.tmp")
        pg.patch(PYTHONEXTRA, tmp, menu, interno,
                 os.path.join(icon, "icon-uns.png"), os.path.join(icon, "icon-sel.png"))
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
        manifesto.append({"pasta": pasta, "titulo": titulo, "menu": menu, "ficheiros": ficheiros})
        print("%-22s %3d ficheiros  %7d bytes" % (titulo, len(ficheiros),
              sum(os.path.getsize(os.path.join(dst, f)) for f in ficheiros)))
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
