"""Solución de la práctica 3: la figura dentro de un informe HTML."""

import base64
import io
from pathlib import Path

SALIDAS = Path(__file__).resolve().parents[3] / "salidas"
CABECERA_PNG = b"\x89PNG\r\n\x1a\n"


def figura_base64(fig) -> str:
    """Devuelve la figura como texto en base64."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=100, bbox_inches="tight")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def escribe_informe(ruta: Path, titulo: str, imagenes: list[str]) -> Path:
    """Escribe un HTML con una imagen por cada texto de `imagenes` y lo devuelve."""
    partes = [
        "<!DOCTYPE html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        f"<title>{titulo}</title>",
        "</head>",
        "<body>",
        f"<h1>{titulo}</h1>",
    ]
    for imagen in imagenes:
        partes.append(f'<img src="data:image/png;base64,{imagen}" alt="{titulo}" />')
    partes += ["</body>", "</html>"]
    ruta.write_text("\n".join(partes), encoding="utf-8")
    return ruta


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    SALIDAS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot([1, 2, 3, 4], [3, 5, 4, 8], color="royalblue")
    ax.set_title("Ventas por día")

    texto = figura_base64(fig)
    assert isinstance(texto, str), "Devuelve texto, no bytes"
    assert base64.b64decode(texto)[:8] == CABECERA_PNG, "Lo que hay en base64 no es un PNG"
    plt.close(fig)

    informe = escribe_informe(SALIDAS / "informe_practica.html", "Informe de ventas", [texto, texto])
    assert informe.exists(), "El informe no se ha escrito"
    html = informe.read_text(encoding="utf-8")
    assert "Informe de ventas" in html, "El título no está en el HTML"
    assert html.count("<img") == 2, f"Deben haber dos imágenes, hay {html.count('<img')}"

    print("Práctica superada: la figura viaja dentro del informe")