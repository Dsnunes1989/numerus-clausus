"""Testes da leitura da data publicada pela SAP. Rodar: python3 -m unittest discover coleta/testes"""
import datetime
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atualizar import ler_data_sap  # noqa: E402

D = datetime.date


class LerDataSap(unittest.TestCase):
    def test_formato_novo(self):
        self.assertEqual(ler_data_sap("28/12/2026", D(2026, 12, 29)), "2026-12-28")
        self.assertEqual(ler_data_sap("29/12/2026", D(2026, 12, 30)), "2026-12-29")
        self.assertEqual(ler_data_sap("02/01/2027", D(2027, 1, 2)), "2027-01-02")

    def test_formato_antigo(self):
        self.assertEqual(ler_data_sap("23/dez.", D(2026, 12, 24)), "2026-12-23")
        self.assertEqual(ler_data_sap("9/mar.", D(2026, 3, 10)), "2026-03-09")

    def test_virada_do_ano_sem_ano(self):
        self.assertEqual(ler_data_sap("31/dez.", D(2027, 1, 2)), "2026-12-31")
        self.assertEqual(ler_data_sap("31/12", D(2027, 1, 2)), "2026-12-31")

    def test_variacoes(self):
        hoje = D(2026, 12, 30)
        for t in ["28/12/26", "28-12-2026", "28.12.2026", " 28/12/2026 ", "28/dez/2026", "28/dezembro"]:
            self.assertEqual(ler_data_sap(t, hoje), "2026-12-28", t)

    def test_recusa(self):
        hoje = D(2026, 12, 30)
        for t in [None, "", "abc", "32/12/2026", "28/13/2026", "05/01/2027", "28/xyz", "12/28/2026"]:
            self.assertIsNone(ler_data_sap(t, hoje), t)


if __name__ == "__main__":
    unittest.main()
