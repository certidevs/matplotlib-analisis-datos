"""Solución de la práctica 2: comparación y reparto, con sus cifras."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_de_2025() -> pd.DataFrame:
    """Devuelve solo las filas de `ventas.csv` del año 2025."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas[ventas["fecha"].dt.year == 2025]


def importe_por_canal(ventas: pd.DataFrame) -> pd.Series:
    """Devuelve el importe vendido en cada canal, ordenado de menor a mayor."""
    return ventas.groupby("canal")["importe"].sum().sort_values()


def parte_web(canales: pd.Series) -> float:
    """Devuelve el porcentaje que vende la Web del total de 2025."""
    return round(canales["Web"] / canales.sum() * 100, 1)


def reparto_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    """Devuelve el porcentaje de ventas de cada categoría, de mayor a menor."""
    reparto = ventas.groupby("categoria")["importe"].sum()
    return (reparto / reparto.sum() * 100).round(1).sort_values(ascending=False)


if __name__ == "__main__":
    ventas = ventas_de_2025()
    assert len(ventas) > 0, "2025 debe tener ventas"

    canales = importe_por_canal(ventas)
    assert list(canales.index) == ["Tienda", "App", "Web"], "Ordena de menor a mayor"
    assert round(canales["Web"], 2) == 267491.82, "El importe de la Web no cuadra"

    assert parte_web(canales) == 57.1, "La Web vende el 57,1 % de 2025"

    reparto = reparto_por_categoria(ventas)
    assert reparto.index[0] == "Ropa", "La categoría mayor debe quedar arriba"
    assert reparto.loc["Ropa"] == 28.0, f"Ropa representa el 28,0 %, no {reparto.loc['Ropa']}"
    assert round(reparto.sum(), 0) == 100, "El reparto debe sumar 100"

    print("Práctica superada: las cifras de las barras están comprobadas")