# lite: versao LITE (texto) da interface (menus, paginas, formularios) para o Python da Casio.
# O build junta este ficheiro ao fim de mal.py (que fica com as contas: val, eng, wrap...)
# e grava o resultado como lmal.py (ou lcel.py). As funcoes daqui substituem as de setas.
# O Python da Casio nao le teclas: escolhe-se escrevendo um numero e EXE.

W = 21      # caracteres por linha no ecra do Python da Casio (medido: fx-CG50, OS 3.60)
ROWS = 5    # linhas seguidas antes de pausar ("EXE" para continuar)
_cont = [0]


def _wrapc(t, n):
    """Parte o texto em linhas de no maximo n caracteres (letra a letra, sem pixeis)."""
    out = []
    for para in t.split("\n"):
        line = ""
        for w in para.split(" "):
            while len(w) > n:
                if line:
                    out.append(line)
                    line = ""
                out.append(w[:n])
                w = w[n:]
            if not line:
                line = w
            elif len(line) + 1 + len(w) <= n:
                line = line + " " + w
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def _out(s=""):
    for l in _wrapc(s, W):
        if _cont[0] >= ROWS:
            input("   ...EXE")
            _cont[0] = 0
        print(l)
        _cont[0] += 1


def _ask(p):
    _cont[0] = 0
    return input(p).strip()


def _tit(t):
    print("")
    _cont[0] = 1
    _out("== " + t)


def _texto(txt):
    for para in txt.split("\n"):
        st = para[:1]
        if st == "=":
            _out("  " + para[1:])
        elif st == "!":
            _out("! " + para[1:])
        else:
            _out(para)


def key():
    raise Exception("sem teclas na versao LITE")


def menu(tit, ops, sel=0):
    """Lista numerada. Devolve o indice escolhido ou -1 (0 ou EXE vazio = voltar)."""
    n = len(ops)
    while True:
        _tit(tit)
        for i in range(n):
            _out("%d %s" % (i + 1, ops[i]))
        s = _ask("Numero (0=voltar)? ")
        if s == "" or s == "0":
            return -1
        try:
            k = int(s)
        except ValueError:
            continue
        if 1 <= k <= n:
            return k - 1


def pages(tit, P, i=0):
    """Mostra as paginas a partir da i. EXE = seguinte, - = anterior, 0 = sair."""
    while 0 <= i < len(P):
        t, draw, txt = P[i]
        _tit(t + ("  (%d/%d)" % (i + 1, len(P)) if len(P) > 1 else ""))
        if draw:
            _out("[figura so na versao normal]")
        _texto(txt)
        if len(P) == 1:
            _ask("EXE=voltar ")
            return
        s = _ask("EXE seg,- ant,0 sai ")
        if s == "0":
            return
        if s == "-":
            i = max(0, i - 1)
        else:
            i = i + 1


def _numero(s, n):
    try:
        k = int(s)
    except ValueError:
        return -1
    return k - 1 if 1 <= k <= n else -1


def _escolher_exemplo(tit, ex):
    """Mostra os exercicios onde a calculadora se usa. Devolve os valores a usar,
    [] para introduzir a mao, ou None para sair."""
    while True:
        _tit(tit)
        _out("Usa-se em:")
        for i in range(len(ex)):
            _out("%d %s" % (i + 1, ex[i][0]))
        _out("num=ver o enunciado")
        _out("EXE=meter valores")
        s = _ask("0=sair? ")
        if s == "":
            return []
        if s == "0":
            return None
        j = _numero(s, len(ex))
        if j < 0:
            continue
        t, txt, vals = ex[j]
        _tit(t)
        _texto(txt)
        if vals:
            _out("1=usar estes dados")
            s = _ask("EXE=nao? ")
            if s == "1":
                return list(vals)
        else:
            _ask("EXE=voltar ")


def form(tit, campos, fn, draw=None, ex=None, txt=(), ini=None):
    """Pergunta os campos um a um. EXE vazio mantem o valor entre [ ];
    x apaga o campo (fica incognita). fn(valores) -> linhas com os passos."""
    v = list(ini) if ini else [""] * len(campos)
    while True:
        if ex:
            vals = _escolher_exemplo(tit, ex)
            if vals is None:
                return
            if vals:
                v = [(vals[i] if i < len(vals) else "") for i in range(len(campos))]
        _tit(tit)
        _out("EXE mantem [ ], x apaga. Ex.: 4.7e3 ou 4700")
        for i in range(len(campos)):
            nome, un, aj = campos[i]
            if aj:
                _out("(" + aj + ")")
            s = _ask("%s%s [%s]? " % (nome, (" " + un) if un else "", v[i]))
            if s.lower() == "x":
                v[i] = ""
            elif s:
                v[i] = s.replace("**", "^")
        try:
            x = [(v[i] if i in txt else (val(v[i]) if v[i].strip() else None)) for i in range(len(v))]
            if fn is None:
                return x
            L = fn(x)
        except ZeroDivisionError:
            L = ["!Divisao por zero: verifica os valores."]
        except Exception as e:
            L = ["!Dados invalidos ou em falta.", str(e)]
        pages(tit, [("Resultado com passos", None, "\n".join(L))])
        if fn is None or _ask("EXE=outra vez 0=sair ") == "0":
            return
