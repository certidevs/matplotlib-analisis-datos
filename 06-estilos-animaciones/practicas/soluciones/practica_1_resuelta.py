"""Solución de la práctica 1: el estilo propio y sus ajustes."""

from pathlib import Path

import matplotlib.pyplot as plt

SALIDAS = Path(__file__).resolve().parents[3] / "salidas"


def escribe_estilo(ruta: Path) -> Path:
    """Escribe el archivo de estilo y devuelve su ruta."""
    ruta.write_text("lines.linewidth: 2.5\nfont.size: 11\naxes.grid: True\n", encoding="utf-8")
    return ruta


def aplica(ruta: Path) -> dict:
    """Aplica el estilo y devuelve tres claves: `linewidth`, `font_size` y `grid`."""
    plt.style.use(ruta)
    return {
        "linewidth": plt.rcParams["lines.linewidth"],
        "font_size": plt.rcParams["font.size"],
        "grid": plt.rcParams["axes.grid"],
    }


def tamanos() -> tuple[float, float]:
    """Devuelve el tamaño de letra dentro de un bloque y el de fuera."""
    with plt.rc_context({"font.size": 18}):
        dentro = plt.rcParams["font.size"]
    return (dentro, plt.rcParams["font.size"])


if __name__ == "__main__":
    SALIDAS.mkdir(exist_ok=True)
    ruta = escribe_estilo(SALIDAS / "estilo_practica.mplstyle")
    assert ruta.exists(), "El archivo de estilo no se ha escrito"
    lineas = [linea.strip() for linea in ruta.read_text().splitlines() if linea.strip()]
    assert len(lineas) == 3, f"El archivo debe tener tres ajustes, tiene {len(lineas)}"

    ajustes = aplica(ruta)
    assert ajustes["linewidth"] == 2.5, f"El grosor de línea no es 2,5, es {ajustes['linewidth']}"
    assert ajustes["font_size"] == 11, f"La letra no es de 11, es {ajustes['font_size']}"
    assert ajustes["grid"] is True, "La cuadrícula no quedó activada"

    dentro, fuera = tamanos()
    assert dentro == 18, f"Dentro del bloque la letra no es de 18, es {dentro}"
    assert fuera == 11, f"Fuera del bloque la letra no volvió a 11, es {fuera}"

    plt.close("all")
    print("Práctica superada: el estilo se aplica y se quita sin dejar rastro")