"""Pruebas del generador de figuras del informe.

Se ejecutan con las ventas escritas a mano que crea cada prueba, así que no
necesitan los datos del curso ni la red:

    uv run pytest 07-integraciones-produccion/plantillas/pruebas
"""

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from generador_informe import (  # noqa: E402
    cargar_ventas,
    escribe_indice,
    genera_informe,
    guarda_con_reintentos,
    tabla_mensual,
)

COLUMNAS = ["fecha", "canal", "importe"]


def ventas_de_prueba(ruta: Path) -> Path:
    """Escribe un CSV pequeño con dos años de ventas y devuelve su ruta."""
    filas = []
    for mes in ("2024-01", "2024-02", "2025-01", "2025-02"):
        for canal, importe in (("Web", 100.0), ("Tienda", 50.0)):
            filas.append({"fecha": f"{mes}-15", "canal": canal, "importe": importe})
    destino = ruta / "ventas.csv"
    pd.DataFrame(filas, columns=COLUMNAS).to_csv(destino, index=False)
    return destino


def test_carga_y_avisa_de_las_columnas_faltantes(tmp_path: Path) -> None:
    ruta = ventas_de_prueba(tmp_path)
    ventas = cargar_ventas(ruta)
    assert len(ventas) == 8, "Deben haber ocho filas"
    assert str(ventas["fecha"].dtype).startswith("datetime"), "La fecha debe ser fecha"

    roto = tmp_path / "roto.csv"
    pd.DataFrame({"dia": ["2025-01-15"], "importe": [1.0]}).to_csv(roto, index=False)
    with pytest.raises(ValueError, match="Faltan columnas"):
        cargar_ventas(roto)


def test_la_tabla_mensual_suma_por_mes(tmp_path: Path) -> None:
    ventas = cargar_ventas(ventas_de_prueba(tmp_path))
    mensual = tabla_mensual(ventas)
    assert len(mensual) == 4, f"Hay cuatro meses, no {len(mensual)}"
    assert mensual["importe"].iloc[0] == 150.0, "Cada mes suma 150"
    assert list(mensual["anio"]) == [2024, 2024, 2025, 2025]
    assert list(mensual["mes"]) == [1, 2, 1, 2]


def test_guarda_a_la_primera(tmp_path: Path) -> None:
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])
    llamadas = []

    def guardar_falso(ruta, **kwargs):
        llamadas.append(ruta)
        Path(ruta).write_bytes(b"falso")

    destino = guarda_con_reintentos(fig, tmp_path / "figura.png", guardar=guardar_falso)
    assert destino.name == "figura.png"
    assert len(llamadas) == 1, "No hace falta reintentar"
    plt.close(fig)


def test_vuelve_a_intentar_hasta_que_guarda(tmp_path: Path) -> None:
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])
    intentos = []

    def guardar_a_metadespues(ruta, **kwargs):
        intentos.append(ruta)
        if len(intentos) < 3:
            raise OSError("disco lleno")

    guarda_con_reintentos(fig, tmp_path / "figura.png", guardar=guardar_a_metadespues, intentos=3)
    assert len(intentos) == 3, f"Deberían ser tres intentos, fueron {len(intentos)}"
    plt.close(fig)


def test_se_rinde_y_cuenta_el_motivo(tmp_path: Path) -> None:
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])

    def guardar_roto(ruta, **kwargs):
        raise OSError("sin espacio")

    with pytest.raises(OSError, match="sin espacio"):
        guarda_con_reintentos(fig, tmp_path / "figura.png", guardar=guardar_roto, intentos=2)
    plt.close(fig)


def test_el_informe_se_lleva_las_figuras_y_el_indice(tmp_path: Path) -> None:
    ruta_datos = ventas_de_prueba(tmp_path)
    resumen = genera_informe(ruta_datos, tmp_path / "salidas")
    assert sorted(resumen["figuras"]) == ["canal", "mensual"], f"Resumen: {resumen}"
    assert resumen["errores"] == {}, "No debería haber errores"
    for nombre, figura in resumen["figuras"].items():
        assert Path(figura).stat().st_size > 0, f"{nombre} está vacía"

    indice = escribe_indice(tmp_path / "salidas", resumen)
    texto = indice.read_text(encoding="utf-8")
    assert "mensual: `mensual.png`" in texto
    assert "no se pudo guardar" not in texto