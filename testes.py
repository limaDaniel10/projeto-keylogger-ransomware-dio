import csv
from pathlib import Path
import unittest
from analisar import correlacionar
from arquivos import sinalizar


class TesteArquivos(unittest.TestCase):
    def test_volume_sem_perda(self):
        self.assertFalse(sinalizar(25, 0))

    def test_limite_de_volume(self):
        self.assertTrue(sinalizar(10, 1))
        self.assertFalse(sinalizar(9, 9))

    def test_inconsistencia(self):
        with self.assertRaises(ValueError):
            sinalizar(2, 3)


class TesteCorrelacao(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name("eventos.csv").open(encoding="utf-8-sig", newline="") as f:
            self.eventos = list(csv.DictReader(f))

    def test_separa_dispositivos_processos_e_ordem(self):
        self.assertEqual(list(correlacionar(reversed(self.eventos))), [("E04", "E05", 38)])

    def test_limite_inclusivo(self):
        self.assertEqual(len(list(correlacionar(self.eventos, 38))), 1)
        self.assertEqual(len(list(correlacionar(self.eventos, 37))), 0)

    def test_janela_maior(self):
        self.assertEqual(list(correlacionar(self.eventos, 180))[-1], ("E06", "E07", 180))

    def test_sem_eventos(self):
        self.assertEqual(list(correlacionar([])), [])


if __name__ == "__main__":
    unittest.main()
