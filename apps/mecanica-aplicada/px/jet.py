# jet: derivadas exatas (1a e 2a) de expressoes em t.
# Parser proprio (sem eval nem sobrecarga de operadores, que o MicroPython pode
# nao suportar). Cada valor e um tuplo (f, f', f'').
import math


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _mul(a, b):
    return (a[0] * b[0], a[1] * b[0] + a[0] * b[1], a[2] * b[0] + 2 * a[1] * b[1] + a[0] * b[2])


def _inv(a):
    v = a[0]
    return (1 / v, -a[1] / (v * v), 2 * a[1] * a[1] / (v * v * v) - a[2] / (v * v))


def _ch(a, f, f1, f2):
    return (f, f1 * a[1], f2 * a[1] * a[1] + f1 * a[2])


def _exp(a):
    x = math.exp(a[0])
    return _ch(a, x, x, x)


def _log(a):
    x = a[0]
    return _ch(a, math.log(x), 1 / x, -1 / (x * x))


def _pow(a, b):
    if b[1] == 0 and b[2] == 0:
        n = b[0]
        if n == 0:
            return (1.0, 0.0, 0.0)
        v = a[0]
        f1 = n * v ** (n - 1)
        f2 = n * (n - 1) * v ** (n - 2) if n != 1 else 0.0
        return _ch(a, v ** n, f1, f2)
    return _exp(_mul(b, _log(a)))


def _sin(a):
    x = a[0]
    return _ch(a, math.sin(x), math.cos(x), -math.sin(x))


def _cos(a):
    x = a[0]
    return _ch(a, math.cos(x), -math.sin(x), -math.cos(x))


def _tan(a):
    x = a[0]
    c = math.cos(x)
    t = math.tan(x)
    return _ch(a, t, 1 / (c * c), 2 * t / (c * c))


def _sqrt(a):
    x = a[0]
    s = math.sqrt(x)
    if s == 0:
        return (0.0, 0.0, 0.0)
    return _ch(a, s, 0.5 / s, -0.25 / (s * x))


_F = {"sin": _sin, "cos": _cos, "tan": _tan, "exp": _exp, "log": _log, "ln": _log, "sqrt": _sqrt}


class _P:
    def __init__(self, s, t):
        self.s = s.replace(" ", "").replace("**", "^")
        self.i = 0
        self.t = (t, 1.0, 0.0)

    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ""

    def expr(self):
        a = self.term()
        while self.peek() in ("+", "-") and self.peek():
            op = self.peek()
            self.i += 1
            b = self.term()
            a = _add(a, b) if op == "+" else _sub(a, b)
        return a

    def term(self):
        a = self.unary()
        while True:
            c = self.peek()
            if c == "*":
                self.i += 1
                a = _mul(a, self.unary())
            elif c == "/":
                self.i += 1
                a = _mul(a, _inv(self.unary()))
            elif c and (c.isalpha() or c.isdigit() or c in ".("):
                a = _mul(a, self.power())     # multiplicacao implicita: 2t, 3sin(t)
            else:
                return a

    def unary(self):
        c = self.peek()
        if c == "-":
            self.i += 1
            a = self.unary()
            return (-a[0], -a[1], -a[2])
        if c == "+":
            self.i += 1
            return self.unary()
        return self.power()

    def power(self):
        a = self.atom()
        if self.peek() == "^":
            self.i += 1
            return _pow(a, self.unary())
        return a

    def atom(self):
        s = self.s
        c = self.peek()
        if c == "(":
            self.i += 1
            a = self.expr()
            if self.peek() != ")":
                raise ValueError("falta )")
            self.i += 1
            return a
        if c.isdigit() or c == ".":
            j = self.i
            while j < len(s) and (s[j].isdigit() or s[j] == "."):
                j += 1
            if j < len(s) and s[j] == "e" and j + 1 < len(s) and (s[j + 1].isdigit() or s[j + 1] in "+-"):
                j += 2
                while j < len(s) and s[j].isdigit():
                    j += 1
            v = float(s[self.i:j])
            self.i = j
            return (v, 0.0, 0.0)
        if c.isalpha():
            for name in ("sqrt", "sin", "cos", "tan", "exp", "log", "ln"):
                if s[self.i:self.i + len(name) + 1] == name + "(":
                    self.i += len(name) + 1
                    a = self.expr()
                    if self.peek() != ")":
                        raise ValueError("falta )")
                    self.i += 1
                    return _F[name](a)
            if s[self.i:self.i + 2] == "pi":
                self.i += 2
                return (math.pi, 0.0, 0.0)
            if c == "t":
                self.i += 1
                return self.t
            if c == "e":
                self.i += 1
                return (math.e, 0.0, 0.0)
        raise ValueError("simbolo inesperado '" + c + "'")


def ev(expr, t):
    """Devolve (f(t), f'(t), f''(t)) para a expressao em t (ex.: '4*t^2-1')."""
    p = _P(expr, float(t))
    try:
        r = p.expr()
        if p.i != len(p.s):
            raise ValueError("sobra '" + p.s[p.i:] + "'")
    except (ValueError, ZeroDivisionError, OverflowError) as e:
        raise ValueError("Expressao invalida: " + expr + " (" + str(e) + ")")
    except IndexError:
        raise ValueError("Expressao invalida: " + expr)
    return r
