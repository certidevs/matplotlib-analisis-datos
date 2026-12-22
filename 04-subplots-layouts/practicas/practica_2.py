"""Práctica 2: el espaciado que deja sitio a los textos.

La lección de constrained_layout y tight_layout existe porque los textos de una
lámina se pisan o se salen de la figura. Aquí montas una lámina con títulos
largos y compruebas que ningún eje pisa a otro.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 04-subplots-layouts/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import matplotlib.pyplot as plt


def lamina():
    """Devuelve la figura y los ejes de una lámina de dos gráficos apilados.

    La figura lleva un título de figura largo, un nombre de eje vertical largo
    y dos ejes con `figsize=(7, 6)`. El espaciado tiene que dejar sitio a los
    tres textos: usa `layout="constrained"` al crear la figura.
    """
    raise NotImplementedError


def se_solapan(uno, otro) -> bool:
    """Devuelve True si las cajas de los dos ejes tienen algún punto en común."""
    raise NotImplementedError


def hay_solapes(fig) -> bool:
    """Devuelve True si algún par de ejes de la figura se pisa."""
    raise NotImplementedError


def caben(fig) -> bool:
    """Devuelve True si todos los ejes caben dentro de la figura, sin salirse."""
    raise NotImplementedError


if __name__ == "__main__":
    fig, ejes = lamina()
    assert len(ejes) == 2, "La lámina tiene dos gráficos"
    assert fig._suptitle is not None, "Falta el título de la figura"

    assert not hay_solapes(fig), "Hay dos ejes que se pisan"
    assert caben(fig), "Algún eje se sale de la figura y el texto queda cortado"

    assert not se_solapan(ejes[0], ejes[1]), "Los dos ejes se pisan"
    assert se_solapan(ejes[0], ejes[0]), "Un eje siempre se pisa a sí mismo"

    plt.close("all")
    print("Práctica superada: la lámina tiene sitio para todos sus textos")