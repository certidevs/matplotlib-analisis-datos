"""Solución de la práctica 2: las cifras que dibuja una caja."""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"
MUESTRA = [4, 7, 9, 11, 12, 15, 18, 21, 25, 60]


def importes_del_canal(canal: str, anio: int) -> pd.Series:
    """Devuelve el importe de cada pedido de un canal en un año."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas = ventas[(ventas["canal"] == canal) & (ventas["fecha"].dt.year == anio)]
    return ventas.groupby("pedido_id")["importe"].sum()


def resumen_caja(valores) -> dict:
    """Devuelve las cifras de un diagrama de caja como un diccionario."""
    q1, mediana, q3 = np.percentile(valores, [25, 50, 75])
    iqr = q3 - q1
    return {
        "q1": round(float(q1), 2),
        "mediana": round(float(mediana), 2),
        "q3": round(float(q3), 2),
        "iqr": round(float(iqr), 2),
        "limite_inferior": round(float(q1 - 1.5 * iqr), 2),
        "limite_superior": round(float(q3 + 1.5 * iqr), 2),
    }


def atipicos(valores, resumen: dict) -> list:
    """Devuelve los valores que se salen de los dos límites de la caja."""
    fuera = [
        float(valor)
        for valor in valores
        if valor < resumen["limite_inferior"] or valor > resumen["limite_superior"]
    ]
    return sorted(fuera)


if __name__ == "__main__":
    caja = resumen_caja(MUESTRA)
    assert caja["q1"] == 9.5, f"El primer cuartil no es 9,50, es {caja['q1']}"
    assert caja["mediana"] == 13.5, f"La mediana no es 13,50, es {caja['mediana']}"
    assert caja["q3"] == 20.25, f"El tercer cuartil no es 20,25, es {caja['q3']}"
    assert caja["iqr"] == 10.75, "El rango intercuartílico no cuadra"
    assert caja["limite_inferior"] == -6.62, "El límite de abajo no cuadra"
    assert caja["limite_superior"] == 36.38, "El límite de arriba no cuadra"
    assert atipicos(MUESTRA, caja) == [60], "El valor 60 es el único atípico"

    pedidos = importes_del_canal("App", 2025)
    assert len(pedidos) == 972, f"La app tuvo 972 pedidos en 2025, no {len(pedidos)}"
    caja_app = resumen_caja(pedidos)
    assert caja_app["mediana"] == 110.78, f"La mediana de la app no es 110,78, es {caja_app['mediana']}"
    assert len(atipicos(pedidos, caja_app)) == 24, "No cuentas bien los atípicos de la app"

    print("Práctica superada: la caja se dibuja con las cifras correctas")