"""Pruebas de regresión para la cota del error de interpolación."""

import unittest

from metodos.diferencias_divididas import calcular_diferencias_divididas
from metodos.lagrange import calcular_lagrange
from interfaz.vista_interpolacion import VistaInterpolacion


METODOS = (
    calcular_lagrange,
    calcular_diferencias_divididas,
)


class PruebasCotaInterpolacion(unittest.TestCase):

    class EtiquetaFalsa:
        def configure(self, **valores):
            self.valores = valores

    def comprobar_cota(self, funcion, nodos, punto, M_esperado, cota_esperada):
        for metodo in METODOS:
            with self.subTest(metodo=metodo.__name__, funcion=funcion):
                resultado = metodo(
                    nodos,
                    punto,
                    funcion_texto=funcion,
                )
                self.assertTrue(resultado["cota_certificada"])
                self.assertIsNone(resultado["diagnostico_cota"])
                self.assertAlmostEqual(resultado["M"], M_esperado, places=10)
                self.assertAlmostEqual(
                    resultado["cota_error"], cota_esperada, places=10
                )
                self.assertIsNotNone(resultado["intervalo_cota"])
                self.assertIsNotNone(resultado["factorial_cota"])
                self.assertIsNotNone(
                    resultado["producto_diferencias_expresion"]
                )

    def test_cota_coseno(self):
        import math

        self.comprobar_cota(
            "cos(x)", [0, 0.6, 0.9], 0.45,
            math.sin(0.9), 0.003965592479989135,
        )

    def test_cota_polinomio(self):
        self.comprobar_cota(
            "x**3", [0, 1, 2], 0.5, 6.0, 0.375,
        )

    def test_cota_exponencial(self):
        import math

        # Producto = 3/64; la cota exacta es e/128.
        self.comprobar_cota(
            "exp(x)", [0, 0.5, 1], 0.25,
            math.e, math.e / 128,
        )

    def test_evaluacion_en_nodo(self):
        for metodo in METODOS:
            with self.subTest(metodo=metodo.__name__):
                resultado = metodo(
                    [0, 0.6, 0.9],
                    0.6,
                    funcion_texto="cos(x)",
                )
                self.assertTrue(resultado["cota_certificada"])
                self.assertTrue(resultado["caso_nodo_cota"])
                self.assertEqual(resultado["producto_diferencias"], 0.0)
                self.assertEqual(resultado["cota_error"], 0.0)

    def test_extrapolacion_extiende_intervalo(self):
        import math

        resultado = calcular_lagrange(
            [0, 0.6, 0.9],
            1.2,
            funcion_texto="cos(x)",
        )
        self.assertTrue(resultado["extrapolacion"])
        self.assertTrue(resultado["cota_certificada"])
        self.assertEqual(resultado["intervalo_cota"], (0.0, 1.2))
        self.assertAlmostEqual(resultado["M"], math.sin(1.2), places=10)

    def test_estimacion_no_se_presenta_como_cota(self):
        resultado = calcular_diferencias_divididas(
            [0, 0.4, 0.7],
            0.5,
            funcion_texto="sin(x**2)",
        )
        self.assertFalse(resultado["cota_certificada"])
        self.assertIsNone(resultado["cota_error"])
        self.assertIsNotNone(resultado["estimacion_M"])
        self.assertIn("no pudo certificar", resultado["diagnostico_cota"])

    def test_procedimiento_muestra_los_datos_de_la_cota(self):
        resultado = calcular_lagrange(
            [0, 0.6, 0.9], 0.45, funcion_texto="cos(x)"
        )
        vista = object.__new__(VistaInterpolacion)
        vista.resultado = resultado
        procedimiento = vista.procedimiento_error()

        for texto in (
            "Derivada de orden 3",
            "Intervalo cerrado usado",
            "M = max",
            "Factorial: (3)! = 6",
            "Producto de diferencias",
            "Sustitución:",
            "Cota del error:",
        ):
            with self.subTest(texto=texto):
                self.assertIn(texto, procedimiento)

    def test_interfaz_explica_cota_no_certificada(self):
        resultado = calcular_lagrange(
            [0, 0.4, 0.7], 0.5, funcion_texto="sin(x**2)"
        )
        vista = object.__new__(VistaInterpolacion)
        vista.resultado = resultado
        vista.etiquetas_resultados = {
            clave: self.EtiquetaFalsa()
            for clave in (
                "valor_exacto", "valor_aproximado", "error_absoluto",
                "error_relativo", "error_porcentual", "cota_error",
            )
        }
        vista.etiqueta_estado = self.EtiquetaFalsa()

        vista.mostrar_resultados()

        self.assertEqual(
            vista.etiquetas_resultados["cota_error"].valores["text"],
            "No certificada",
        )
        self.assertIn(
            "Cota no certificada:",
            vista.etiqueta_estado.valores["text"],
        )
        self.assertIn(
            resultado["diagnostico_cota"],
            vista.etiqueta_estado.valores["text"],
        )


if __name__ == "__main__":
    unittest.main()
