"""Solución de la práctica 2: una cuadrícula con la misma escala."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_por_mes_y_categoria() -> pd.DataFrame:
    """Devuelve una tabla con una fila por mes y una columna por categoría."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["mes"] = ventas["fecha"].dt.month
    return ventas.pivot_table(index="mes", columns="categoria",
                              values="importe", aggfunc="sum", fill_value=0)


def cuadricula(por_mes: pd.DataFrame):
    """Devuelve la figura y la matriz de ejes de la cuadrícula de seis categorías."""
    fig, ejes = plt.subplots(2, 3, figsize=(9, 5.5), sharey=True, layout="constrained")
    for ax, categoria in zip(ejes.flat, por_mes.columns):
        ax.plot(por_mes.index, por_mes[categoria])
        ax.set_title(categoria)
    return fig, ejes


if __name__ == "__main__":
    por_mes = ventas_por_mes_y_categoria()
    assert por_mes.shape == (12, 6), f"La tabla debe ser de 12 meses por 6 categorías, no {por_mes.shape}"

    fig, ejes = cuadricula(por_mes)
    assert ejes.shape == (2, 3), f"La cuadrícula debe ser de 2 filas por 3 columnas, no {ejes.shape}"

    limites = [ax.get_ylim()[1] for ax in ejes.flat]
    assert round(limites[0], 2) == round(limites[-1], 2), "Todos los paneles deben compartir la escala vertical"

    titulos = sorted(ax.get_title() for ax in ejes.flat)
    assert titulos == sorted(por_mes.columns), "Cada panel lleva el nombre de su categoría"
    plt.close(fig)

    print("Práctica superada: la cuadrícula compara alturas que significan lo mismo")