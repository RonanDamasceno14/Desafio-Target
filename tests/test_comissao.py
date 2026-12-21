import subprocess
import sys
import unittest
from pathlib import Path

from Comissao import calcular_comissao

RAIZ = Path(__file__).resolve().parents[1]


class TestComissao(unittest.TestCase):
    def test_limites_das_faixas(self):
        casos = [
            (0, 0),
            (99.99, 0),
            (100, 1),
            (499.99, 4.9999),
            (500, 25),
            (1000, 50),
        ]
        for valor, esperado in casos:
            with self.subTest(valor=valor):
                self.assertAlmostEqual(calcular_comissao(valor), esperado)

    def test_importacao_sem_gerar_relatorio(self):
        processo = subprocess.run(
            [sys.executable, "-X", "utf8", "-c", "import Comissao"],
            cwd=RAIZ,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(processo.stdout, "")

    def test_execucao_direta_exibe_totais(self):
        processo = subprocess.run(
            [sys.executable, "-X", "utf8", "Comissao.py"],
            cwd=RAIZ,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertIn("--- Totais por Vendedor ---", processo.stdout)
        for vendedor in ("João Silva", "Maria Souza", "Carlos Oliveira", "Ana Lima"):
            self.assertIn(f"{vendedor}: R$", processo.stdout)


if __name__ == "__main__":
    unittest.main()
