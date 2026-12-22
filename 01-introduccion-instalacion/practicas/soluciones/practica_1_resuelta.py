"""Solución de la práctica 3: dibujar y guardar una figura con sus partes."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
DATOS = RAIZ / "datos"
SALIDAS = RAIZ / "salidas"


def importe_por_canal() -> pd.Series:
    """Devuelve el importe vendido en cada canal en 2025, de menor a mayor."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas = ventas[ventas["fecha"].dt.year == 2025]
    return ventas.groupby("canal")["importe"].sum().sort_values()


def dibuja_canal(canales: pd.Series):
    """Devuelve la figura y los ejes del gráfico de barras de canales."""
    fig, ax = plt.subplots(layout="constrained")
    ax.barh(canales.index, canales.values, color="#257de0")
    ax.set_title("Ventas por canal en 2025")
    ax.set_xlabel("Importe (€)")
    return fig, ax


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