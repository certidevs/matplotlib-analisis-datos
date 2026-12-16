"""Práctica 1: la serie temporal y su media móvil.

La lección de evolución en el tiempo quita el ruido del día con una media
móvil. Aquí la calculas tú con las ventas diarias de Brújula y compruebas sus
cifras.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-graficos-analista/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_por_dia() -> pd.DataFrame:
    """Devuelve una tabla con una fila por día: la fecha y el importe vendido.

    Lee `ventas.csv` con la fecha como fecha (`parse_dates`) y suma el
    importe de cada fecha.
    """
    raise NotImplementedError


def media_movil(diario: pd.DataFrame, ventana: int) -> pd.Series:
    """Devuelve la media móvil centrada del importe, con la ventana dada.

    Usa `rolling(ventana, center=True).mean()` sobre la columna `importe`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    diario = ventas_por_dia()
    assert len(diario) == 731, f"Son 731 días, no {len(diario)}"

    media = media_movil(diario, 28)
    assert media.isna().sum() == 27, "Con ventana 28, 27 días quedan sin valor (14 al principio y 13 al final)"
    assert round(media.dropna().iloc[0], 2) == 895.87, "La primera media móvil no cuadra"

    pico = diario.loc[media.idxmax(), "fecha"]
    assert pico.year == 2025 and pico.month == 7, f"El pico cae en julio de 2025, no en {pico.date()}"
    assert round(media.max(), 2) == 1716.75, "El pico de la media móvil no cuadra"

    print("Práctica superada: el ruido del día está quitado")