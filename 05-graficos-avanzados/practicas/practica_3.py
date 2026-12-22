"""Práctica 3: las barras de error de cada ciudad.

La lección de barras de error dibuja la media de cada grupo con su error
estándar. Calculas tú esas dos cifras y eliges las ciudades que entran en el
gráfico.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 05-graficos-avanzados/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importes_por_pedido_y_ciudad() -> pd.DataFrame:
    """Devuelve una fila por pedido y por ciudad de 2025.

    Lee `ventas.csv`, filtra el año 2025 y suma el importe agrupando por
    `ciudad` y por `pedido_id`. Devuelve una tabla con esas dos columnas y la
    de importe.
    """
    raise NotImplementedError


def medias_y_errores(tabla: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la media y el error estándar del pedido en cada ciudad.

    El error estándar es la desviación típica con `ddof=1` entre la raíz del
    número de pedidos. El resultado lleva las columnas `media`, `error` y
    `pedidos`, y el índice son las ciudades.
    """
    raise NotImplementedError


def ciudades_con_mas(tabla: pd.DataFrame, numero: int) -> list[str]:
    """Devuelve las ciudades con media más alta, de mayor a menor."""
    raise NotImplementedError


if __name__ == "__main__":
    tabla = importes_por_pedido_y_ciudad()
    assert tabla["pedido_id"].is_unique, "Hay pedidos repetidos: la agrupación está mal"

    resumen = medias_y_errores(tabla)
    assert len(resumen) == 10, f"En 2025 hay diez ciudades, no {len(resumen)}"
    assert round(resumen.loc["Zaragoza", "media"], 2) == 156.41, "La media de Zaragoza no cuadra"
    assert round(resumen.loc["Zaragoza", "error"], 2) == 8.54, "El error de Zaragoza no cuadra"
    assert int(resumen.loc["Madrid", "pedidos"]) == 748, "Madrid no tiene 748 pedidos"

    assert ciudades_con_mas(resumen, 3) == ["Zaragoza", "Oviedo", "Valencia"], (
        "Las tres ciudades con media más alta no son las que espera el gráfico"
    )

    print("Práctica superada: cada ciudad tiene su media y su barra de error")