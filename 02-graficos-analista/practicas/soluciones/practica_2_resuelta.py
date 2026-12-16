"""Solución de la práctica 2: importe y margen por categoría."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_con_coste() -> pd.DataFrame:
    """Devuelve las ventas de `ventas.csv` con su coste y su margen por fila."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    productos = pd.read_csv(DATOS / "productos.csv")
    ventas = ventas.merge(productos[["producto", "coste"]], on="producto")
    ventas["margen"] = ventas["importe"] - ventas["unidades"] * ventas["coste"]
    return ventas


def resumen_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una tabla con una fila por categoría, ordenada por importe."""
    return ventas.groupby("categoria")[["importe", "margen"]].sum().sort_values("importe", ascending=False)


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