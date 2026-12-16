"""Práctica 2: una cuadrícula con la misma escala.

La lección de varios gráficos en una figura enseña que cada panel con su
propia escala engaña. Aquí creas tú la cuadrícula de seis categorías con la
escala vertical compartida y la compruebas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 03-contar-conclusion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_por_mes_y_categoria() -> pd.DataFrame:
    """Devuelve una tabla con una fila por mes y una columna por categoría.

    Lee `ventas.csv` con la fecha como fecha, suma el importe por mes y
    categoría, y deja los cruces sin ventas en 0.
    """
    raise NotImplementedError


def cuadricula(por_mes: pd.DataFrame):
    """Devuelve la figura y la matriz de ejes de la cuadrícula de seis categorías.

    Usa `plt.subplots(2, 3, sharey=True)`, dibuja la línea de cada categoría
    en su panel con `zip(ejes.flat, por_mes.columns)` y pon el nombre de la
    categoría como título de su panel.
    """
    raise NotImplementedError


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