"""Práctica 2: el mismo gráfico con las dos interfaces.

La lección de conceptos básicos compara pyplot con la API orientada a objetos.
Aquí dibujas el mismo gráfico de las dos formas y compruebas que los datos y el
título son los mismos.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 01-introduccion-instalacion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import matplotlib.pyplot as plt

VALORES = [3, 7, 5, 9, 12, 8]
TITULO = "Ventas por día"


def con_pyplot(valores: list[float]):
    """Dibuja `valores` con pyplot, le pone el título y devuelve los ejes activos.

    Usa `plt.plot`, `plt.title` y `plt.gca` para devolver los ejes.
    """
    raise NotImplementedError


def con_ejes(valores: list[float]):
    """Dibuja `valores` con la API orientada a objetos y devuelve (fig, ax).

    Crea la figura con `plt.subplots`, traza con `ax.plot` y pon el título con
    `ax.set_title`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    ejes_pyplot = con_pyplot(VALORES)
    assert len(ejes_pyplot.lines) == 1, "En el gráfico de pyplot falta la línea"
    assert list(ejes_pyplot.lines[0].get_ydata()) == VALORES, "La línea no lleva los valores"
    assert ejes_pyplot.get_title() == TITULO, "El título de pyplot no está"

    fig, ax = con_ejes(VALORES)
    assert len(ax.lines) == 1, "En el gráfico de la API falta la línea"
    assert list(ax.lines[0].get_ydata()) == VALORES, "La línea no lleva los valores"
    assert ax.get_title() == TITULO, "El título de la API no está"

    assert ax.get_ylim()[0] == ejes_pyplot.get_ylim()[0], "Los dos ejes no empiezan igual"

    plt.close("all")
    print("Práctica superada: las dos interfaces dibujan lo mismo")