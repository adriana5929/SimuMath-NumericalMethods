"""Pruebas para el cálculo y presentación de la cota de Taylor."""

import math
import unittest

from utilidades.funciones import x
from interfaz.vista_taylor import VistaTaylor
from metodos.taylor import calcular_taylor


class EtiquetaFalsa:
    def configure(self, **valores):
        self.valores = valores


class PruebasCotaTaylor(unittest.TestCase):

    def test_exponencial(self):
        resultado = calcular_taylor("exp(x)", 0, 3, 0.5)
        self.assertTrue(resultado["cota_certificada"])
        self.assertAlmostEqual(resultado["M"], math.exp(0.5), places=10)
        self.assertAlmostEqual(
            resultado["cota_error"], math.exp(0.5) / 384, places=12
        )
        self.assertEqual(resultado["factorial_cota"], 24)
        self.assertEqual(resultado["intervalo_cota"], (0.0, 0.5))

    def test_polinomio(self):
        resultado = calcular_taylor("x**4", 0, 2, 1)
        self.assertTrue(resultado["cota_certificada"])
        self.assertEqual(resultado["derivada_residuo"], 24 * x)
        self.assertEqual(resultado["M"], 24.0)
        self.assertEqual(resultado["cota_error"], 4.0)

    def test_trigonometrica(self):
        resultado = calcular_taylor("sin(x)", 0, 2, 0.8)
        self.assertTrue(resultado["cota_certificada"])
        self.assertEqual(resultado["M"], 1.0)
        self.assertAlmostEqual(resultado["cota_error"], 0.8**3 / 6)

    def test_evaluacion_en_el_centro(self):
        resultado = calcular_taylor("exp(x)", 0, 3, 0)
        self.assertTrue(resultado["cota_certificada"])
        self.assertTrue(resultado["caso_centro_cota"])
        self.assertEqual(resultado["cota_error"], 0.0)

    def test_maximo_no_certificable_no_se_muestra_como_cota(self):
        resultado = calcular_taylor("sin(x**2)", 0, 2, 0.7)
        self.assertFalse(resultado["cota_certificada"])
        self.assertIsNone(resultado["cota_error"])
        self.assertIsNotNone(resultado["estimacion_M"])
        self.assertIn("certificar", resultado["diagnostico_cota"])

    def test_procedimiento_muestra_sustitucion_y_resultado(self):
        resultado = calcular_taylor("exp(x)", 0, 3, 0.5)
        vista = object.__new__(VistaTaylor)
        vista.resultado = resultado
        vista.texto_procedimiento = object()
        texto_guardado = {}
        vista.actualizar_textbox = (
            lambda componente, texto: texto_guardado.update(texto=texto)
        )

        vista.generar_procedimiento()
        texto = texto_guardado["texto"]
        for contenido in (
            "Derivada: exp(x)",
            "Intervalo para t: [0.0, 0.5]",
            "Factorial: (4)! = 24",
            "M = max",
            "Extremos/críticos",
            "Sustitución:",
            "Cota certificada:",
        ):
            with self.subTest(contenido=contenido):
                self.assertIn(contenido, texto)

    def test_interfaz_explicita_cota_no_certificada(self):
        resultado = calcular_taylor("sin(x**2)", 0, 2, 0.7)
        vista = object.__new__(VistaTaylor)
        vista.resultado = resultado
        vista.etiquetas_resultados = {"cota_error": EtiquetaFalsa()}
        vista.etiqueta_estado = EtiquetaFalsa()

        vista.mostrar_resultados()

        self.assertEqual(
            vista.etiquetas_resultados["cota_error"].valores["text"],
            "No certificada",
        )
        self.assertIn(
            resultado["diagnostico_cota"],
            vista.etiqueta_estado.valores["text"],
        )


if __name__ == "__main__":
    unittest.main()
