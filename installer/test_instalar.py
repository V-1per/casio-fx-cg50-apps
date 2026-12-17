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
        todas = I.carregar_apps()
        self.apps = [a for a in todas if a["tipo"] == "icone"]
        self.lite = [a for a in todas if a["tipo"] == "lite"]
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
        n, _ = I.instalar(sel, self.raiz)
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

    def test_estado_e_verificar(self):
        mm = self.apps[2]
        self.assertEqual(I.estado_app(mm, self.raiz)[0], "nao instalada")
        I.instalar([mm], self.raiz)
        self.assertEqual(I.estado_app(mm, self.raiz), ("instalada", [], []))
        self.assertEqual(I.verificar([mm], self.raiz), [])
        # apagar um ficheiro -> incompleta, com o nome do que falta
        os.remove(os.path.join(self.raiz, "mm3.py"))
        e, faltam, dif = I.estado_app(mm, self.raiz)
        self.assertEqual((e, faltam), ("incompleta", ["mm3.py"]))
        self.assertIn("mm3.py", I.relatorio([mm], self.raiz))
        # estragar outro -> aparece como diferente e verificar() apanha-o
        open(os.path.join(self.raiz, "mm1.py"), "wb").write(b"x")
        self.assertIn("mm1.py", I.estado_app(mm, self.raiz)[2])
        self.assertEqual(sorted(I.verificar([mm], self.raiz)), ["mm1.py", "mm3.py"])
        # reinstalar corrige tudo
        I.instalar([mm], self.raiz)
        self.assertEqual(I.estado_app(mm, self.raiz)[0], "instalada")

    def test_maiusculas(self):
        # o FAT nao distingue maiusculas: MM.PY ja conta como MM.py
        mm = self.apps[2]
        I.instalar([mm], self.raiz)
        os.rename(os.path.join(self.raiz, "MM.py"), os.path.join(self.raiz, "x.tmp"))
        os.rename(os.path.join(self.raiz, "x.tmp"), os.path.join(self.raiz, "MM.PY"))
        self.assertEqual(I.estado_app(mm, self.raiz)[0], "instalada")

    def test_versao_lite(self):
        self.assertEqual([a["menu"] for a in self.lite], ["Circuito/INICIO", "MecAplic/INICIO", "MatMetal/INICIO"])
        for a in self.lite:
            self.assertFalse(any(f.endswith(".g3a") for f in a["ficheiros"]))
            for f in a["ficheiros"]:
                for parte in f[:-3].split("/"):
                    self.assertLessEqual(len(parte), 8, f)   # nomes curtos para o Python da Casio
            pasta = a["menu"].split("/")[0]
            self.assertEqual(sorted({f.split("/")[1] for f in a["ficheiros"]}), ["INICIO.py", "sources"])
            self.assertTrue(all(f.startswith(pasta + "/") for f in a["ficheiros"]))
        # as duas versoes podem estar na mesma calculadora sem ficheiros em comum
        ic = {f.lower() for f, _ in I.ficheiros_a_copiar(self.apps)}
        tx = {f.lower() for f, _ in I.ficheiros_a_copiar(self.lite)}
        self.assertEqual(ic & tx, set())
        I.instalar(self.lite, self.raiz)
        for a in self.lite:
            self.assertEqual(I.estado_app(a, self.raiz)[0], "instalada")

    def test_apaga_versao_anterior(self):
        todas = self.apps + self.lite
        mm, ma = self.lite[2], self.lite[1]
        # simula a versao de texto (v1.1) de MM e de MA na calculadora, e um ficheiro do utilizador
        for a in (mm, ma):
            for f in a["antigos"][0]:
                open(os.path.join(self.raiz, f), "w").write("velho")
        for f in mm["antigos"][1]:      # e a LITE de teste na raiz (CElite.py, lmm7.py...)
            open(os.path.join(self.raiz, f), "w").write("velho")
        open(os.path.join(self.raiz, "teste.py"), "w").write("meu")
        open(os.path.join(self.raiz, "._MMtexto.py"), "w").write("mac")
        self.assertIn("MMtexto.py", mm["antigos"][0])
        self.assertIn("tmal.py", mm["antigos"][0])
        self.assertIn("lmm7.py", mm["antigos"][1])
        # instalar so MM: apaga a versao antiga de MM, mas tmal.py fica (o MAtexto antigo precisa dele)
        n, apagados = I.instalar([mm], self.raiz, todas=todas)
        fs = os.listdir(self.raiz)
        self.assertNotIn("MMtexto.py", fs)
        self.assertNotIn("tmm7.py", fs)
        self.assertNotIn("lmm7.py", fs)
        self.assertNotIn("MMlite.py", fs)
        self.assertTrue(os.path.isfile(os.path.join(self.raiz, "MatMetal", "sources", "mm7.py")))
        self.assertNotIn("._MMtexto.py", fs)
        self.assertIn("tmal.py", fs)
        self.assertIn("MAtexto.py", fs)
        self.assertIn("teste.py", fs)
        self.assertGreater(apagados, 5)
        # instalar MA (versao normal): ja nada antigo fica
        I.instalar([self.apps[1]], self.raiz, todas=todas)
        fs = os.listdir(self.raiz)
        self.assertFalse([f for f in fs if f.endswith("texto.py") or f in ("tmal.py", "tgint.py")])
        self.assertEqual(I.antigos_presentes(todas, self.raiz, todas), [])
        self.assertIn("teste.py", fs)

if __name__ == "__main__":
    unittest.main()
