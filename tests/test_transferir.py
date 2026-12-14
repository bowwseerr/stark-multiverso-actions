import unittest

from multiverso import universos, transferir_heroe


class TestTransferirHeroe(unittest.TestCase):

    def setUp(self):
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor"],
            "Tierra-838": ["Thor"],
        })

    def test_transferencia_normal(self):
        self.assertTrue(transferir_heroe("Tierra-616", "Tierra-838", "Iron Man"))
        self.assertEqual(universos["Tierra-616"], ["Thor"])
        self.assertEqual(universos["Tierra-838"], ["Thor", "Iron Man"])

    def test_heroe_ya_en_destino(self):
        self.assertFalse(transferir_heroe("Tierra-616", "Tierra-838", "Thor"))
        self.assertIn("Thor", universos["Tierra-616"])
        self.assertEqual(universos["Tierra-838"], ["Thor"])

    def test_universo_inexistente(self):
        self.assertFalse(transferir_heroe("Tierra-616", "Tierra-999", "Iron Man"))
        self.assertIn("Iron Man", universos["Tierra-616"])
