# Guia para escrever capítulos PythonExtra (px/)

Os programas correm no **PythonExtra** (MicroPython 1.25 com o módulo `gint`) na Casio fx-CG50, com um ecrã de **396x224 px** e navegação por setas. O estudante quer:
- **uma ideia por página**, com um **desenho** que ajude a perceber;
- os **problemas** com o circuito desenhado no enunciado;
- **calculadoras** que mostrem **todos os passos** para copiar para a folha.

## Ficheiros
- `cel.py`: interface. As funções principais são:
  - `menu`, `pages(tit, P, i)`, `problems(tit, PR)`, `chapter(tit, TEORIA, PR, CALC)`, `form(tit, campos, fn, draw)`;
  - `eng(x, unidade)` para formatar com prefixos SI, `f4(x)` para "%.4g", e `@sized(h)`;
  - constantes `CW` (largura de um caractere) e `LH` (altura de uma linha), e as cores `AZUL`, `VERM`, `VERDE`, `LAR`, `CINZAE`.
- `celdraw.py`: símbolos (`res_h`, `res_v`, `vsrc_v`, `isrc_v`, `wire`, `dot`, `arrow`, `label`, `term`) e **`circ(spec, ox, oy, g)`**, que desenha um circuito descrito numa grelha. Lê a docstring.
- `c04.py`: **exemplo completo**, para copiar o estilo. `demo_circ.py` mostra um problema com circuito.

## Estrutura de um capítulo `cNN.py`
```python
from gint import *
from cel import *
from celdraw import *

@sized(90)                      # altura do desenho em px (deixa espaço para o texto!)
def d_algo(x, y, w, h): ...     # desenha entre y e y+90, largura 396

TEORIA = [(titulo, desenho_ou_None, texto), ...]
PR = [(titulo, desenho_ou_None, enunciado, metodo, resolucao), ...]
CALC = [(titulo, lambda: form(titulo, campos, funcao, desenho)), ...]

def main():
    chapter("TPn Tema", TEORIA, PR, CALC)
```

## Regras de conteúdo
- **TEORIA:** **uma ideia por página** (por exemplo, "série" e "paralelo" em páginas diferentes). Cada página tem título, desenho (sempre que ajude) e texto curto: a fórmula, o que significa cada letra com unidades SI, e quando usar.
- **PR:** **todos** os problemas do capítulo antigo (`src/ceNN.py`, tuplo `P`). Separa o texto antigo em ENUNCIADO, METODO e RESOLUCAO.
  - O desenho do enunciado deve ser o **circuito**, feito com `circ(...)`.
  - No METODO explica **o que usar e porquê** e indica que calculadora do capítulo ajuda.
  - Mantém os números já verificados nos testes antigos (`tests/test_ceNN.py`).
- **CALC:** as calculadoras do capítulo antigo, como `form` (campos com nome, unidade e ajuda curta).
  - `fn(lista_de_valores)` recebe floats, ou None para campos vazios, e devolve uma **lista de linhas com os passos**: fórmula, depois a fórmula com os números, depois o resultado com unidade (`eng`).
  - Erros de dados levantam ValueError com uma mensagem clara.
  - Mantém a matemática pura e testável.
- **Linhas de texto:**
  - começar por `=` destaca a linha como fórmula (fundo azul);
  - começar por `!` mostra-a como aviso (vermelho);
  - `\n` separa linhas.

## Enunciados nas calculadoras (`ex=`)
Cada calculadora mostra no topo o **enunciado dos exercícios onde é usada**: `form(tit, campos, fn, desenho, ex=[...])`.
- Cada exemplo é `(titulo, enunciado, valores)`. Para um problema do próprio capítulo usa `ex_pr(PR, i, valores)`, que reaproveita o enunciado de `PR[i]` sem duplicar texto.
- `valores` é a lista de strings com que o **OPTN** preenche os campos (por exemplo `["12", "4.7k", ""]`, onde "" deixa o campo vazio), ou None se não fizer sentido.
- Exercícios de **outros capítulos** onde a calculadora também serve: escreve o tuplo à mão, com um enunciado curto que inclua os dados, por exemplo `("TP15 P1", "Varao de cobre ...", [...])`.
- Ordem: primeiro os exercícios deste capítulo, depois os dos outros.
- Formulários próprios (por exemplo uma grelha de matriz) devem desenhar a caixa com `y, nl = exbox(y, ex, ei, eoff)` e aceitar ◀ ▶ (mudar de exercício), SHIFT+▲▼ (ler o texto) e OPTN (preencher), tal como `cel.form`.

## Regras técnicas (obrigatórias)
- **Só ASCII**, sem acentos. Escreve "Ohm", "u" para micro, "->" para setas. A fonte da calculadora ainda não está confirmada.
- Desenhos dentro de `y .. y+h` e de `0 .. 396`. Deixa pelo menos 3 a 4 linhas de texto visíveis: 224 − 20 (título) − 16 (rodapé) = 188 px para desenho + texto, e cada linha tem `LH`=14 px.
- No `circ`, com `g=48` cabem 7 colunas (0..7) e 2 a 3 linhas. Os valores dos componentes vão no `nome` (por exemplo "4 Ohm", "12V", "2A").
- Mantém cada `cNN.py` abaixo de **~25 KB** (memória da calculadora).
- Usa só `gint`, `math`, `cel` e `celdraw`.

## Testar
- Smoke: `python pxtest.py cNN` percorre todas as páginas, problemas e calculadoras no simulador.
- Unitários: `tests/px/test_cNN.py` (unittest) verificam a matemática de cada `fn` com os valores dos problemas. Importam o módulo com `sys.path` já configurado pelo `pxtest.py`.
- Imagens para verificar o aspeto: `python pxpreview.py cNN preview/cNN EXE EXE RIGHT ...` grava `preview/cNN/NN.png`. **Vê pelo menos algumas imagens** para confirmar que os desenhos não se sobrepõem ao texto nem saem do ecrã.
