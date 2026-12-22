"""Práctica 3: guardar en dos formatos y cerrar la figura.

La lección de backends enseña que `savefig` guarda y `plt.show` enseña, y que
una figura que no se cierra se queda en la memoria. Aquí guardas una figura en
PNG y en PDF y cierras lo que queda abierto.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-introduccion-instalacion/practicas/practica_3.py

Los archivos se guardan en `salidas/`, en la raíz del repositorio. La solución
está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import matplotlib.pyplot as plt

SALIDAS = Path(__file__).resolve().parents[2] / "salidas"


def exporta(fig, base: str) -> list[Path]:
    """Guarda `fig` en SALIDAS con extensión PNG y con PDF, y devuelve las rutas.

    Usa `fig.savefig` y pasa la carpeta con `SALIDAS / ...`.
    """
    raise NotImplementedError


def cierra_todo() -> int:
    """Cierra todas las figuras abiertas y devuelve cuántas había."""
    raise NotImplementedError


if __name__ == "__main__":
    SALIDAS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot([1, 2, 3, 4], [2, 4, 3, 6], color="royalblue")
    ax.set_title("Una figura para guardar")

    rutas = exporta(fig, "formatos")
    assert len(rutas) == 2, f"Deben volver dos rutas, no {len(rutas)}"
    extensiones = sorted(ruta.suffix for ruta in rutas)
    assert extensiones == [".pdf", ".png"], f"Las extensiones son {extensiones}"
    for ruta in rutas:
        assert ruta.exists(), f"No se ha creado {ruta.name}"
        assert ruta.stat().st_size > 0, f"{ruta.name} está vacío"

    assert cierra_todo() == 1, "Quedaba una figura abierta y no la has contado"
    assert plt.get_fignums() == [], "Siguen hay figuras abiertas"

    print("Práctica superada: la figura está guardada en dos formatos")