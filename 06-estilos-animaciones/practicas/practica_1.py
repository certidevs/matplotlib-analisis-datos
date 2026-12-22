"""Práctica 1: el estilo propio y sus ajustes.

La lección de rcParams y estilos personalizados guarda el aspecto de la casa en
un archivo. Escribes tú ese archivo, lo aplicas y compruebas los ajustes.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 06-estilos-animaciones/practicas/practica_1.py

El archivo se escribe en `salidas/`, en la raíz del repositorio. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt

SALIDAS = Path(__file__).resolve().parents[2] / "salidas"


def escribe_estilo(ruta: Path) -> Path:
    """Escribe el archivo de estilo y devuelve su ruta.

    Con una clave y un valor por línea: `lines.linewidth` a 2.5, `font.size` a
    11 y `axes.grid` activada.
    """
    raise NotImplementedError


def aplica(ruta: Path) -> dict:
    """Aplica el estilo y devuelve tres claves: `linewidth`, `font_size` y `grid`.

    Usa `plt.style.use` y lee los valores de `plt.rcParams`.
    """
    raise NotImplementedError


def tamanos() -> tuple[float, float]:
    """Devuelve el tamaño de letra dentro de un bloque y el de fuera.

    El bloque cambia `font.size` a 18 con `plt.rc_context`. Fuera del bloque
    debe quedar el valor del estilo.
    """
    raise NotImplementedError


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