"""Solución de la práctica 2: el mismo gráfico con las dos interfaces."""

import matplotlib.pyplot as plt

VALORES = [3, 7, 5, 9, 12, 8]
TITULO = "Ventas por día"


def con_pyplot(valores: list[float]):
    """Dibuja `valores` con pyplot y devuelve los ejes activos."""
    plt.plot(valores)
    plt.title(TITULO)
    return plt.gca()


def con_ejes(valores: list[float]):
    """Dibuja `valores` con la API orientada a objetos y devuelve (fig, ax)."""
    fig, ax = plt.subplots()
    ax.plot(valores)
    ax.set_title(TITULO)
    return fig, ax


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