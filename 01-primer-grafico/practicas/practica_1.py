"""Práctica 1: la tabla que sostiene el gráfico.

La lección del gráfico que se entiende solo empieza por una tabla mensual.
Aquí la construyes tú y compruebas sus cifras con las ventas de Brújula.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-primer-grafico/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_por_mes() -> pd.Series:
    """Devuelve el importe vendido en cada mes, una fila por mes.

    Lee `ventas.csv`, con la fecha como fecha, y suma el importe por mes
    (`resample("ME", on="fecha")`). El índice debe ser la fecha de fin de mes.
    """
    raise NotImplementedError


def totales_por_anio(mensual: pd.Series) -> pd.Series:
    """Devuelve el importe total de cada año, con el año como índice."""
    raise NotImplementedError


def cambio_anual(totales: pd.Series) -> float:
    """Devuelve el cambio del año 2025 frente a 2024, en porcentaje.

    Redondea a un decimal. Sale positivo si 2025 vende más.
    """
    raise NotImplementedError


if __name__ == "__main__":
    mensual = ventas_por_mes()
    assert len(mensual) == 24, f"Son 24 meses, no {len(mensual)}"
    assert mensual.index[0].month == 1, "El primer mes debe ser enero de 2024"

    totales = totales_por_anio(mensual)
    assert round(totales.loc[2024], 2) == 398287.56, "El total de 2024 no cuadra"
    assert round(totales.loc[2025], 2) == 468400.91, "El total de 2025 no cuadra"

    cambio = cambio_anual(totales)
    assert cambio == 17.6, f"2025 vende un 17,6 % más que 2024, no {cambio}"

    print("Práctica superada: la tabla mensual está lista para el gráfico")