# Apps de engenharia para a Casio fx-CG50

Três apps para a calculadora **Casio fx-CG50**, cada uma com ícone próprio no menu principal:

| Ícone | App | O que tem |
|---|---|---|
| **Circuitos** | Circuitos Eletrónicos | Grandezas, componentes, série/paralelo, triângulo-estrela, Kirchhoff, malhas, nós, sobreposição, Thévenin/Norton e simulador de circuitos |
| **Mec Aplicada** | Mecânica Aplicada | Cinemática do ponto, rotação e transmissões, movimento plano (velocidades e acelerações), dinâmica do ponto e do sólido, solver de mecanismos planos |
| **Materiais Met** | Materiais Metálicos | TTT e arrefecimento contínuo, diagrama Fe-C e aços, ferros fundidos, ligas de Cu/Al/Mg/Ti, diagramas isomorfos, tensão-deformação |

Cada app tem **teoria**, **problemas resolvidos** (enunciado, método e resolução) e **calculadoras que mostram os passos**. Navega-se com as setas, EXE e EXIT.

> **Atenção: por agora as apps não funcionam no OS 3.80 da calculadora.**
> O PythonExtra, em que as apps correm, não arranca no OS 3.80: a app fica com o ecrã branco e volta ao menu, ou a calculadora reinicia. Testado e a funcionar no OS 3.60. Para ver a versão: MENU → Sistema → F4 (Versão).
> Quando houver um PythonExtra compatível com o 3.80, as apps e o instalador são atualizados.

## Instalar (Windows)

1. Descarrega `Instalar-Apps-fxCG50.exe` da página [Releases](../../releases).
2. Liga a calculadora ao computador com o cabo USB e escolhe **USB Flash** na calculadora (tecla F1).
3. Abre o instalador. Ele procura a calculadora, deixa escolher as apps e verifica se há espaço.
4. Carrega em **Instalar**. No fim, o instalador lê de volta cada ficheiro da calculadora e confirma que ficou igual ao original.
   O botão **Verificar** só verifica, sem instalar: diz, para cada app, se está instalada, se faltam ficheiros (e quais) ou se é uma versão diferente.
5. Antes de desligar o cabo, retira a calculadora em segurança (Ejetar).

O Windows pode avisar que o programa não é conhecido (SmartScreen): carrega em *Mais informações* e *Executar mesmo assim*.

## Instalar (Mac)

Descarrega `Instalar-Apps-fxCG50-mac.zip` da página [Releases](../../releases) e descompacta (abre-se com duplo clique). Os passos são os mesmos do Windows; no fim, ejeta a calculadora no Finder.

A app não está assinada pela Apple, por isso o macOS bloqueia-a da primeira vez:
- carrega com o **botão direito** (ou Control + clique) em `Instalar-Apps-fxCG50` e escolhe **Abrir**, e depois **Abrir** outra vez;
- se não aparecer a opção, vai a **Definições do Sistema → Privacidade e Segurança** e carrega em **Abrir mesmo assim**.

Feita para Macs com Apple Silicon (M1 ou mais recente).
Também funciona com Python 3: `python3 installer/build.py --sem-exe` e depois `python3 installer/instalar.py`.

## Instalar à mão

Se preferires, copia para a raiz da memória da calculadora os ficheiros de `installer/payload/<app>/` (gerados por `python installer/build.py --sem-exe`): o `.g3a` e todos os `.py`.

## Como funciona

As apps são programas em MicroPython que correm no [PythonExtra](https://git.planet-casio.com/Lephenixnoir/PythonExtra) (pe-0.4.0-beta). Cada ícone é uma cópia do `PythonExtra.g3a` com:

- outro nome e outro ícone (`apps/*/icon/patch_g3a.py`, só muda o cabeçalho);
- **arranque direto** do script da app (`apps/*/icon/patch_autorun.py`): uma pequena rotina (~110 bytes) faz o PythonExtra abrir logo o script, como se o tivesses escolhido no explorador de ficheiros, e fecha o PythonExtra quando sais da app (EXIT), voltando ao menu da calculadora.

`installer/sh4dis.py` é um pequeno desassemblador SH-4 usado para estudar o binário.

## Para programadores

```
apps/<app>/px/        código-fonte das páginas (MicroPython + gint)
apps/<app>/pxdist/    versão compactada que vai para a calculadora
apps/<app>/pxemu/     emulador do módulo gint para correr no PC (Pillow)
apps/<app>/tests/     testes das contas
installer/            instalador (instalar.py) e script de build (build.py)
third_party/          PythonExtra.g3a original
```

- Testes de uma app: `cd apps/<app> && python pxtest.py` (precisa de `pip install pillow`).
- Recompilar uma app para a calculadora: `python pxbuild.py` (gera `pxdist/`).
- Testes do instalador: `python installer/build.py --sem-exe && python installer/test_instalar.py`.
- Gerar o instalador: `pip install pyinstaller pillow && python installer/build.py` (gera `dist/`). Num Mac gera a app para Mac.

## Licenças

- O código destas apps e do instalador: licença MIT (ver `LICENSE`).
- O PythonExtra (e o MicroPython e o gint em que se baseia) pertence aos seus autores; ver `third_party/PythonExtra/README.md`.

Feito por um estudante de engenharia para estudar. Os conteúdos podem ter erros: confirma sempre com a matéria das aulas.
