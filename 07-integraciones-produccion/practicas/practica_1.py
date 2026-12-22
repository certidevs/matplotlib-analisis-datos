"""Práctica 1: exportar en los tres formatos.

La lección de guardar figuras guarda la figura en PNG, SVG y PDF y
compara sus pesos. Aquí exportas tú una figura a los tres formatos y
compruebas que los tres archivos existen y tienen contenido.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 07-integraciones-produccion/practicas/practica_1.py

Los archivos se guardan en `salidas/`, en la raíz del repositorio. La solución
está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[2]
SALIDAS = RAIZ / "salidas"


def figura_ejemplo():
    """Devuelve una figura con una línea de ejemplo y su título.

    Dibuja una línea con `plt.subplots` y `ax.plot` (sirve cualquier serie de
    ejemplo, como `range(12)`) y pon el título "Figura de exportación".
    """
    raise NotImplementedError


def exporta(fig, carpeta: Path, nombre: str = "ejemplo") -> list[Path]:
    """Guarda la figura en PNG, SVG y PDF dentro de `carpeta` y devuelve las rutas.

    Usa `fig.savefig` con `dpi=150` y `bbox_inches="tight"` para el PNG; el
    SVG y el PDF son vectoriales, así que su calidad no depende del dpi.
    """
    raise NotImplementedError


if __name__ == "__main__":
    SALIDAS.mkdir(exist_ok=True)
    fig = figura_ejemplo()

    rutas = exporta(fig, SALIDAS)
    assert len(rutas) == 3, f"Deben devolverse las tres rutas, no {len(rutas)}"
    for ruta in rutas:
        assert ruta.exists(), f"No se ha creado {ruta.name}"
        assert ruta.stat().st_size > 0, f"{ruta.name} está vacío"

    extensiones = sorted(ruta.suffix for ruta in rutas)
    assert extensiones == [".pdf", ".png", ".svg"], f"Deben ser png, svg y pdf, no {extensiones}"
    plt.close(fig)

    print("Práctica superada: los tres formatos están exportados")