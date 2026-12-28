"""Testes com arquivos inventados (nada do jogo) e validação de traducao/*.jsonl."""
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
import dow_ptbr as mod  # noqa: E402

INGLES = [("1", "Yes"), ("2", "Hello %1NAME%"), ("3", ""), ("linha solta", None), ("4", "Blood Red"), ("5", "No")]
PORTUGUES = {"1": "Sim", "2": "Olá, %1NAME%", "5": "Não"}


class Traducao(unittest.TestCase):
    """Formato dos arquivos de tradução."""

    def test_formato(self):
        for nome in mod.UCS:
            with open(os.path.join(RAIZ, "traducao", nome + ".jsonl"), encoding="utf-8") as f:
                registros = [json.loads(linha) for linha in f]
            ids = [r["id"] for r in registros]
            self.assertEqual(len(ids), len(set(ids)), f"{nome}: ids repetidos")
            for r in registros:
                with self.subTest(arquivo=nome, id=r["id"]):
                    self.assertEqual(set(r), {"id", "antes_sha1", "texto"})
                    self.assertRegex(r["antes_sha1"], r"^[0-9a-f]{12}$")
                    self.assertTrue(r["texto"].strip(), "texto vazio")
                    self.assertIsNone(re.search(r"[\r\n]", r["texto"]), "quebra de linha")
                    self.assertNotEqual(mod.assinatura(r["texto"]), r["antes_sha1"], "igual ao inglês")


class Instalador(unittest.TestCase):
    def setUp(self):
        for alvo in ("jogo", "dados"):
            tmp = tempfile.TemporaryDirectory()
            self.addCleanup(tmp.cleanup)
            setattr(self, alvo, tmp.name)
        with open(os.path.join(self.jogo, "W40k.exe"), "wb"):
            pass
        for nome, relativo in mod.UCS.items():
            os.makedirs(os.path.dirname(self.caminho(nome)))
            mod.gravar_ucs(self.caminho(nome), INGLES)
            self.traduzir(nome, PORTUGUES)
        for alteracao in (mock.patch.object(mod, "TRADUCAO", self.dados),
                          mock.patch.object(mod, "exigir_jogo_fechado")):
            alteracao.start()
            self.addCleanup(alteracao.stop)

    def caminho(self, nome):
        return os.path.join(self.jogo, mod.UCS[nome])

    def traduzir(self, nome, textos):
        ingles = dict(INGLES)
        with open(os.path.join(self.dados, nome + ".jsonl"), "w", encoding="utf-8") as f:
            for i, texto in textos.items():
                f.write(json.dumps({"id": i, "antes_sha1": mod.assinatura(ingles[i]), "texto": texto}) + "\n")

    def bytes_do_jogo(self):
        resultado = {}
        for nome in mod.UCS:
            with open(self.caminho(nome), "rb") as f:
                resultado[nome] = f.read()
        return resultado

    def rodar(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            codigo = mod.main([*args, "--jogo", self.jogo])
        return codigo, saida.getvalue()

    def test_instalar_duas_vezes_e_desinstalar(self):
        original = self.bytes_do_jogo()
        for _ in range(2):
            self.assertEqual(self.rodar("instalar")[0], 0)
            self.assertEqual(mod.ler_ucs(self.caminho("w40k")),
                             [(i, PORTUGUES.get(i, t)) for i, t in INGLES])
        self.assertEqual(self.rodar("desinstalar")[0], 0)
        self.assertEqual(self.bytes_do_jogo(), original)

    def test_atualizar_a_traducao(self):
        self.rodar("instalar")
        self.traduzir("w40k", {**PORTUGUES, "5": "Negativo"})
        self.assertEqual(self.rodar("instalar")[0], 0)
        self.assertEqual(dict(mod.ler_ucs(self.caminho("w40k")))["5"], "Negativo")

    def test_texto_novo_no_jogo_fica_em_ingles(self):
        mod.gravar_ucs(self.caminho("w40k"), [(i, "Nope" if i == "5" else t) for i, t in INGLES])
        codigo, saida = self.rodar("instalar")
        self.assertEqual(codigo, 0)
        self.assertEqual(dict(mod.ler_ucs(self.caminho("w40k")))["5"], "Nope")
        self.assertIn("texto 5: o texto original mudou", saida)

    def test_placeholder_errado_fica_em_ingles(self):
        self.traduzir("w40k", {**PORTUGUES, "2": "Olá, %1NOME%"})
        self.rodar("instalar")
        self.assertEqual(dict(mod.ler_ucs(self.caminho("w40k")))["2"], "Hello %1NAME%")

    def test_arquivo_desconhecido_nao_altera_nada(self):
        mod.gravar_ucs(self.caminho("wxp"), [("1", "Oui"), ("2", "Salut"), ("5", "Non")])
        antes = self.bytes_do_jogo()
        self.assertEqual(self.rodar("instalar")[0], 1)
        self.assertEqual(self.bytes_do_jogo(), antes)

    def test_sem_winter_assault(self):
        os.remove(self.caminho("wxp"))
        self.assertEqual(self.rodar("instalar")[0], 0)

    def test_jogo_nao_encontrado(self):
        os.remove(os.path.join(self.jogo, "W40k.exe"))
        self.assertEqual(self.rodar("instalar")[0], 1)


if __name__ == "__main__":
    unittest.main()
