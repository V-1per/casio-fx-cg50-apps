# Instalador das apps para a Casio fx-CG50.
# Procura uma fx-CG50 ligada por USB (modo "USB Flash"), deixa escolher as apps,
# verifica se ha espaco e copia os ficheiros para a raiz da memoria da calculadora.
import json
import os
import shutil
import string
import sys

CLUSTER = 4096        # cada ficheiro ocupa pelo menos isto (arredondamento do FAT)
MARGEM = 64 * 1024    # folga para a calculadora continuar a funcionar


def pasta_payload():
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, "payload")


def carregar_apps():
    p = pasta_payload()
    apps = json.load(open(os.path.join(p, "apps.json")))
    for a in apps:
        a["caminhos"] = {f: os.path.join(p, a["pasta"], f) for f in a["ficheiros"]}
    return apps


# --- detetar a calculadora -------------------------------------------------------------
def e_fxcg50(raiz):
    """Uma fx-CG50 em modo USB Flash mostra a memoria principal como pasta @MainMem."""
    try:
        return os.path.isdir(os.path.join(raiz, "@MainMem"))
    except OSError:
        return False


def unidades():
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        k.SetErrorMode(1)  # sem janelas de erro do Windows para unidades vazias
        mask = k.GetLogicalDrives()
        out = []
        for i, letra in enumerate(string.ascii_uppercase):
            if mask & (1 << i):
                raiz = letra + ":\\"
                if k.GetDriveTypeW(ctypes.c_wchar_p(raiz)) == 2:  # removivel
                    out.append(raiz)
        return out
    out = []
    for base in ("/Volumes", "/media", "/run/media"):
        if os.path.isdir(base):
            for n in os.listdir(base):
                p = os.path.join(base, n)
                out.append(p)
                if os.path.isdir(p) and base != "/Volumes":
                    out += [os.path.join(p, m) for m in os.listdir(p)]
    return out


def procurar_calculadoras():
    return [u for u in unidades() if e_fxcg50(u)]


# --- espaco -------------------------------------------------------------------------------
def ocupado(n):
    return -(-n // CLUSTER) * CLUSTER


def ficheiros_a_copiar(apps):
    """{nome: origem}, sem repetir ficheiros partilhados (ex.: mal.py)."""
    out = {}
    for a in apps:
        for f, src in a["caminhos"].items():
            out.setdefault(f.lower(), (f, src))
    return list(out.values())


def antigos_presentes(apps, raiz, todas=None):
    """Ficheiros de versoes anteriores das apps escolhidas que estao na calculadora (para apagar).
    Um ficheiro antigo partilhado (ex.: tmal.py) fica se a versao antiga de outra app nao
    escolhida ainda estiver instalada e precisar dele."""
    if not raiz:
        return []
    ex = na_calculadora(raiz)
    sel = {a["titulo"] for a in apps}
    apagar = {}
    for a in apps:
        for grupo in a.get("antigos", []):
            for f in grupo:
                if f.lower() in ex:
                    apagar[f.lower()] = ex[f.lower()]
    if todas is None:
        try:
            todas = carregar_apps()
        except OSError:
            todas = []
    for a in todas:
        if a["titulo"] in sel:
            continue
        for grupo in a.get("antigos", []):
            if grupo and grupo[0].lower() in ex:
                for f in grupo:
                    apagar.pop(f.lower(), None)
    return sorted(apagar.values())


def apagar_antigos(apps, raiz, todas=None):
    n = 0
    for p in antigos_presentes(apps, raiz, todas):
        for q in (p, os.path.join(os.path.dirname(p), "._" + os.path.basename(p))):
            if os.path.isfile(q):
                os.remove(q)
                n += q == p
    return n


def espaco_necessario(apps, raiz, todas=None):
    """Bytes que faltam ocupar: ficheiros novos menos os que vao ser substituidos ou apagados."""
    total = 0
    ex = na_calculadora(raiz) if raiz else {}
    for p in antigos_presentes(apps, raiz, todas):
        try:
            total -= ocupado(os.path.getsize(p))
        except OSError:
            pass
    for f, src in ficheiros_a_copiar(apps):
        total += ocupado(os.path.getsize(src))
        dst = onde(raiz, ex, f) if raiz else None
        if dst:
            try:
                total -= ocupado(os.path.getsize(dst))
            except OSError:
                pass
    return max(total, 0)


def kb(n):
    return "%d KB" % round(n / 1024)


def limpar_appledouble(raiz, nomes):
    """O macOS cria ficheiros escondidos "._nome" (atributos) ao escrever em FAT.
    Na calculadora so gastam espaco e aparecem nas listas: apaga os dos nossos ficheiros."""
    n = 0
    for f in nomes:
        d, b = os.path.split(f)
        p = os.path.join(raiz, d, "._" + b)
        if os.path.isfile(p):
            try:
                os.remove(p)
                n += 1
            except OSError:
                pass
    return n


# --- o que ja esta na calculadora ------------------------------------------------------------
def na_calculadora(raiz):
    """{nome em minusculas: caminho} dos ficheiros da raiz (o FAT nao distingue maiusculas)."""
    try:
        return {n.lower(): os.path.join(raiz, n) for n in os.listdir(raiz)}
    except OSError:
        return {}


def onde(raiz, ex, f):
    """Caminho do ficheiro f (relativo, com "/" se estiver numa pasta) na calculadora, ou None."""
    if "/" not in f:
        return ex.get(f.lower())
    p = os.path.join(raiz, *f.split("/"))
    return p if os.path.isfile(p) else None


def igual(src, dst):
    try:
        if os.path.getsize(src) != os.path.getsize(dst):
            return False
        with open(src, "rb") as a, open(dst, "rb") as b:
            return a.read() == b.read()
    except OSError:
        return False


def estado_app(app, raiz):
    """Compara os ficheiros da app com os da calculadora.
    Devolve (estado, faltam, diferentes); estado: instalada, desatualizada, incompleta, nao instalada."""
    ex = na_calculadora(raiz)
    faltam, diferentes = [], []
    for f, src in app["caminhos"].items():
        dst = onde(raiz, ex, f)
        if dst is None:
            faltam.append(f)
        elif not igual(src, dst):
            diferentes.append(f)
    if len(faltam) == len(app["caminhos"]):
        e = "nao instalada"
    elif faltam:
        e = "incompleta"
    elif diferentes:
        e = "desatualizada"
    else:
        e = "instalada"
    return e, faltam, diferentes


def texto_estado(e, faltam, diferentes):
    if e == "incompleta":
        return "INCOMPLETA: faltam %d ficheiro(s)" % len(faltam)
    if e == "desatualizada":
        return "versao diferente (%d ficheiro(s))" % len(diferentes)
    return {"instalada": "ja instalada, tudo certo", "nao instalada": "nao instalada"}[e]


def relatorio(apps, raiz):
    linhas = []
    for a in apps:
        e, faltam, dif = estado_app(a, raiz)
        linhas.append('"%s": %s' % (a["menu"], texto_estado(e, faltam, dif)))
        if e == "incompleta":
            linhas.append("   faltam: " + ", ".join(faltam))
        if dif and e != "nao instalada":
            linhas.append("   diferentes: " + ", ".join(dif))
    ant = antigos_presentes(apps, raiz)
    if ant:
        linhas.append("\nFicheiros de versoes anteriores (apagados ao instalar): %d" % len(ant))
    return "\n".join(linhas)


def verificar(apps, raiz):
    """Le de volta da calculadora os ficheiros destas apps. Devolve os que nao estao iguais."""
    ex = na_calculadora(raiz)
    maus = []
    for f, src in ficheiros_a_copiar(apps):
        dst = onde(raiz, ex, f)
        if dst is None or not igual(src, dst):
            maus.append(f)
    return maus


def instalar(apps, raiz, progresso=None, todas=None):
    """Apaga as versoes anteriores destas apps e copia os ficheiros. Devolve (copiados, apagados)."""
    apagados = apagar_antigos(apps, raiz, todas)
    fs = ficheiros_a_copiar(apps)
    ex = na_calculadora(raiz)
    for i, (f, src) in enumerate(fs):
        dst = onde(raiz, ex, f) or os.path.join(raiz, *f.split("/"))
        if not os.path.isdir(os.path.dirname(dst)):
            os.makedirs(os.path.dirname(dst))
        with open(src, "rb") as a, open(dst, "wb") as b:   # so os dados, sem atributos
            b.write(a.read())
            b.flush()
            os.fsync(b.fileno())   # escrever ja na calculadora, nao so na cache
        if progresso:
            progresso(i + 1, len(fs), f)
    nomes = [f for f, src in fs]
    for _ in range(3):  # o macOS por vezes so escreve o "._" depois de fechar o ficheiro
        if hasattr(os, "sync"):
            os.sync()
        if not limpar_appledouble(raiz, nomes):
            break
    maus = verificar(apps, raiz)
    if maus:
        raise IOError("estes ficheiros nao ficaram bem na calculadora: " + ", ".join(maus) +
                      ". Volta a instalar.")
    return len(fs), apagados


# --- janela -------------------------------------------------------------------------------
def janela():
    import tkinter as tk
    from tkinter import messagebox, ttk

    apps = carregar_apps()
    w = tk.Tk()
    w.title("Instalar apps na Casio fx-CG50")
    w.resizable(False, False)
    f = ttk.Frame(w, padding=16)
    f.grid()

    ttk.Label(f, text="Apps para a Casio fx-CG50", font=("Helvetica" if sys.platform == "darwin" else "Segoe UI", 14, "bold")).grid(columnspan=2, sticky="w")
    estado = tk.StringVar()
    ttk.Label(f, textvariable=estado, wraplength=420, justify="left").grid(columnspan=2, sticky="w", pady=(8, 8))

    ttk.Label(f, text="Versao (ve a versao do sistema na calculadora: MENU > Sistema > F4):").grid(columnspan=2, sticky="w")
    tipo = tk.StringVar(value="icone")
    ttk.Radiobutton(f, text="Normal: com icone e setas (OS 3.60 e 3.70; nao funciona no OS 3.80)", value="icone",
                    variable=tipo, command=lambda: atualizar()).grid(columnspan=2, sticky="w", padx=8)
    ttk.Radiobutton(f, text="LITE: texto, no Python da Casio (qualquer OS, tambem o 3.80)", value="lite",
                    variable=tipo, command=lambda: atualizar()).grid(columnspan=2, sticky="w", padx=8, pady=(0, 8))

    ttk.Label(f, text="Escolhe as apps a instalar:").grid(columnspan=2, sticky="w")
    titulos = []
    for a in apps:
        if a["titulo"] not in titulos:
            titulos.append(a["titulo"])
    escolha, estados, nomes_cb = [], [], []
    for t in titulos:
        v = tk.BooleanVar(value=True)
        tv = tk.StringVar()
        ttk.Checkbutton(f, textvariable=tv, variable=v, command=lambda: atualizar()).grid(
            columnspan=2, sticky="w", padx=8)
        ev = tk.StringVar()
        ttk.Label(f, textvariable=ev, foreground="#555555").grid(columnspan=2, sticky="w", padx=32)
        escolha.append(v)
        estados.append(ev)
        nomes_cb.append(tv)

    def app_de(t):
        return [a for a in apps if a["titulo"] == t and a.get("tipo", "icone") == tipo.get()][0]

    info = tk.StringVar()
    ttk.Label(f, textvariable=info).grid(columnspan=2, sticky="w", pady=(8, 4))
    barra = ttk.Progressbar(f, length=420, mode="determinate")
    barra.grid(columnspan=2, pady=4)
    botoes = ttk.Frame(f)
    botoes.grid(row=99, column=0, sticky="w", pady=(8, 0))
    bp = ttk.Button(botoes, text="Procurar de novo", command=lambda: procurar())
    bv = ttk.Button(botoes, text="Verificar", command=lambda: ver())
    bi = ttk.Button(f, text="Instalar", command=lambda: fazer())
    bp.grid(row=0, column=0)
    bv.grid(row=0, column=1, padx=(8, 0))
    bi.grid(row=99, column=1, sticky="e", pady=(8, 0))
    calc = {"raiz": None}

    def escolhidas():
        return [app_de(t) for t, v in zip(titulos, escolha) if v.get()]

    def atualizar():
        r = calc["raiz"]
        sel = escolhidas()
        for t, tv in zip(titulos, nomes_cb):
            a = app_de(t)
            tam = sum(ocupado(os.path.getsize(p)) for p in a["caminhos"].values())
            sitio = "icone \"%s\"" % a["menu"] if a.get("tipo", "icone") == "icone" else "Python: pasta %s" % a["menu"].split("/")[0]
            tv.set("%s  (%s, %s)" % (t, sitio, kb(tam)))
        if not r:
            info.set("")
            bi.state(["disabled"])
            bv.state(["disabled"])
            for ev in estados:
                ev.set("")
            return
        bv.state(["!disabled"])
        for t, ev in zip(titulos, estados):
            ev.set("na calculadora: " + texto_estado(*estado_app(app_de(t), r)))
        livre = shutil.disk_usage(r).free
        prec = espaco_necessario(sel, r, apps)
        ant = antigos_presentes(sel, r, apps)
        if ant:
            estado.set("Calculadora encontrada em %s\nHa %d ficheiros de uma versao anterior destas apps: "
                       "vao ser apagados ao instalar." % (r, len(ant)))
        elif "versao anterior" in estado.get():
            estado.set("Calculadora encontrada em %s" % r)
        info.set("Espaco livre: %s   Necessario: %s" % (kb(livre), kb(prec)))
        bi.state(["!disabled"] if sel else ["disabled"])

    def procurar():
        cs = procurar_calculadoras()
        calc["raiz"] = cs[0] if cs else None
        if not cs:
            estado.set("Nao encontrei nenhuma Casio fx-CG50.\n\n"
                       "1. Liga a calculadora ao computador com o cabo USB.\n"
                       "2. Na calculadora escolhe \"USB Flash\" (tecla F1).\n"
                       "3. Espera que apareca no computador e carrega em \"Procurar de novo\".")
        else:
            estado.set("Calculadora encontrada em %s" % cs[0] +
                       ("  (ha mais do que uma; uso a primeira)" if len(cs) > 1 else ""))
        atualizar()

    def ver():
        r = calc["raiz"]
        if not r or not e_fxcg50(r):
            messagebox.showerror("Calculadora", "A calculadora ja nao esta ligada. Liga-a e procura de novo.")
            procurar()
            return
        atualizar()
        rel = relatorio([app_de(t) for t in titulos], r)
        if "INCOMPLETA" in rel or "diferente" in rel:
            rel += ("\n\nPara corrigir, escolhe essas apps e carrega em Instalar: "
                    "os ficheiros que faltam ou estao diferentes sao copiados de novo.")
        messagebox.showinfo("Verificar", rel)

    def fazer():
        r = calc["raiz"]
        sel = escolhidas()
        if not r or not e_fxcg50(r):
            messagebox.showerror("Calculadora", "A calculadora ja nao esta ligada. Liga-a e procura de novo.")
            procurar()
            return
        livre = shutil.disk_usage(r).free
        prec = espaco_necessario(sel, r, apps)
        if prec + MARGEM > livre:
            messagebox.showerror(
                "Sem espaco",
                "Nao ha espaco na calculadora para instalar estas apps.\n\n"
                "Espaco livre: %s\nNecessario: %s (mais %s de folga)\n\n"
                "Escolhe menos apps ou apaga ficheiros da calculadora (por exemplo programas "
                "que ja nao usas) e tenta outra vez. Nada foi instalado." % (kb(livre), kb(prec), kb(MARGEM)))
            return
        bi.state(["disabled"])
        bp.state(["disabled"])

        def prog(i, n, nome):
            barra["maximum"] = n
            barra["value"] = i
            estado.set("A copiar %s (%d de %d)..." % (nome, i, n))
            w.update()

        try:
            _, apagados = instalar(sel, r, prog, apps)
        except Exception as e:  # noqa: BLE001
            messagebox.showerror("Erro", "A instalacao falhou: %s" % e)
            bp.state(["!disabled"])
            atualizar()
            return
        nomes = ", ".join('"%s"' % a["menu"] for a in sel)
        if apagados:
            nomes += " (apagados %d ficheiros da versao anterior)" % apagados
        if tipo.get() == "lite":
            depois = ("Para abrir: no menu da calculadora abre a app Python, entra na pasta da app "
                      "(%s), escolhe INICIO.py e carrega em Run. Escreve o numero da opcao e EXE; "
                      "0 volta atras." % ", ".join(a["menu"].split("/")[0] for a in sel))
        else:
            depois = "Depois as apps aparecem no menu principal da calculadora."
        estado.set("Instalado e verificado: todos os ficheiros estao iguais aos originais.")
        messagebox.showinfo(
            "Instalado",
            "Apps instaladas e verificadas: %s.\n\n"
            "Antes de desligar o cabo, retira a calculadora em seguranca "
            "(no Windows: \"Remover hardware com seguranca\" / Ejetar; "
            "no Mac: no Finder carrega no botao de ejetar ao lado da calculadora).\n\n%s" % (nomes, depois))
        bp.state(["!disabled"])
        atualizar()

    procurar()
    w.mainloop()


if __name__ == "__main__":
    janela()
