"""Práctica 2: importe y margen por categoría.

La lección de comparar con barras une las ventas con el coste de cada producto
y calcula el margen. Aquí haces esa unión y compruebas las cifras de dos
años.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-graficos-analista/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_con_coste() -> pd.DataFrame:
    """Devuelve las ventas de `ventas.csv` con una columna `coste` por fila.

    Une con `productos.csv` por el nombre del producto (`merge`) y añade la
    columna `margen`: el importe menos las unidades por el coste.
    """
    raise NotImplementedError


def resumen_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por categoría.

    Con el importe y el margen sumados de los dos años, ordenada por importe
    de mayor a menor.
    """
    raise NotImplementedError


if __name__ == "__main__":
    ventas = ventas_con_coste()
    assert "margen" in ventas.columns, "Falta la columna margen"

    resumen = resumen_por_categoria(ventas)
    assert len(resumen) == 6, f"Hay 6 categorías, no {len(resumen)}"
    assert resumen.index[0] == "Ropa", "Ropa es la que más vende"
    assert round(resumen.loc["Ropa", "importe"], 2) == 241197.32, "El importe de Ropa no cuadra"

    assert round(resumen["margen"].sum(), 2) == 381672.01, "El margen total no cuadra"
    assert resumen.loc["Ropa", "margen"] == resumen["margen"].max(), "Ropa también deja el margen mayor"
    assert resumen.loc["Electrónica", "margen"] < resumen.loc["Accesorios", "margen"], "Electrónica deja menos margen que Accesorios"

    print("Práctica superada: el margen de cada categoría está calculado")