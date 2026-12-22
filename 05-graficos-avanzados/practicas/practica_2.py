"""Práctica 2: las cifras que dibuja una caja.

La lección de cajas y violines empieza por los cuartiles. Aquí los calculas tú
con NumPy y compruebas contra una lista corta y contra los pedidos de la app.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 05-graficos-avanzados/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"
MUESTRA = [4, 7, 9, 11, 12, 15, 18, 21, 25, 60]


def importes_del_canal(canal: str, anio: int) -> pd.Series:
    """Devuelve el importe de cada pedido de un canal en un año.

    Lee `ventas.csv`, filtra por canal y por año y suma el importe agrupando
    por `pedido_id`.
    """
    raise NotImplementedError


def resumen_caja(valores) -> dict:
    """Devuelve las cifras de un diagrama de caja como un diccionario.

    Las claves son `q1`, `mediana`, `q3`, `iqr`, `limite_inferior` y
    `limite_superior`. Los límites son a 1,5 veces el rango intercuartílico por
    debajo del primer cuartil y por encima del tercero. Todo redondeado a dos
    decimales.
    """
    raise NotImplementedError


def atipicos(valores, resumen: dict) -> list:
    """Devuelve los valores que se salen de los dos límites de la caja."""
    raise NotImplementedError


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