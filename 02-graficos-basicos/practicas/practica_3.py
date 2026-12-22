"""Práctica 3: el histograma del importe de cada pedido.

La lección de histogramas empieza por una cifra por unidad de análisis, que aquí
es el pedido, y después elige los bins. Calculas tú esa tabla y sus cifras.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 02-graficos-basicos/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def importes_por_pedido() -> pd.Series:
    """Devuelve una fila por pedido con el importe total, ordenado por pedido.

    Lee `ventas.csv`, con la fecha como fecha, y suma la columna `importe`
    agrupando por `pedido_id`.
    """
    raise NotImplementedError


def resumen(importes: pd.Series) -> dict:
    """Devuelve cuántos pedidos hay, la mediana y el percentil 90.

    Las dos cifras van redondeadas a dos decimales y las claves son `pedidos`,
    `mediana` y `p90`.
    """
    raise NotImplementedError


def en_el_primer_tramo(importes: pd.Series, ancho: float) -> int:
    """Devuelve cuántos pedidos cuestan menos de `ancho` euros."""
    raise NotImplementedError


if __name__ == "__main__":
    importes = importes_por_pedido()
    assert len(importes) == 6043, f"Hay 6043 pedidos, no {len(importes)}"
    assert importes.index.is_unique, "Hay pedidos repetidos: suma mal"

    cifras = resumen(importes)
    assert cifras["pedidos"] == 6043, "El número de pedidos no cuadra"
    assert cifras["mediana"] == 111.9, f"La mediana no es 111,90, es {cifras['mediana']}"
    assert cifras["p90"] == 307.31, f"El percentil 90 no es 307,31, es {cifras['p90']}"

    assert en_el_primer_tramo(importes, 50) == 1427, "No cuentas bien los pedidos de menos de 50 €"
    assert en_el_primer_tramo(importes, 100) == 2764, "No cuentas bien los pedidos de menos de 100 €"

    print("Práctica superada: la tabla del histograma está lista")