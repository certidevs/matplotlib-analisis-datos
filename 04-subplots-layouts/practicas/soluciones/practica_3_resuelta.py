"""Solución de la práctica 3: el eje pequeño dentro de la figura."""

import matplotlib.pyplot as plt


def agrega_inset(fig, ax_principal, caja: tuple[float, float, float, float]):
    """Añade a la figura un eje en `caja` y lo devuelve."""
    return fig.add_axes(caja)


def dentro(ax, ax_padre) -> bool:
    """Devuelve True si el eje `ax` cabe dentro del área de `ax_padre`."""
    x0, y0 = ax.get_position().x0, ax.get_position().y0
    x1, y1 = ax.get_position().x1, ax.get_position().y1
    padre = ax_padre.get_position()
    return x0 >= padre.x0 and x1 <= padre.x1 and y0 >= padre.y0 and y1 <= padre.y1


if __name__ == "__main__":
    fig, principal = plt.subplots(figsize=(8, 5))
    principal.plot([1, 2, 3], [4, 9, 6])

    inset = agrega_inset(fig, principal, (0.55, 0.15, 0.3, 0.3))
    assert len(fig.axes) == 2, f"La figura debe tener dos ejes, tiene {len(fig.axes)}"
    assert inset is not principal, "El eje insertado es el mismo que el principal"

    assert dentro(inset, principal), "El eje pequeño no cabe dentro del grande"
    assert not dentro(principal, inset), "El grande no cabe dentro del pequeño"
    assert not dentro(inset, agrega_inset(fig, principal, (0.9, 0.9, 0.2, 0.2))), (
        "Un eje que se sale de la figura no puede caber dentro de otro"
    )

    plt.close("all")
    print("Práctica superada: el eje insertado está donde debe")