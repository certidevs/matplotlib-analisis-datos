"""Revisa una figura antes de enseñarla y escribe su informe.

Esta pieza no es de la lección: es un revisor listo para llevarse a un proyecto
propio. Mira lo que se suele olvidar antes de publicar una figura: la
resolución, el título, los nombres de los ejes y el cero de las barras. Devuelve
los problemas encontrados y puede escribirlos en un Markdown.

Uso, desde la carpeta del repositorio:

    uv run python 03-personalizacion/plantillas/revisar_figura.py

Las pruebas están en `pruebas/test_revisar_figura.py`.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

MINIMO_PXELES = (600, 400)


def medidas(fig) -> tuple[int, int]:
    """Devuelve el ancho y el alto de la figura en píxeles."""
    ancho, alto = fig.canvas.get_width_height()
    return (int(ancho), int(alto))


def tiene_titulo(fig) -> bool:
    """Devuelve True si la figura o sus ejes llevan título."""
    if fig.texts:
        return True
    return any(bool(eje.get_title()) for eje in fig.axes)


def problemas(fig) -> list[str]:
    """Devuelve los problemas de la figura, siempre en el mismo orden."""
    encontrados = []
    ancho, alto = medidas(fig)
    if ancho < MINIMO_PXELES[0] or alto < MINIMO_PXELES[1]:
        encontrados.append(f"Baja resolución: {ancho} por {alto} píxeles")
    if not tiene_titulo(fig):
        encontrados.append("Sin título")
    for eje in fig.axes:
        if not eje.get_xlabel():
            encontrados.append("Falta el nombre del eje horizontal")
        if not eje.get_ylabel():
            encontrados.append("Falta el nombre del eje vertical")
        if len(eje.patches) and eje.get_ylim()[0] > 0:
            encontrados.append("Las barras no empiezan en cero")
    return encontrados


def veredicto(problemas_encontrados: list[str]) -> str:
    """Devuelve el veredicto de la revisión."""
    if not problemas_encontrados:
        return "La figura se puede enseñar"
    return f"Hay {len(problemas_encontrados)} problemas que arreglar"


def escribe_informe(fig, ruta: Path) -> Path:
    """Escribe la revisión en un Markdown y devuelve su ruta."""
    encontrados = problemas(fig)
    lineas = [
        "# Revisión de la figura",
        "",
        f"Medidas: {medidas(fig)[0]} por {medidas(fig)[1]} píxeles",
        "",
        f"Veredicto: {veredicto(encontrados)}",
        "",
    ]
    if encontrados:
        lineas += [f"- {problema}" for problema in encontrados]
    else:
        lineas.append("Sin problemas.")
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[2]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(["A", "B", "C"], [3, 5, 2], color="#2f6f9f")
    ax.set_title("Ventas por categoría")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Importe (€)")
    informe = escribe_informe(fig, raiz / "salidas" / "revision" / "informe.md")
    print(f"Veredicto: {veredicto(problemas(fig))}")
    print(f"Informe: {informe.relative_to(raiz)}")
    plt.close(fig)