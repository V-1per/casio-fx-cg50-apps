# lite: versao LITE (texto) da interface (menus, paginas, formularios) para o Python da Casio.
# O build junta este ficheiro ao fim de mal.py (que fica com as contas: val, eng, wrap...)
# e grava o resultado como lmal.py (ou lcel.py). As funcoes daqui substituem as de setas.
# O Python da Casio nao le teclas: escolhe-se escrevendo um numero e EXE.

W = 21      # caracteres por linha no ecra do Python da Casio (medido: fx-CG50, OS 3.60)
ROWS = 6    # linhas de texto por ecra (o ecra mostra 7: 6 + a pergunta)
_cont = [0]

# Regra igual em todo o lado: EXE = continuar / seguinte; 0 = voltar / sair.


class _Sai(Exception):
    """O utilizador escreveu 0 numa pausa: sair do que esta a ler."""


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


def _pausa():
    _cont[0] = 0
    if input("EXE=mais 0=sai ").strip() == "0":
        raise _Sai()


def _out(s=""):
    for l in _wrapc(s, W):
        if _cont[0] >= ROWS:
            _pausa()
        print(l)
        _cont[0] += 1


def _linha(s):
    """Uma linha so (cortada para caber no ecra)."""
    if _cont[0] >= ROWS:
        _pausa()
    print(s[:W])
    _cont[0] += 1


def _ask(p):
    _cont[0] = 0
    return input(p).strip()


def _tit(t):
    print("")
    _cont[0] = 0
    _linha("=" + t)


def _texto(txt):
    for para in txt.split("\n"):
        st = para[:1]
        if st == "=":
            _out("  " + para[1:])
        elif st == "!":
            _out("! " + para[1:])
        else:
            _out(para)


def _int(s, n):
    """Numero de 1 a n escrito pelo utilizador -> indice (0..n-1), ou -1."""
    try:
        k = int(s)
    except ValueError:
        return -1
    return k - 1 if 1 <= k <= n else -1


def key():
    raise Exception("sem teclas na versao LITE")


def _item(i, t):
    """Opcao numerada: o texto que nao cabe passa para a linha seguinte, alinhado."""
    pre = "%d " % (i + 1)
    j = t.find(" (")
    if len(pre) + len(t) > W and j > 0 and t.endswith(")"):
        t = t[:j]          # o que esta entre parenteses so cabe na versao Normal
    ls = _wrapc(t, W - len(pre)) or [""]
    return [pre + ls[0]] + [" " * len(pre) + l for l in ls[1:]]


def menu(tit, ops, sel=0):
    """Lista numerada, tantas opcoes quantas cabem no ecra.
    Numero = escolher; EXE = ver mais opcoes; 0 = voltar (devolve -1)."""
    n = len(ops)
    ini = 0
    while True:
        _tit(tit)
        usadas = 0
        fim = ini
        while fim < n:
            ls = _item(fim, ops[fim])
            if fim > ini and usadas + len(ls) > ROWS - 1:
                break
            for l in ls[:ROWS - 1]:
                _linha(l)
            usadas += len(ls)
            fim += 1
        mais = ini > 0 or fim < n
        s = _ask("Num? EXE=mais 0=sai " if mais else "Numero? 0=voltar ")
        if s == "0":
            return -1
        if s == "":
            ini = fim if fim < n else 0
            continue
        k = _int(s, n)
        if k >= 0:
            return k


def pages(tit, P, i=0):
    """Mostra as paginas a partir da i. EXE = seguinte; 0 = sair; - = anterior."""
    while 0 <= i < len(P):
        t, draw, txt = P[i]
        _tit(t + ((" %d/%d" % (i + 1, len(P))) if len(P) > 1 else ""))
        try:
            if draw:
                _out("(figura so na Normal)")
            _texto(txt)
        except _Sai:
            return
        if len(P) == 1:
            _ask("EXE=voltar ")
            return
        s = _ask("EXE=seg 0=sai -=ant ")
        if s == "0":
            return
        i = max(0, i - 1) if s == "-" else i + 1


def _escolher_exemplo(tit, ex):
    """Lista os exercicios onde a calculadora se usa. Devolve os valores do exemplo escolhido,
    [] para usar os teus valores, ou None para sair."""
    while True:
        _tit(tit)
        try:
            _linha("Ver um exemplo?")
            for i in range(len(ex)):
                for l in _item(i, ex[i][0]):
                    _linha(l)
        except _Sai:
            return None
        s = _ask("Ex? EXE=nenhum 0=sai ")
        if s == "":
            return []
        if s == "0":
            return None
        j = _int(s, len(ex))
        if j < 0:
            continue
        t, txt, vals = ex[j]
        _tit(t)
        try:
            _texto(txt)
        except _Sai:
            pass
        if vals:
            _ask("EXE=usar estes dados ")
            return list(vals)
        _ask("(sem dados) EXE ")
        return []


def form(tit, campos, fn, draw=None, ex=None, txt=(), ini=None):
    """Calculadora: (1) escolher um exemplo ou EXE; (2) cada campo: EXE mantem o valor
    entre [ ], escrever muda, x apaga (fica incognita); (3) resultado com os passos."""
    v = list(ini) if ini else [""] * len(campos)
    while True:
        if ex:
            vals = _escolher_exemplo(tit, ex)
            if vals is None:
                return
            if vals:
                v = [(vals[i] if i < len(vals) else "") for i in range(len(campos))]
        _tit(tit)
        if ex and vals:
            _linha("Valores do exemplo.")
        _linha("EXE=fica x=apaga")
        for i in range(len(campos)):
            nome, un, aj = campos[i]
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
            L = ["!Dados invalidos ou em falta.", repr(e)]
        pages(tit, [("Resultado", None, "\n".join(L))])
        if _ask("EXE=outra 0=sai ") == "0":
            return
