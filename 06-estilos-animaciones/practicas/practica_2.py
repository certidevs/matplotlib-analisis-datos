"""Práctica 2: el color de cada valor.

La lección de colormaps pinta los números con color y necesita normalizar antes.
Calculas tú la normalización y el color de un valor concreto.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 06-estilos-animaciones/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import matplotlib as mpl


def norma(valores: list[float]) -> mpl.colors.Normalize:
    """Devuelve una normalización que lleva el mínimo a 0 y el máximo a 1."""
    raise NotImplementedError


def color_de(valor: float, valores: list[float], nombre: str) -> tuple:
    """Devuelve el color RGBA de `valor` dentro de `valores`.

    Normaliza con `norma` y pásale el valor normalizado al colormap de
    `mpl.colormaps[nombre]`.
    """
    raise NotImplementedError


def centro_en_blanco(vmin: float, vcenter: float, vmax: float) -> float:
    """Devuelve a qué posición del colormap queda `vcenter`.

    Usa `mpl.colors.TwoSlopeNorm` para que el centro caiga en medio.
    """
    raise NotImplementedError


if __name__ == "__main__":
    valores = [0.0, 5.0, 10.0]
    escala = norma(valores)
    assert escala(0.0) == 0, "El mínimo no quedó en 0"
    assert escala(10.0) == 1, "El máximo no quedó en 1"

    verde = color_de(5.0, valores, "viridis")
    assert verde == tuple(mpl.colormaps["viridis"](0.5)), "El valor del medio no es el color del medio"
    assert color_de(0.0, valores, "viridis")[3] == 1, "El color debe ser opaco"

    assert centro_en_blanco(-2, 0, 2) == 0.5, "El centro de la escala no quedó en medio"
    assert centro_en_blanco(-4, 0, 4) == 0.5, "El centro de la escala no quedó en medio"

    print("Práctica superada: cada valor tiene su color y el centro queda en medio")