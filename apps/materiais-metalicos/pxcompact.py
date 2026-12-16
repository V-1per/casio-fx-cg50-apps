"""Compactacao de codigo (copiado do build.py de Circuitos/Mecanica Aplicada)."""
import ast

MAX_LINE = 250        # a calculadora rejeita linhas com mais de 255 caracteres


def drop_docstrings(code):
    """Remove module/function docstrings (dead weight on the calculator)."""
    tree = ast.parse(code)
    spans = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if (isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
                    and isinstance(first.value.value, str) and len(node.body) > 1):
                spans.append((first.lineno, first.end_lineno))
    lines = code.splitlines()
    for a, b in sorted(spans, reverse=True):
        del lines[a - 1:b]
    return "\n".join(lines) + "\n"




def minify(code):
    """Re-indent with 1 space per level, keeping multi-line string contents intact.

    Lines that start inside a multi-line string are left untouched; every other
    line's leading whitespace (always a multiple of 4 in our sources) becomes
    1 space per level. Bracket continuation lines may use any indentation.
    """
    import io
    import tokenize
    protected = set()
    for tok in tokenize.generate_tokens(io.StringIO(code).readline):
        if tok.type == tokenize.STRING and tok.end[0] > tok.start[0]:
            protected.update(range(tok.start[0] + 1, tok.end[0] + 1))
    out = []
    for i, line in enumerate(code.splitlines(), 1):
        if i in protected:
            out.append(line)
            continue
        body = line.lstrip(" ")
        n = len(line) - len(body)
        out.append(" " * (n // 4 + (1 if n % 4 else 0)) + body)
    return "\n".join(out) + "\n"




COMPOUND = {"if", "elif", "else", "for", "while", "def", "class", "try",
            "except", "finally", "with", "@"}


def pack(code):
    """Join consecutive simple one-line statements at the same indent with '; '.

    Only single-physical-line logical lines are joined, never compound
    statements or anything inside brackets/strings spanning lines. The caller
    verifies the AST is unchanged, so a mistake here can never ship.
    """
    import io
    import tokenize
    lines = code.splitlines()
    logical = []  # (start_row, end_row, first_token)
    start, first = None, None
    comments = {}  # row -> column where a trailing comment starts
    for tok in tokenize.generate_tokens(io.StringIO(code).readline):
        if tok.type == tokenize.COMMENT:
            comments[tok.start[0]] = tok.start[1]
            continue
        if tok.type in (tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING):
            continue
        if tok.type == tokenize.ENDMARKER:
            break
        if start is None:
            start, first = tok.start[0], tok.string
        if tok.type == tokenize.NEWLINE:
            logical.append((start, tok.start[0], first))
            start = None
    # Drop trailing comments first, otherwise "a=1  # x; b=2" would comment out b.
    for row, col in comments.items():
        lines[row - 1] = lines[row - 1][:col].rstrip()
    out = []
    prev_indent = None
    for s, e, first in logical:
        block = lines[s - 1:e]
        text = block[0]
        indent = len(text) - len(text.lstrip(" "))
        simple = s == e and first not in COMPOUND and not text.rstrip().endswith(":")
        if (simple and prev_indent == indent and out
                and len(out[-1]) + 2 + len(text.strip()) <= MAX_LINE):
            out[-1] = out[-1] + "; " + text.strip()
        else:
            out.extend(block)
        prev_indent = indent if simple else None
    return "\n".join(out) + "\n"


