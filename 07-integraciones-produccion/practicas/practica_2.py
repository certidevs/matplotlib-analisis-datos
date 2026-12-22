"""Práctica 2: la tabla que alimenta el gráfico de pandas.

La lección de integración con Pandas dibuja directamente desde una Serie. Aquí
preparas tú esa tabla y compruebas el orden en que queda en el gráfico.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 07-integraciones-produccion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importe_por_canal(anio: int) -> pd.Series:
    """Devuelve el importe vendido en cada canal, de menor a mayor.

    Lee `ventas.csv`, con la fecha como fecha, filtra el año y suma el importe
    por canal.
    """
    raise NotImplementedError


def grafica(ventas: pd.Series, ax) -> None:
    """Dibuja `ventas` como barras horizontales en `ax`.

    Usa `ax.barh` y no pongas leyenda.
    """
    raise NotImplementedError


def orden_de_los_ejes(ax) -> list[str]:
    """Devuelve las etiquetas del eje vertical, de abajo arriba."""
    raise NotImplementedError


if __name__ == "__main__":
    ventas = importe_por_canal(2025)
    assert round(ventas["Tienda"], 2) == 65864.03, "El importe de la tienda no cuadra"
    assert round(ventas["App"], 2) == 135045.06, "El importe de la app no cuadra"
    assert round(ventas["Web"], 2) == 267491.82, "El importe de la web no cuadra"
    assert ventas.is_monotonic_increasing, "La tabla no está ordenada de menor a mayor"

    fig, ax = plt.subplots()
    grafica(ventas, ax)
    assert orden_de_los_ejes(ax) == ["Tienda", "App", "Web"], (
        f"El orden del eje es {orden_de_los_ejes(ax)}, y debe ser el de la tabla"
    )
    assert len(ax.patches) == 3, "Faltan barras"

    plt.close("all")
    print("Práctica superada: la tabla de pandas se dibuja en el orden que toca")