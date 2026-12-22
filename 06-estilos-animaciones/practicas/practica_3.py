"""Práctica 3: la función que actualiza la animación.

La lección de animaciones pasa todo el trabajo a una función que recibe el
fotograma y mueve los artistas. Escribes tú esa función y la compruebas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 06-estilos-animaciones/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

import matplotlib.pyplot as plt
import numpy as np


def senal(x: np.ndarray, amplitud: float, pasos: int) -> np.ndarray:
    """Devuelve una tabla con la onda de cada fotograma.

    La fila `k` es `amplitud * sin(x + 0.1 * k)`. Sale una tabla de `pasos`
    filas por `len(x)` columnas.
    """
    raise NotImplementedError


def funcion_de_actualizacion(linea, x: np.ndarray, amplitud: float):
    """Devuelve la función que usa FuncAnimation.

    Recibe el número de fotograma, pone los datos nuevos en `linea` y devuelve
    una tupla con la línea, que es lo que hay que redibujar.
    """
    raise NotImplementedError


if __name__ == "__main__":
    x = np.linspace(0, 2 * np.pi, 100)
    tabla = senal(x, 2.0, 5)
    assert tabla.shape == (5, 100), f"La tabla debe ser de 5 por 100, es de {tabla.shape}"
    assert np.allclose(tabla[0], 2.0 * np.sin(x)), "El primer fotograma no es la onda"
    assert np.allclose(tabla[4], 2.0 * np.sin(x + 0.4)), "El último fotograma va con una fase mal"

    fig, ax = plt.subplots()
    linea, = ax.plot([], [])
    actualizar = funcion_de_actualizacion(linea, x, 2.0)
    devueltos = actualizar(3)
    assert len(devueltos) == 1 and devueltos[0] is linea, "Hay que devolver la línea en una tupla"
    assert np.allclose(linea.get_ydata(), tabla[3]), "La línea no se movió al fotograma 3"

    plt.close("all")
    print("Práctica superada: la animación dibuja los fotogramas que tocan")