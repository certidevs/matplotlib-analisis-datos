"""Solución de la práctica 3: guardar en dos formatos y cerrar la figura."""

from pathlib import Path

import matplotlib.pyplot as plt

SALIDAS = Path(__file__).resolve().parents[3] / "salidas"


def exporta(fig, base: str) -> list[Path]:
    """Guarda `fig` en SALIDAS con extensión PNG y con PDF, y devuelve las rutas."""
    rutas = []
    for extension in ("png", "pdf"):
        ruta = SALIDAS / f"{base}.{extension}"
        fig.savefig(ruta, bbox_inches="tight")
        rutas.append(ruta)
    return rutas


def cierra_todo() -> int:
    """Cierra todas las figuras abiertas y devuelve cuántas había."""
    abiertas = len(plt.get_fignums())
    plt.close("all")
    return abiertas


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