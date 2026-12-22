"""Solución de la práctica 3: las barras de error de cada ciudad."""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def importes_por_pedido_y_ciudad() -> pd.DataFrame:
    """Devuelve una fila por pedido y por ciudad de 2025."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas = ventas[ventas["fecha"].dt.year == 2025]
    return ventas.groupby(["ciudad", "pedido_id"], as_index=False)["importe"].sum()


def medias_y_errores(tabla: pd.DataFrame) -> pd.DataFrame:
    """Devuelve la media y el error estándar del pedido en cada ciudad."""
    resumen = tabla.groupby("ciudad")["importe"].agg(media="mean", desviacion="std", pedidos="count")
    resumen["error"] = resumen["desviacion"] / np.sqrt(resumen["pedidos"])
    return resumen[["media", "error", "pedidos"]]


def ciudades_con_mas(resumen: pd.DataFrame, numero: int) -> list[str]:
    """Devuelve las ciudades con media más alta, de mayor a menor."""
    return list(resumen.sort_values("media", ascending=False).head(numero).index)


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