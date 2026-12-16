"""Práctica 2: comparación y reparto, con sus cifras.

La lección de qué gráfico para cada pregunta compara canales con barras y
muestra el reparto con barras ordenadas. Aquí calculas tú las cifras de esas
dos figuras, con las ventas de 2025 de Brújula.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-primer-grafico/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_de_2025() -> pd.DataFrame:
    """Devuelve solo las filas de `ventas.csv` del año 2025."""
    raise NotImplementedError


def importe_por_canal(ventas: pd.DataFrame) -> pd.Series:
    """Devuelve el importe vendido en cada canal, ordenado de menor a mayor."""
    raise NotImplementedError


def parte_web(canales: pd.Series) -> float:
    """Devuelve el porcentaje que vende la Web del total de 2025.

    Redondea a un decimal.
    """
    raise NotImplementedError


def reparto_por_categoria(ventas: pd.DataFrame) -> pd.Series:
    """Devuelve el porcentaje de ventas de cada categoría.

    Ordenado de mayor a menor y redondeado a un decimal.
    """
    raise NotImplementedError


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