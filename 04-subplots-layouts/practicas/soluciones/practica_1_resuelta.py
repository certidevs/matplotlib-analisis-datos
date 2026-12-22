"""Solución de la práctica 1: la rejilla de la lámina."""

import numpy as np
import matplotlib.pyplot as plt


def rejilla(filas: int, columnas: int, proporciones: list[float]):
    """Crea la figura con GridSpec y devuelve la rejilla de ejes."""
    fig = plt.figure(figsize=(8, 5))
    rejilla = fig.add_gridspec(filas, columnas, height_ratios=proporciones)
    ejes = np.empty((filas, columnas), dtype=object)
    for fila in range(filas):
        for columna in range(columnas):
            ejes[fila, columna] = fig.add_subplot(rejilla[fila, columna])
    return ejes


def alturas(ejes) -> list[float]:
    """Devuelve la altura de cada eje de la primera columna, en fracciones de la figura."""
    return [float(ejes[fila, 0].get_position().height) for fila in range(ejes.shape[0])]


if __name__ == "__main__":
    ejes = rejilla(2, 3, [2, 1])
    assert ejes.shape == (2, 3), f"La rejilla debe ser de 2 por 3, es de {ejes.shape}"
    assert len({id(eje) for eje in ejes.flat}) == 6, "Hay ejes repetidos en la rejilla"

    medidas = alturas(ejes)
    assert len(medidas) == 2, "La primera columna tiene dos ejes"
    relacion = medidas[0] / medidas[1]
    assert 1.7 < relacion < 2.3, f"La fila de arriba debe medir el doble, mide {relacion:.2f} veces"

    plt.close("all")
    print("Práctica superada: la rejilla reparte el alto como se pidió")