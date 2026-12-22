"""Solución de la práctica 3: el histograma del importe de cada pedido."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def importes_por_pedido() -> pd.Series:
    """Devuelve una fila por pedido con el importe total, ordenado por pedido."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas.groupby("pedido_id")["importe"].sum().sort_index()


def resumen(importes: pd.Series) -> dict:
    """Devuelve cuántos pedidos hay, la mediana y el percentil 90."""
    return {
        "pedidos": int(len(importes)),
        "mediana": round(float(importes.median()), 2),
        "p90": round(float(importes.quantile(0.90)), 2),
    }


def en_el_primer_tramo(importes: pd.Series, ancho: float) -> int:
    """Devuelve cuántos pedidos cuestan menos de `ancho` euros."""
    return int((importes < ancho).sum())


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