"""Solución de la práctica 2: la tabla que alimenta el gráfico de pandas."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def importe_por_canal(anio: int) -> pd.Series:
    """Devuelve el importe vendido en cada canal, de menor a mayor."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas = ventas[ventas["fecha"].dt.year == anio]
    return ventas.groupby("canal")["importe"].sum().sort_values()


def grafica(ventas: pd.Series, ax) -> None:
    """Dibuja `ventas` como barras horizontales en `ax`."""
    ax.barh(ventas.index, ventas.values)


def orden_de_los_ejes(ax) -> list[str]:
    """Devuelve las etiquetas del eje vertical, de abajo arriba."""
    return [etiqueta.get_text() for etiqueta in ax.get_yticklabels()]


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