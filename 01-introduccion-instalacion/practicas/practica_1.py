"""Práctica 1: dibujar y guardar una figura con sus partes.

La lección de conceptos básicos enseña a crear la figura, ponerle título y
nombres de ejes, y guardarla. Aquí dibujas tú el gráfico de canales de 2025
y compruebas que sus partes están bien.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-introduccion-instalacion/practicas/practica_1.py

La figura se guarda en `salidas/`, en la raíz del repositorio. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "datos"
SALIDAS = RAIZ / "salidas"


def importe_por_canal() -> pd.Series:
    """Devuelve el importe vendido en cada canal en 2025, de menor a mayor."""
    raise NotImplementedError


def dibuja_canal(canales: pd.Series):
    """Devuelve la figura y los ejes del gráfico de barras de canales.

    Barras horizontales (`barh`), con título "Ventas por canal en 2025",
    nombre del eje horizontal "Importe (€)" y sin leyenda. No la guardes
    todavía: eso lo hace el bloque de comprobaciones.
    """
    raise NotImplementedError


if __name__ == "__main__":
    SALIDAS.mkdir(exist_ok=True)
    canales = importe_por_canal()
    fig, ax = dibuja_canal(canales)

    assert ax.get_title() == "Ventas por canal en 2025", "Falta el título"
    assert ax.get_xlabel() == "Importe (€)", "Falta el nombre del eje horizontal"
    assert len(ax.patches) == 3, "Deben dibujarse las tres barras"

    ruta = SALIDAS / "canales-2025.png"
    fig.savefig(ruta, dpi=150)
    assert ruta.exists(), "La figura no se ha guardado en salidas/"
    plt.close(fig)

    print("Práctica superada: la figura está dibujada y guardada en salidas/")