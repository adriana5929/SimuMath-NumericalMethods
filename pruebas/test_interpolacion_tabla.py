"""Regresión para Newton con datos tabulados y nodos no ordenados."""

import unittest

from interfaz.vista_interpolacion import VistaInterpolacion
from metodos.diferencias_divididas import calcular_diferencias_divididas


class PruebasInterpolacionTabla(unittest.TestCase):

    def test_datos_de_captura_producen_interpolante_correcto(self):
        resultado = calcular_diferencias_divididas(
            [4, 1, 2],
            1.5,
            valores=[1, 3, 7],
        )

        self.assertEqual(
            resultado["tabla"],
            [
                [1.0, -2 / 3, -7 / 3],
                [3.0, 4.0, None],
                [7.0, None, None],
            ],
        )
        self.assertAlmostEqual(resultado["valor_aproximado"], 5.583333333333333)
        self.assertIsNone(resultado["valor_exacto"])
        self.assertIsNone(resultado["error_absoluto"])
        self.assertIsNone(resultado["cota_error"])

    def test_vista_presenta_la_base_de_newton_sin_expandir(self):
        resultado = calcular_diferencias_divididas(
            [4, 1, 2], 1.5, valores=[1, 3, 7]
        )
        vista = object.__new__(VistaInterpolacion)

        forma = vista.forma_newton(resultado)

        self.assertIn("1", forma)
        self.assertIn("(x - (4))", forma)
        self.assertIn("(x - (1))", forma)
        self.assertIn("0.6666666667", forma)
        self.assertIn("2.333333333", forma)


if __name__ == "__main__":
    unittest.main()
