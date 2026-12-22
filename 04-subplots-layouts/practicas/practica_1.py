"""Práctica 1: la rejilla de la lámina.

La lección de GridSpec reparte la figura con proporciones. Aquí montas tú una
rejilla de dos filas con la de arriba más alta y compruebas que quedó como debe.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 04-subplots-layouts/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import matplotlib.pyplot as plt


def rejilla(filas: int, columnas: int, proporciones: list[float]):
    """Crea la figura con GridSpec y devuelve la rejilla de ejes.

    Usa `fig.add_gridspec(filas, columnas, height_ratios=proporciones)` y
    `subplotspec` o `new_subplotspec` para poner cada eje en su sitio. Devuelve
    un array de ejes con la forma `(filas, columnas)`.
    """
    raise NotImplementedError


def alturas(ejes) -> list[float]:
    """Devuelve la altura de cada eje de la primera columna, en fracciones de la figura."""
    raise NotImplementedError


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