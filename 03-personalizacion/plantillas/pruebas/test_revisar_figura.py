"""Pruebas del revisor de figuras.

No hacen falta los datos del curso: cada prueba dibuja su figura.

    uv run pytest 03-personalizacion/plantillas/pruebas
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from revisar_figura import escribe_informe, medidas, problemas, veredicto  # noqa: E402


def figura_buena():
    """Una figura con título, nombres de ejes y tamaño suficiente."""
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(["A", "B", "C"], [3, 5, 2], color="#2f6f9f")
    ax.set_title("Ventas por categoría")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Importe (€)")
    return fig


def test_mide_la_figura_en_pixeles() -> None:
    fig = plt.subplots(figsize=(8, 4))[0]
    assert medidas(fig) == (800, 400), f"La figura mide {medidas(fig)}"
    plt.close(fig)


def test_la_figura_buena_no_tiene_problemas() -> None:
    fig = figura_buena()
    assert problemas(fig) == [], f"Hay problemas donde no los hay: {problemas(fig)}"
    assert veredicto([]) == "La figura se puede enseñar"
    plt.close(fig)


def test_la_figura_pequena_se_queja() -> None:
    fig = figura_buena()
    fig.set_size_inches(4, 2)
    assert any("resolución" in problema for problema in problemas(fig)), problemas(fig)
    plt.close(fig)


def test_sin_titulo_ni_nombres_de_ejes() -> None:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot([1, 2, 3], [3, 5, 2])
    encontrados = problemas(fig)
    assert "Sin título" in encontrados, encontrados
    assert "Falta el nombre del eje horizontal" in encontrados, encontrados
    assert "Falta el nombre del eje vertical" in encontrados, encontrados
    plt.close(fig)


def test_las_barras_que_no_empiezan_en_cero() -> None:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(["A", "B"], [3, 5])
    ax.set_title("Ventas")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Importe (€)")
    ax.set_ylim(2, 6)
    assert "Las barras no empiezan en cero" in problemas(fig)
    plt.close(fig)


def test_el_informe_escribe_el_veredicto(tmp_path: Path) -> None:
    fig = figura_buena()
    informe = escribe_informe(fig, tmp_path / "informe.md")
    texto = informe.read_text(encoding="utf-8")
    assert "Veredicto: La figura se puede enseñar" in texto
    assert "800 por 400 píxeles" in texto
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot([1, 2], [3, 5])
    informe = escribe_informe(fig, tmp_path / "otro.md")
    texto = informe.read_text(encoding="utf-8")
    assert "Veredicto: Hay 3 problemas que arreglar" in texto, texto
    assert texto.count("- ") == 3, texto
    plt.close(fig)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(pytest.main([__file__, "-q"]))