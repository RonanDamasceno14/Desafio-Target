import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import Estoque


class TestEstoque(unittest.TestCase):
    def setUp(self):
        estoque = [
            {"codigoProduto": 101, "descricaoProduto": "Caneta", "estoque": 10},
            {"codigoProduto": 102, "descricaoProduto": "Caderno", "estoque": 5},
        ]
        patcher = patch.object(Estoque, "estoque", estoque)
        patcher.start()
        self.addCleanup(patcher.stop)

    def movimentar(self, codigo, quantidade, descricao="Teste"):
        saida = io.StringIO()
        with patch("builtins.input", side_effect=[codigo, quantidade, descricao]):
            with redirect_stdout(saida):
                Estoque.movimentar_estoque()
        return saida.getvalue()

    def test_entrada_aumenta_estoque(self):
        mensagem = self.movimentar("101", "3")
        self.assertEqual(Estoque.estoque[0]["estoque"], 13)
        self.assertEqual(Estoque.estoque[1]["estoque"], 5)
        self.assertIn("Movimentação registrada com sucesso", mensagem)
        self.assertIn("ID:", mensagem)

    def test_saida_reduz_estoque(self):
        mensagem = self.movimentar("101", "-4")
        self.assertEqual(Estoque.estoque[0]["estoque"], 6)
        self.assertIn("Movimentação registrada com sucesso", mensagem)

    def test_saida_exata_zera_estoque(self):
        mensagem = self.movimentar("101", "-10")
        self.assertEqual(Estoque.estoque[0]["estoque"], 0)
        self.assertIn("Movimentação registrada com sucesso", mensagem)

    def test_saida_acima_do_saldo_rejeitada(self):
        mensagem = self.movimentar("101", "-11")
        self.assertEqual(Estoque.estoque[0]["estoque"], 10)
        self.assertIn("Estoque insuficiente", mensagem)
        self.assertNotIn("ID:", mensagem)

    def test_movimentacao_zero_rejeitada(self):
        mensagem = self.movimentar("101", "0")
        self.assertEqual(Estoque.estoque[0]["estoque"], 10)
        self.assertIn("Quantidade deve ser diferente de zero", mensagem)
        self.assertNotIn("ID:", mensagem)

    def test_produto_desconhecido_rejeitado(self):
        mensagem = self.movimentar("999", "2")
        self.assertEqual([p["estoque"] for p in Estoque.estoque], [10, 5])
        self.assertIn("Produto não encontrado", mensagem)
        self.assertNotIn("ID:", mensagem)

    def test_quantidade_nao_inteira_rejeitada(self):
        mensagem = self.movimentar("101", "2.5")
        self.assertEqual(Estoque.estoque[0]["estoque"], 10)
        self.assertIn("Entrada inválida", mensagem)
        self.assertNotIn("ID:", mensagem)

    def test_importacao_nao_executa_menu(self):
        processo = subprocess.run(
            [sys.executable, "-c", "import Estoque"],
            cwd=Path(__file__).resolve().parents[1],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(processo.returncode, 0, processo.stderr)
        self.assertEqual(processo.stdout, "")


if __name__ == "__main__":
    unittest.main()
