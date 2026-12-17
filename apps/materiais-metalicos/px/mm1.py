# mm1: Curvas TTT e arrefecimento continuo (Acos 1 slides 26-52, Acos 2 slides 2-12).
from gint import *
from mal import *
from mmdraw import *
from mmdata import TTT_EUT, MS, TE, TAC_M, TAC_P, PROP, table, eut_produto
from math import log


@sized(118)
def d_ttt(x, y, w, h):
    ttt_eut(x, y, w, h)


@sized(118)
def d_tac(x, y, w, h):
    ttt_eut(x, y, w, h, True)


def caminho(pts):
    """Desenho TTT eutetoide com um tratamento: pts = [(t, T), ...]."""
    def f(x, y, w, h):
        ttt_eut(x, y, w, h)
        e = Eixo(40, y + 4, 386, y + h - 14, -1, 5, 100, 800)
        prev = None
        for t, T in pts:
            p = (e.px(max(t, 0.1)), e.py(max(T, 100)))
            if prev:
                dline(prev[0], prev[1], p[0], p[1], C_BLACK)
                dline(prev[0], prev[1] + 1, p[0], p[1] + 1, C_BLACK)
            prev = p
    return sized(118)(f)


TEORIA = [
    ("Curva TTT isotermica", d_ttt,
     "TTT = Tempo-Temperatura-Transformacao. Aco austenitizado e arrefecido rapidamente ate T e mantido a T.\n"
     "Vermelho = inicio, azul = 50%, verde = fim da transformacao (aco eutetoide).\n"
     "Acima de 727 C a austenite e estavel. O tempo esta em escala log."),
    ("Como ler um tratamento", None,
     "1 - Arrefecimento rapido = linha vertical ate T (nada acontece).\n"
     "2 - Manter a T = linha horizontal. Ver onde corta inicio / 50% / fim: antes do inicio 0%, no 50% metade, depois do fim 100%.\n"
     "3 - Muda de T: so a austenite que sobra pode transformar-se. O que ja se formou fica.\n"
     "4 - Tempera final: a austenite que resta passa a martensite.\n"
     "Conta o tempo de cada patamar a partir do inicio desse patamar."),
    ("Produtos e temperaturas", None,
     "=Perlite: 540 a 727 C (grossa perto de 727, ~680-727; fina mais abaixo)\n"
     "=Bainite: 215 a 540 C (superior acima de ~350, inferior abaixo)\n"
     "=Martensite: abaixo de Ms = 220 C (M50 = 166 C, M90 = 130 C), aco eutetoide\n"
     "=Esferoidite: perlite ou bainite a ~700 C durante ~20 h\n"
     "Perlite: camadas alternadas de ferrite alfa e Fe3C. Bainite: agulhas de Fe3C numa matriz de ferrite."),
    ("Importante (slide 39)", None,
     "Perlite grossa, perlite fina, bainite e esferoidite sao so microestruturas diferentes (aspeto diferente).\n"
     "As fases sao sempre ferrite alfa + Fe3C e as quantidades NAO mudam: no eutetoide 89% alfa e 11% Fe3C.\n"
     "!Fases: ferrite, cementite (e austenite). Microestruturas: perlite, bainite, esferoidite, martensite (revenida)."),
    ("Martensite", None,
     "Austenite arrefecida tao depressa que o C nao tem tempo de difundir.\n"
     "Transformacao sem difusao e instantanea (independente do tempo): a CFC passa a TCC.\n"
     "Fase monofasica, fora do equilibrio (metaestavel): solucao solida sobressaturada de C.\n"
     "Aspeto de placas ou agulhas. A fase branca e austenite retida (nao transformada).\n"
     "E a mais dura, mais resistente e mais fragil (ductilidade desprezavel): o C dificulta o movimento das discordancias."),
    ("Revenido", None,
     "A tempera faz uma expansao de volume que fragiliza o aco (sobretudo > 0.5 %C).\n"
     "Revenido: aquecer o aco martensitico abaixo de 727 C (normalmente 250 a 650 C) durante um tempo.\n"
     "Da martensite revenida: particulas muito finas de Fe3C numa matriz de ferrite alfa.\n"
     "Alivia tensoes e aumenta ductilidade e tenacidade; perde alguma dureza. Variaveis: temperatura e tempo."),
    ("Esferoidite", None,
     "Aco perlitico ou bainitico aquecido logo abaixo de 727 C (ex.: 700 C) muito tempo (~20 h).\n"
     "Forma particulas esfericas de Fe3C numa matriz de ferrite.\n"
     "Nao muda a composicao nem a quantidade das fases: so ha mais difusao de C.\n"
     "E a microestrutura mais macia e mais ductil de todas (menos area de limite alfa/Fe3C)."),
    ("Arrefecimento continuo (TAC)", None,
     "Na pratica o aco e arrefecido continuamente ate a temperatura ambiente (tratamentos isotermicos sao pouco praticos).\n"
     "O diagrama isotermico tem de ser modificado: o inicio e o fim da transformacao atrasam.\n"
     "!As curvas deslocam-se para tempos mais longos e temperaturas mais baixas."),
    ("TAC: taxas criticas", d_tac,
     "Aco eutetoide (slide 48):\n"
     "=mais rapido que 140 C/s: so martensite (taxa critica)\n"
     "=entre 140 e 35 C/s: martensite + perlite\n"
     "=mais lento que 35 C/s: so perlite (grossa se muito lento)\n"
     "!No arrefecimento continuo do aco carbono eutetoide NAO ha bainite.\n"
     "Pela escala de baixo da figura (tempo total do arrefecimento): ate ~8 s martensite, ~8 a ~500 s martensite + perlite, mais de ~500 s perlite."),
    ("Elementos de liga (aco 4340)", None,
     "Elementos de liga mudam o diagrama Fe-C: a temperatura eutetoide (sobe ou desce) e a composicao eutetoide (desce).\n"
     "4340: Ni < 2%, Cr 0.4-0.9%, Mo 0.2-0.3%, 0.4 %C.\n"
     "Deslocam os narizes da perlite e da bainite para tempos mais longos: a taxa critica de arrefecimento diminui.\n"
     "Assim facilitam a martensite e tornam possivel a bainite no arrefecimento continuo.\n"
     "No 4340: Ms ~ 285 C, M50 ~ 245 C, M90 ~ 210 C."),
    ("Hipo e hipereutetoide", None,
     "Hipoeutetoide (< 0.76 %C): curva extra A -> A + F (ferrite proeutetoide antes da perlite).\n"
     "Hipereutetoide (> 0.76 %C): curva extra A -> A + C (cementite proeutetoide), que aparece tambem acima de 727 C.\n"
     "Aco 1.13 %C a 650 C: cementite comeca ~0.55 s, perlite ~1.3 s, fim ~6 s."),
    ("Propriedades (Acos 2 slide 11)", None,
     "Do mais macio/ductil para o mais duro/fragil:\n"
     "=esferoidite < perlite grossa < perlite fina < bainite < martensite revenida < martensite\n"
     "Todas tem fases alfa + Fe3C, exceto a martensite (TCC monofasica).\n"
     "Perlite fina mais dura que grossa: mais limites alfa/Fe3C travam as discordancias.\n"
     "Mais Fe3C = mais duro e resistente, menos ductil e tenaz.\n"
     "Bainite: estrutura mais fina que a perlite, mais resistente e dura, mas boa combinacao de resistencia e ductilidade.\n"
     "Martensite revenida: resistente, menos dura que a martensite mas muito mais ductil."),
    ("Propriedades vs T transformacao", None,
     "Aco eutetoide (slide 6, leitura do grafico):\n"
     "=650 C: 283 HB, 980 MPa, 32 %RA\n"
     "=600 C: 337 HB, 1160 MPa, 38 %RA\n"
     "=500 C: 365 HB, 1260 MPa, 46 %RA\n"
     "=400 C: 387 HB, 1340 MPa, 52 %RA\n"
     "=300 C: 515 HB, 1780 MPa, 38 %RA\n"
     "Mistura de microestruturas: media pesada pelas percentagens."),
]

PR = [
    ("Slide 44 (a): 350 C, 10^4 s", caminho([(0.1, 760), (0.1, 350), (1e4, 350), (1e4, 100)]),
     "Aco eutetoide austenitizado a 760 C. Arrefecimento rapido ate 350 C, manutencao durante 10^4 s e tempera ate a temperatura ambiente.",
     "Patamar isotermico a 350 C (regiao da bainite): ver se passa o fim da transformacao.",
     "=A 350 C: inicio ~17 s, fim ~400 s\n"
     "10^4 s > 400 s: toda a austenite passa a bainite.\n"
     "=Resultado: 100% bainite (a tempera nao muda nada)"),
    ("Slide 44 (b): 250 C, 100 s", caminho([(0.1, 760), (0.1, 250), (100, 250), (100, 100)]),
     "Arrefecimento rapido ate 250 C, manutencao durante 100 s e tempera ate a temperatura ambiente.",
     "Ver se a 250 C a bainite chega a comecar em 100 s.",
     "=A 250 C o inicio da bainite e ~160 s\n"
     "100 s < 160 s: nada se transforma, fica austenite.\n"
     "Na tempera a austenite passa a martensite.\n"
     "=Resultado: 100% martensite"),
    ("Slide 44 (c): 650 C 20 s + 400 C", caminho([(0.1, 760), (0.1, 650), (20, 650), (20, 400), (1000, 400), (1000, 100)]),
     "Arrefecimento rapido ate 650 C, manutencao 20 s, arrefecimento rapido ate 400 C, manutencao 10^3 s e tempera.",
     "Dois patamares: a 650 C ver a fracao de perlite; a 400 C a austenite que resta.",
     "=650 C: curva de 50% em ~20 s -> 50% perlite fina\n"
     "Sobram 50% de austenite.\n"
     "=400 C: fim da bainite ~100 s < 1000 s -> os 50% passam a bainite\n"
     "=Resultado: 50% perlite fina + 50% bainite"),
    ("Acos 2 slide 12: propriedades", None,
     "Usando os graficos do slide 6, determine a resistencia a tracao e a ductilidade (%RA) do aco tratado como no slide 44 (c).",
     "Microestrutura: 50% perlite formada a 650 C + 50% bainite formada a 400 C. Ler cada uma no grafico e fazer a media pesada.",
     "=650 C: ~980 MPa, ~32 %RA\n"
     "=400 C: ~1340 MPa, ~52 %RA\n"
     "=R tracao ~ 0.5 x 980 + 0.5 x 1340 ~ 1160 MPa\n"
     "=Ductilidade ~ 0.5 x 32 + 0.5 x 52 ~ 42 %RA\n"
     "(leituras de grafico: valores aproximados)"),
    ("TTT ex 1: 600 C 10 s + 400 C", caminho([(0.1, 727), (0.1, 600), (10, 600), (10, 400), (1200, 400), (1200, 100)]),
     "Aco eutetoide. Arrefecimento rapido ate 600 C, manter 10 s, arrefecimento rapido ate 400 C, manter 20 min, tempera ate a temperatura ambiente.",
     "Patamar a 600 C (perlite): ver se passa o fim. Depois so a austenite que sobra pode mudar.",
     "=A 600 C: inicio ~1.3 s, fim ~8 s\n"
     "10 s > 8 s: a austenite ja passou toda a perlite (fina).\n"
     "A 400 C e na tempera ja nao ha austenite: nada muda.\n"
     "=Resultado: 100% perlite fina"),
    ("TTT ex 2: 400 C 10 s + 300 C", caminho([(0.1, 727), (0.1, 400), (10, 400), (10, 300), (1200, 300), (1200, 100)]),
     "Aco eutetoide. Arrefecimento rapido ate 400 C, manter 10 s, arrefecimento rapido ate 300 C, manter 20 min, tempera.",
     "400 C: bainite superior (fracao entre inicio e 50%). 300 C: bainite inferior da austenite restante. Tempera: o resto -> martensite.",
     "=400 C: inicio ~4 s, 50% ~37 s. Em 10 s: ~20% bainite superior\n"
     "Sobram ~80% de austenite.\n"
     "=300 C: inicio ~70 s, 50% ~470 s, fim ~1900 s\n"
     "20 min = 1200 s: entre 50% e o fim, ~85% da austenite restante -> ~67% bainite inferior\n"
     "=Tempera: os ~13% restantes -> martensite\n"
     "=Resultado (estimativa): ~20% bainite sup. + ~67% bainite inf. + ~13% martensite\n"
     "!Se o professor ler o fim a 300 C antes de 20 min, da 20% B sup. + 80% B inf."),
    ("TTT ex 3: continuo em 20 min", d_tac,
     "Aco eutetoide. Arrefecimento continuo realizado em 20 min.",
     "Diagrama TAC (arrefecimento continuo). Ver na escala de baixo onde fica o tempo total.",
     "=20 min = 1200 s, mais lento que a curva de 35 C/s (que chega ao fundo a ~500 s)\n"
     "=Resultado: 100% perlite (grossa, arrefecimento lento)\n"
     "Nao ha bainite em arrefecimento continuo do aco eutetoide."),
    ("TTT ex 4: continuo em 50 s", d_tac,
     "Aco eutetoide. Arrefecimento continuo realizado em 50 s.",
     "Diagrama TAC: 50 s fica entre as curvas de 140 C/s (~8 s) e de 35 C/s (~500 s).",
     "=8 s < 50 s < 500 s -> regiao martensite + perlite\n"
     "=Resultado: perlite (fina) + martensite\n"
     "A parte que nao chega a formar perlite passa a martensite ao cruzar Ms.\n"
     "!Pela taxa media (700 C / 50 s = 14 C/s < 35 C/s) daria so perlite. Na figura o tempo total e o que conta: le pela escala de baixo."),
    ("TTT ex 5: 4340 a 0.14 C/s", None,
     "Aco 4340. Arrefecimento continuo desde 730 C a uma taxa de 0.14 C/s.",
     "Taxa constante: t = (730 - T) / 0.14. Marcar os pontos (t, T) no diagrama do 4340 e ver que regioes atravessa.",
     "=t = (730 - T)/0.14\n"
     "=700 C: 214 s ; 650 C: 571 s ; 600 C: 929 s\n"
     "=500 C: 1643 s ; 400 C: 2357 s ; 350 C: 2714 s ; 300 C: 3071 s\n"
     "Ferrite: o inicio (A -> A+F) a ~650 C e ~230 s -> a curva entra em A+F a ~670 C.\n"
     "Perlite: precisaria de ~3000 s a ~640 C -> nao forma.\n"
     "Bainite: comeca (~30 s a 500 C) quando a curva chega a ~510 C; o fim (~2300 s a 350 C) e atingido a ~350 C, antes de Ms ~ 285 C.\n"
     "=Resultado: ferrite proeutetoide + bainite (sem perlite)\n"
     "!As curvas sao isotermicas; no arrefecimento continuo deslocam-se para a direita, por isso pode ficar alguma martensite."),
]


def frac(T, t):
    """Fracao transformada (0..1) num patamar a T durante t (aco eutetoide).
    Interpola em log(t): 0 no inicio, 0.5 nos 50%, 1 no fim."""
    if T >= TE or t <= 0:
        return 0.0, None
    if T <= MS:
        return 0.0, None
    ts = table(TTT_EUT, T, 1, True)
    t5 = table(TTT_EUT, T, 2, True)
    tf = table(TTT_EUT, T, 3, True)
    if ts is None:
        return 0.0, None
    if t <= ts:
        return 0.0, (ts, t5, tf)
    if t5 is None:
        return 0.25, (ts, t5, tf)
    if t <= t5:
        return 0.5 * log(t / ts) / log(t5 / ts), (ts, t5, tf)
    if tf is None or t >= tf:
        return 1.0, (ts, t5, tf)
    return 0.5 + 0.5 * log(t / t5) / log(tf / t5), (ts, t5, tf)


def c_ler(x):
    T, t = x[0], x[1]
    L = ["T = %s C: %s" % (f4(T), eut_produto(T))]
    if T >= TE:
        return L
    if T <= MS:
        return L + ["Abaixo de Ms a transformacao e instantanea (nao depende do tempo).",
                    "=Ms = 220 C, M50 = 166 C, M90 = 130 C"]
    f, tt = frac(T, t if t else 1e-9)
    if tt is None:
        return L + ["!Fora da zona lida da figura (240 a 700 C)."]
    ts, t5, tf = tt
    L.append("=inicio ~ %s s" % f4(ts))
    L.append("=50%% ~ %s s" % (f4(t5) if t5 else "(fora da figura)"))
    L.append("=fim ~ %s s" % (f4(tf) if tf else "(fora da figura)"))
    if t:
        L.append("Em t = %s s: ~%.0f %% transformado" % (f4(t), f * 100))
    L.append("(leitura aproximada da figura)")
    return L


def c_iso(x):
    """Ate 3 patamares (T, t) seguidos de tempera."""
    aus = 1.0
    out = []
    L = []
    for k in range(3):
        T, t = x[2 * k], x[2 * k + 1]
        if T is None:
            continue
        if t is None:
            t = 0
        f, tt = frac(T, t)
        nome = eut_produto(T)
        novo = aus * f
        L.append("Patamar %d: %s C durante %s s (%s)" % (k + 1, f4(T), f4(t), nome))
        if tt:
            L.append("=inicio ~%s s, 50%% ~%s s, fim ~%s s" % (
                f4(tt[0]), f4(tt[1]) if tt[1] else "?", f4(tt[2]) if tt[2] else "?"))
        L.append("=transforma ~%.0f%% da austenite que havia (%.0f%%) -> %.0f%% %s" % (
            f * 100, aus * 100, novo * 100, nome))
        if novo > 0.001:
            out.append((novo, nome))
        aus = aus - novo
    if aus > 0.001:
        L.append("Tempera: a austenite restante (%.0f%%) -> martensite" % (aus * 100))
        out.append((aus, "martensite"))
    L.append("Resultado (estimativa):")
    for p, n in out:
        L.append("=%.0f %% %s" % (p * 100, n))
    L.append("Fases: alfa + Fe3C em tudo menos a martensite (TCC).")
    return L


def c_tac(x):
    t, r = x[0], x[1]
    L = []
    if t is not None:
        if t <= TAC_M:
            res = "100% martensite"
        elif t < TAC_P:
            res = "martensite + perlite"
        else:
            res = "100% perlite"
        L += ["Tempo total %s s (escala de baixo da figura):" % f4(t),
              "=ate ~8 s: martensite ; ~8 a ~500 s: M + P ; > ~500 s: perlite",
              "=Resultado: " + res]
    if r is not None:
        if r >= 140:
            res = "martensite (taxa >= taxa critica 140 C/s)"
        elif r > 35:
            res = "martensite + perlite (entre 35 e 140 C/s)"
        else:
            res = "perlite (taxa <= 35 C/s)"
        L += ["Taxa %s C/s:" % f4(r), "=Resultado: " + res]
    if not L:
        raise ValueError("preenche o tempo ou a taxa")
    L.append("!Aco carbono eutetoide: nunca ha bainite em arrefecimento continuo.")
    return L


def c_traj(x):
    T0, r = x[0], x[1]
    Tf = x[2] if x[2] is not None else 200
    L = ["=t = (T0 - T) / taxa = (%s - T) / %s" % (f4(T0), f4(r))]
    T = int(T0 // 50) * 50
    if T >= T0:
        T = T - 50
    while T >= Tf:
        t = (T0 - T) / r
        L.append("=%d C: t = %s s  (log t = %.2f)" % (T, f4(t), log(t) / log(10)))
        T = T - 50
    L.append("Marca estes pontos no diagrama e ve as regioes que a curva atravessa.")
    return L


def c_prop(x):
    T1, p1, T2 = x[0], x[1], x[2]
    if p1 is None:
        p1 = 100.0
    rows = []
    for T, p in ((T1, p1), (T2, 100 - p1)):
        if T is None or p <= 0:
            continue
        hb = table(PROP, T, 1)
        if hb is None:
            raise ValueError("T fora de 300-700 C")
        rows.append((T, p, hb, table(PROP, T, 2), table(PROP, T, 3)))
    L = []
    s = [0, 0, 0]
    for T, p, hb, ts, ra in rows:
        L.append("=%s C (%s%%): %.0f HB, %.0f MPa, %.0f %%RA" % (f4(T), f4(p), hb, ts, ra))
        s = [s[0] + hb * p / 100, s[1] + ts * p / 100, s[2] + ra * p / 100]
    if len(rows) > 1:
        L.append("Media pesada:")
    L.append("=%.0f HB ; R tracao ~ %.0f MPa ; ductilidade ~ %.0f %%RA" % (s[0], s[1], s[2]))
    L.append("(leitura do grafico do slide 6: aproximado)")
    return L


CALC = [
    ("Ler curva TTT eutetoide", lambda: form("Ler TTT (isotermico)", [
        ("T", "C", "temperatura do patamar"), ("t", "s", "opcional: tempo no patamar")], c_ler, d_ttt)),
    ("Tratamento isotermico + tempera", lambda: form("Patamares + tempera", [
        ("T1", "C", ""), ("t1", "s", ""), ("T2", "C", "vazio = nao ha"), ("t2", "s", ""),
        ("T3", "C", ""), ("t3", "s", "")], c_iso, None, [
        ex_pr(PR, 4, ["600", "10", "400", "1200"]), ex_pr(PR, 5, ["400", "10", "300", "1200"]),
        ex_pr(PR, 0, ["350", "1e4"]), ex_pr(PR, 1, ["250", "100"]),
        ex_pr(PR, 2, ["650", "20", "400", "1000"])])),
    ("Arrefecimento continuo (TAC)", lambda: form("Arrefecimento continuo", [
        ("tempo total", "s", "ou deixa vazio"), ("taxa", "C/s", "ou deixa vazio")], c_tac, None, [
        ex_pr(PR, 6, ["1200"]), ex_pr(PR, 7, ["50"])])),
    ("Trajetoria a taxa constante", lambda: form("Trajetoria t(T)", [
        ("T inicial", "C", ""), ("taxa", "C/s", ""), ("T final", "C", "vazio = 200")], c_traj, None, [
        ex_pr(PR, 8, ["730", "0.14", "250"])])),
    ("Propriedades vs T (eutetoide)", lambda: form("Propriedades do aco eutetoide", [
        ("T1", "C", "T de transformacao"), ("% em T1", "%", "vazio = 100"),
        ("T2", "C", "resto, opcional")], c_prop, None, [ex_pr(PR, 3, ["650", "50", "400"])])),
]


AJUDA = {
    "Ler curva TTT eutetoide": ((0, 2),
        "1. Escreve a temperatura T do patamar (C).\n"
        "2. Opcional: o tempo t que o aco fica nesse patamar.\n"
        "3. EXE: da o produto (perlite, bainite...) e quando a transformacao comeca, chega a 50 % e acaba.\n"
        "4. Com t, diz quanto ja se transformou.\n"
        "!Abaixo de Ms (220 C) a transformacao e instantanea: martensite.\n"
        "Leitura aproximada da figura TTT do aco eutetoide."),
    "Tratamento isotermico + tempera": ((1, 0, 2),
        "1. Para cada patamar do enunciado escreve T e t (ate 3). Patamar que nao ha: T vazio.\n"
        "2. EXE: em cada patamar so a austenite que ainda resta se pode transformar.\n"
        "3. No fim, a tempera passa a austenite que sobra a martensite.\n"
        "4. Resultado: percentagem de cada produto.\n"
        "!Um produto ja formado (perlite, bainite) nao muda nos patamares seguintes."),
    "Arrefecimento continuo (TAC)": ((7, 8),
        "1. Escreve o tempo total do arrefecimento OU a taxa (C/s), conforme o enunciado.\n"
        "2. EXE: compara com as curvas TAC do aco eutetoide.\n"
        "=taxa >= 140 C/s: martensite\n"
        "=35 a 140 C/s: martensite + perlite\n"
        "=taxa <= 35 C/s: perlite\n"
        "!Aco carbono eutetoide: em arrefecimento continuo nao ha bainite."),
    "Trajetoria a taxa constante": ((7, 1),
        "Serve para desenhar no diagrama a curva de um arrefecimento a taxa constante.\n"
        "1. Escreve T inicial, a taxa (C/s) e, se quiseres, T final.\n"
        "2. EXE: da o tempo t em que passa por cada temperatura (de 50 em 50 C) e log t.\n"
        "3. Marca esses pontos no diagrama (o eixo do tempo e logaritmico) e ve as regioes que a curva atravessa."),
    "Propriedades vs T (eutetoide)": ((12, 11),
        "1. T1: temperatura a que o aco se transformou. % em T1: quanto se transformou la (vazio = 100 %).\n"
        "2. Se o resto se transformou a outra temperatura, escreve-a em T2.\n"
        "3. EXE: le no grafico a dureza (HB), a resistencia a tracao e a ductilidade (%RA) e faz a media pesada."),
}


def main():
    chapter("MM1 TTT e arref. continuo", TEORIA, PR, CALC, AJUDA)
