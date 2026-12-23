"""Testes do exercício de manipulação de datas e valores fictícios."""
import io
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from unittest.mock import patch

import Juros


class DataFixa(datetime):
    @classmethod
    def now(cls):
        return cls(2026, 12, 23, 12)


class TestJuros(unittest.TestCase):
    def setUp(self):
        patcher = patch.object(Juros, "datetime", DataFixa)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_valor_negativo_ou_nao_finito(self):
        for valor in (-1.0, float("nan"), float("inf"), float("-inf")):
            with self.subTest(valor=valor):
                juros, mensagem = Juros.calcular_juros(valor, "22/12/2026")
                self.assertIsNone(juros)
                self.assertIn("Valor inválido", mensagem)

    def test_resultado_nao_finito(self):
        juros, mensagem = Juros.calcular_juros(1e308, "01/01/2020")
        self.assertIsNone(juros)
        self.assertIn("Resultado fora do limite", mensagem)

    def test_data_invalida(self):
        juros, mensagem = Juros.calcular_juros(100, "31/02/2026")
        self.assertIsNone(juros)
        self.assertIn("Data inválida", mensagem)

    def test_data_futura(self):
        juros, mensagem = Juros.calcular_juros(100, "24/12/2026")
        self.assertEqual(juros, 0)
        self.assertIn("ainda não chegou", mensagem)

    def test_vencimento_hoje(self):
        juros, mensagem = Juros.calcular_juros(100, "23/12/2026")
        self.assertEqual(juros, 0)
        self.assertIn("0 dias", mensagem)

    def test_atraso_de_dois_dias(self):
        juros, mensagem = Juros.calcular_juros(100, "21/12/2026")
        self.assertAlmostEqual(juros, 5.0)
        self.assertIn("2 dias", mensagem)

    def test_valor_zero(self):
        juros, _ = Juros.calcular_juros(0, "21/12/2026")
        self.assertEqual(juros, 0)

    def test_terminal_nao_exibe_resultado_invalido(self):
        saida = io.StringIO()
        with patch("builtins.input", side_effect=["nan", "21/12/2026"]):
            with redirect_stdout(saida):
                Juros.main()
        self.assertIn("Valor inválido", saida.getvalue())
        self.assertNotIn("Juros: R$", saida.getvalue())


if __name__ == "__main__":
    unittest.main()
