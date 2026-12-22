"""Práctica 3: tamaño, resolución y límites del eje.

La lección de tamaño y DPI mide los píxeles de verdad. Aquí calculas tú cuántos
píxeles tiene una figura y dónde poner el eje vertical de un gráfico de barras.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 03-personalizacion/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

import matplotlib.pyplot as plt


def figura(ancho: float, alto: float, dpi: int):
    """Crea una figura de `ancho` por `alto` pulgadas a `dpi` y devuelve (fig, ax)."""
    raise NotImplementedError


def pixeles(fig) -> tuple[int, int]:
    """Devuelve el ancho y el alto de la figura en píxeles.

    Usa `fig.canvas.get_width_height()`, que da los píxeles del lienzo.
    """
    raise NotImplementedError


def limites_barras(valores: list[float]) -> tuple[float, float]:
    """Devuelve los límites del eje vertical de un gráfico de barras.

    Empieza en cero y termina un 5 % por encima del valor más alto, redondeado
    hacia arriba a la decena más cercana.
    """
    raise NotImplementedError


if __name__ == "__main__":
    fig, ax = figura(7, 3.5, 100)
    assert pixeles(fig) == (700, 350), f"Una figura de 7 por 3,5 a 100 dpi mide {pixeles(fig)}"
    assert ax.get_figure() is fig, "Los ejes no cuelgan de la figura"
    plt.close(fig)

    fig, _ = figura(7, 3.5, 300)
    assert pixeles(fig) == (2100, 1050), f"A 300 dpi la misma figura mide {pixeles(fig)}"
    plt.close(fig)

    assert limites_barras([12, 48, 33, 71]) == (0, 80), "El límite superior no cuadra"
    assert limites_barras([3, 9, 6]) == (0, 10), "El límite superior no cuadra"

    plt.close("all")
    print("Práctica superada: el tamaño y los límites están bien medidos")