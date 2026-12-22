"""Práctica 1: el calendario de cada categoría.

La lección de contour e imshow normaliza la tabla categoría x mes dividiendo
cada fila entre su total. Aquí construyes esa tabla y compruebas sus
porcentajes con las ventas de Brújula.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 05-graficos-avanzados/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importe_categoria_mes(ventas: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por categoría y una columna por mes.

    Suma el importe de cada cruce. Las columnas son los meses del 1 al 12 y
    los cruces sin ventas quedan en 0 (`fill_value=0`).
    """
    raise NotImplementedError


def parte_de_las_ventas(tabla: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la misma tabla, pero con la parte de las ventas anuales de cada fila.

    Cada fila divide su celda entre el total de su fila y multiplica por 100,
    de modo que cada fila suma 100.
    """
    raise NotImplementedError


if __name__ == "__main__":
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

    tabla = importe_categoria_mes(ventas)
    assert tabla.shape == (6, 12), f"La tabla debe ser de 6 categorías por 12 meses, no {tabla.shape}"

    parte = parte_de_las_ventas(tabla)
    assert round(parte.sum(axis=1).sum(), 0) == 600, "Cada fila suma 100 y hay 6 filas"

    verano = parte.loc["Acampada", 6:8].sum()
    assert round(verano, 1) == 54.6, f"Acampada vende el 54,6 % en junio, julio y agosto, no {round(verano, 1)}"

    assert round(parte.loc["Ropa", 12], 1) == 14.5, "Ropa llega a su valor más alto en diciembre, con un 14,5 %"
    assert round(parte.loc["Electrónica", 12], 1) == 13.3, "Electrónica también llega a su máximo en diciembre, con un 13,3 %"

    print("Práctica superada: el calendario de cada categoría está listo")