import unittest
from pathlib import Path

from bi import carregar, resumo

CSV = Path(__file__).resolve().parents[1] / "dados" / "vendas.csv"


class BiTeste(unittest.TestCase):
    def test_resumo(self):
        resultado = resumo(carregar(CSV))
        self.assertGreater(resultado["total"], 0)
        self.assertEqual(resultado["por_mes"][0]["mes"], "2024-09")
        self.assertEqual(resultado["por_mes"][-1]["mes"], "2025-11")
        self.assertEqual(resultado["top_produto"]["nome"], "Arroz 25kg")
        self.assertEqual(len(resultado["por_mes"]), 15)
        self.assertIsNotNone(resultado["crescimento"])


if __name__ == "__main__":
    unittest.main()
