# PythonExtra compilado (arranque direto + ecrãs novos)

Estes `.g3a` foram compilados a partir do código oficial, sem alterações além do arranque direto:

- PythonExtra: https://git.planet-casio.com/Lephenixnoir/PythonExtra (ramo `dev`)
- gint, fxlibc, JustUI, fxSDK: ramos `dev` oficiais (o gint `dev` traz o suporte aos ecrãs
  das fx-CG50 vendidas desde 2025, com o OS 3.80/3.81)

As versões exatas (commits) e os sha256 estão em `VERSOES.txt`.

- `PythonExtra-CE.g3a`, `-MA.g3a`, `-MM.g3a`: abrem logo `CE.py`, `MA.py` ou `MM.py` (definido ao
  compilar com `-DPE_AUTORUN`). Quando a app acaba, voltam ao menu da calculadora; ao abrir o
  ícone outra vez, a app corre de novo. O instalador (`installer/build.py`) só lhes muda o nome
  e o ícone (`icon/patch_g3a.py`).
- `PythonExtra-dev.g3a`: o mesmo PythonExtra sem arranque direto (abre o explorador de ficheiros).

A compilação corre no GitHub Actions; o código que a faz (instalação do compilador, a pequena
alteração ao `main.c` e os comandos) está num repositório à parte do autor.

Licença: PythonExtra e MicroPython são MIT; gint e as outras bibliotecas têm as licenças dos
respetivos repositórios.
