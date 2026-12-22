"""Solución de la práctica 2: el espaciado que deja sitio a los textos."""

import matplotlib.pyplot as plt


def lamina():
    """Devuelve la figura y los ejes de una lámina de dos gráficos apilados."""
    fig, ejes = plt.subplots(2, 1, figsize=(7, 6), layout="constrained")
    fig.suptitle("Ventas de Brújula por mes y por categoría en los dos años")
    for eje in ejes:
        eje.set_ylabel("Importe vendido (€)")
        eje.plot([1, 2, 3, 4], [3, 5, 4, 7])
    return fig, ejes


def se_solapan(uno, otro) -> bool:
    """Devuelve True si las cajas de los dos ejes tienen algún punto en común."""
    caja_uno = uno.get_position()
    caja_otro = otro.get_position()
    solapa_ancho = min(caja_uno.x1, caja_otro.x1) - max(caja_uno.x0, caja_otro.x0)
    solapa_alto = min(caja_uno.y1, caja_otro.y1) - max(caja_uno.y0, caja_otro.y0)
    return solapa_ancho > 0 and solapa_alto > 0


def hay_solapes(fig) -> bool:
    """Devuelve True si algún par de ejes de la figura se pisa."""
    for indice, eje in enumerate(fig.axes):
        for otro in fig.axes[indice + 1 :]:
            if se_solapan(eje, otro):
                return True
    return False


def caben(fig) -> bool:
    """Devuelve True si todos los ejes caben dentro de la figura, sin salirse."""
    for eje in fig.axes:
        x0, y0, ancho, alto = eje.get_position().bounds
        if x0 < 0 or y0 < 0 or x0 + ancho > 1 or y0 + alto > 1:
            return False
    return True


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