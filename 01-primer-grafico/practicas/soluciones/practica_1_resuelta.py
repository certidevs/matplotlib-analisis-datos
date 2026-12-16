"""Solución de la práctica 1: la tabla que sostiene el gráfico."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_por_mes() -> pd.Series:
    """Devuelve el importe vendido en cada mes, una fila por mes."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.resample("ME", on="fecha")["importe"].sum()


def totales_por_anio(mensual: pd.Series) -> pd.Series:
    """Devuelve el importe total de cada año, con el año como índice."""
    return mensual.groupby(mensual.index.year).sum()


def cambio_anual(totales: pd.Series) -> float:
    """Devuelve el cambio del año 2025 frente a 2024, en porcentaje."""
    return round((totales.loc[2025] / totales.loc[2024] - 1) * 100, 1)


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