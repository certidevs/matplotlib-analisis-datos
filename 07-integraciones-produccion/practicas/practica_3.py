"""Práctica 3: la figura dentro de un informe HTML.

La lección de integraciones mete la figura en un HTML con base64, sin ficheros
sueltos. Haces tú esa conversión y escribes el informe.

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

    uv run python 07-integraciones-produccion/practicas/practica_3.py

El informe se escribe en `salidas/`, en la raíz del repositorio. La solución
está en soluciones/practica_3_resuelta.py.
"""

import base64
import io
from pathlib import Path

SALIDAS = Path(__file__).resolve().parents[2] / "salidas"
CABECERA_PNG = b"\x89PNG\r\n\x1a\n"


def figura_base64(fig) -> str:
    """Devuelve la figura como texto en base64.

    Guárdala en un `io.BytesIO` con `savefig`, en formato png y con
    `bbox_inches="tight"`, y codifica lo leído con `base64.b64encode`.
    """
    raise NotImplementedError


def escribe_informe(ruta: Path, titulo: str, imagenes: list[str]) -> Path:
    """Escribe un HTML con una imagen por cada texto de `imagenes` y lo devuelve.

    Cada imagen va en un `<img>` con `src="data:image/png;base64,..."`. El
    `<title>` lleva `titulo`.
    """
    raise NotImplementedError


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