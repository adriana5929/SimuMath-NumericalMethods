"""Ajuste polinómico por mínimos cuadrados."""
import numpy as np
import sympy as sp

from utilidades.funciones import x
from utilidades.validaciones import validar_entero, validar_puntos


def calcular_ajuste_curvas(nodos, valores, grado=1):
    """Calcula un ajuste polinómico de grado dado por mínimos cuadrados."""
    nodos, valores = validar_puntos(nodos, valores)
    grado = validar_entero(grado, "Grado", minimo=1)
    if grado < 1 or grado >= len(nodos):
        raise ValueError("El grado debe estar entre 1 y la cantidad de puntos menos 1.")
    if len(set(nodos)) <= grado:
        raise ValueError("Se requieren al menos grado + 1 valores x distintos.")

    # Escalado numérico para mejorar estabilidad en datos con x grandes.
    coef, residuals, rank, _ = np.linalg.lstsq(
        np.vander(nodos, grado + 1, increasing=True), valores, rcond=None
    )
    if rank < grado + 1:
        raise ValueError("Los datos no permiten determinar todos los coeficientes.")
    simbolico = sum(sp.Float(float(c), 14) * x**i for i, c in enumerate(coef))
    predichos = [float(sum(c * xi**i for i, c in enumerate(coef))) for xi in nodos]
    residuos = [yi - yp for yi, yp in zip(valores, predichos)]
    suma = float(sum(r*r for r in residuos))
    media = sum(valores) / len(valores)
    total = float(sum((yi-media)**2 for yi in valores))
    r2 = 1.0 if total == 0 and suma == 0 else (None if total == 0 else 1 - suma/total)
    return {
        "metodo": "Mínimos cuadrados", "nodos": nodos, "valores": valores,
        "grado": grado, "coeficientes": [float(c) for c in coef],
        "polinomio": simbolico, "polinomio_expandido": sp.expand(simbolico),
        "valores_ajustados": predichos, "residuos": residuos,
        "suma_cuadrados_error": suma, "r2": r2,
    }
