"""Solución de la práctica 2: el color de cada valor."""

import matplotlib as mpl


def norma(valores: list[float]) -> mpl.colors.Normalize:
    """Devuelve una normalización que lleva el mínimo a 0 y el máximo a 1."""
    return mpl.colors.Normalize(vmin=min(valores), vmax=max(valores))


def color_de(valor: float, valores: list[float], nombre: str) -> tuple:
    """Devuelve el color RGBA de `valor` dentro de `valores`."""
    colormap = mpl.colormaps[nombre]
    return tuple(colormap(norma(valores)(valor)))


def centro_en_blanco(vmin: float, vcenter: float, vmax: float) -> float:
    """Devuelve a qué posición del colormap queda `vcenter`."""
    escala = mpl.colors.TwoSlopeNorm(vmin=vmin, vcenter=vcenter, vmax=vmax)
    return float(escala(vcenter))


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