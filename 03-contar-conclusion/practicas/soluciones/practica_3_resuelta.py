"""Solución de la práctica 3: exportar en los tres formatos."""

from pathlib import Path

import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parents[3]
SALIDAS = RAIZ / "salidas"


def figura_ejemplo():
    """Devuelve una figura con una línea de ejemplo y su título."""
    fig, ax = plt.subplots(layout="constrained")
    ax.plot(range(1, 13), [10, 12, 9, 15, 17, 22, 25, 24, 18, 14, 16, 20])
    ax.set_title("Figura de exportación")
    return fig


def exporta(fig, carpeta: Path, nombre: str = "ejemplo") -> list[Path]:
    """Guarda la figura en PNG, SVG y PDF dentro de `carpeta` y devuelve las rutas."""
    rutas = []
    for formato in ["png", "svg", "pdf"]:
        ruta = carpeta / f"{nombre}.{formato}"
        fig.savefig(ruta, dpi=150, bbox_inches="tight")
        rutas.append(ruta)
    return rutas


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