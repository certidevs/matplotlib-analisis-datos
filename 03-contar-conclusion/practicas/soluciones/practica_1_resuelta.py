"""Solución de la práctica 1: anotar un punto sin pisar la línea."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def ventas_2025_por_mes() -> pd.Series:
    """Devuelve el importe de cada mes de 2025, con la fecha de cada mes como índice."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    mensual = ventas.resample("MS", on="fecha")["importe"].sum()
    return mensual[mensual.index.year == 2025]


def dibuja_con_anotacion(mensual: pd.Series):
    """Devuelve la figura y los ejes de la línea de 2025, con el mejor mes anotado."""
    fig, ax = plt.subplots(layout="constrained")
    ax.plot(mensual.index, mensual.values)
    mejor = mensual.idxmax()
    cifra = f"{mensual.max():,.0f} €".replace(",", ".")
    ax.annotate(f"Mejor mes: {cifra}", xy=(mejor, mensual.max()),
                xytext=(mejor - pd.Timedelta(days=120), mensual.max() * 0.85),
                arrowprops={"arrowstyle": "->"})
    ax.set_title("Ventas de 2025 por mes")
    return fig, ax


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