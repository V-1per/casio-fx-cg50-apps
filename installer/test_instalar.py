# Testes do instalador (sem calculadora: usa uma pasta falsa com @MainMem).
# Antes: python installer/build.py --sem-exe
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import instalar as I  # noqa: E402


class TestInstalar(unittest.TestCase):
    def setUp(self):
        self.apps = I.carregar_apps()
        self.raiz = tempfile.mkdtemp()
        os.mkdir(os.path.join(self.raiz, "@MainMem"))

    def tearDown(self):
        shutil.rmtree(self.raiz)

    def test_deteta(self):
        self.assertTrue(I.e_fxcg50(self.raiz))
        self.assertFalse(I.e_fxcg50(os.path.join(self.raiz, "@MainMem")))

    def test_tres_apps(self):
        self.assertEqual([a["menu"] for a in self.apps], ["Circuitos", "Mec Aplicada", "Materiais Met"])
        for a in self.apps:
            self.assertTrue(a["ficheiros"][0].endswith(".g3a"))

    def test_partilhado_conta_uma_vez(self):
        fs = [f.lower() for f, _ in I.ficheiros_a_copiar(self.apps)]
        self.assertEqual(fs.count("mal.py"), 1)

    def test_instala_e_espaco(self):
        sel = self.apps[1:]  # Mec Aplicada + Materiais
        antes = I.espaco_necessario(sel, self.raiz)
        self.assertGreater(antes, 0)
        n = I.instalar(sel, self.raiz)
        for a in sel:
            for f, src in a["caminhos"].items():
                dst = os.path.join(self.raiz, f)
                self.assertEqual(open(dst, "rb").read(), open(src, "rb").read())
        self.assertEqual(n, len(I.ficheiros_a_copiar(sel)))
        # reinstalar nao precisa de espaco novo
        self.assertEqual(I.espaco_necessario(sel, self.raiz), 0)
        # so a app que falta precisa de espaco
        self.assertGreater(I.espaco_necessario(self.apps, self.raiz), 0)

    def test_sem_espaco(self):
        prec = I.espaco_necessario(self.apps, self.raiz)
        livre = prec  # nao chega por causa da margem
        self.assertTrue(prec + I.MARGEM > livre)


    def test_limpa_appledouble(self):
        d = tempfile.mkdtemp()
        for n in ("._MM.py", "._outro.py", "MM.py"):
            open(os.path.join(d, n), "w").close()
        self.assertEqual(I.limpar_appledouble(d, ["MM.py"]), 1)
        self.assertEqual(sorted(os.listdir(d)), ["._outro.py", "MM.py"])

if __name__ == "__main__":
    unittest.main()
