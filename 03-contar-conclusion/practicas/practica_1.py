"""Práctica 1: anotar un punto sin pisar la línea.

La lección de escribir sobre el gráfico enseña a señalar un punto con
`annotate` y a buscarle un hueco libre al texto. Aquí añades tú la anotación
del mejor mes de 2025 y compruebas que quedó donde debe.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 03-contar-conclusion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def ventas_2025_por_mes() -> pd.Series:
    """Devuelve el importe de cada mes de 2025, con la fecha de cada mes como índice.

    Lee `ventas.csv` con la fecha como fecha, suma el importe por mes
    (`resample("MS", on="fecha")`) y se queda con 2025.
    """
    raise NotImplementedError


def dibuja_con_anotacion(mensual: pd.Series):
    """Devuelve la figura y los ejes de la línea de 2025, con el mejor mes anotado.

    Dibuja la línea con `ax.plot` y añade con `ax.annotate` el texto
    "Mejor mes: X €" (con el punto de los miles, como en español) marcando el
    punto del mes con más ventas, con una flecha (`arrowprops`).
    """
    raise NotImplementedError


if __name__ == "__main__":
    mensual = ventas_2025_por_mes()
    assert len(mensual) == 12, f"Son 12 meses, no {len(mensual)}"
    assert mensual.idxmax().month == 7, "El mejor mes de 2025 es julio"

    fig, ax = dibuja_con_anotacion(mensual)
    anotaciones = [t for t in ax.texts if "Mejor mes" in t.get_text()]
    assert len(anotaciones) == 1, f"Debe haber una anotación con 'Mejor mes', no {len(anotaciones)}"
    assert anotaciones[0].get_text() == "Mejor mes: 51.151 €", "La cifra del mejor mes no cuadra"
    assert anotaciones[0].arrowprops is not None, "La anotación debe llevar flecha"
    plt.close(fig)

    print("Práctica superada: el mejor mes está señalado sin pisar la línea")