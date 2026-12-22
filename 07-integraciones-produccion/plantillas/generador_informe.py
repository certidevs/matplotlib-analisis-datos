"""Genera las figuras de un informe y las guarda con reintento y registro.

Esta pieza no es de la lección: es un patrón listo para llevarse a un proyecto
propio. Lee una tabla de ventas, dibuja las figuras acordadas, guarda cada una
con reintentos y escribe un índice con lo que ha hecho. Si una figura falla, se
anota el motivo y el resto sigue.

Uso, desde la carpeta del repositorio:

    uv run python 07-integraciones-produccion/plantillas/generador_informe.py

Las pruebas están en `pruebas/test_generador_informe.py`.
"""

from __future__ import annotations

import logging
import time
from pathlib import Path
from typing import Callable

import matplotlib

matplotlib.use("Agg")  # en un proyecto propio se puede quitar: aquí no hay ventana

import matplotlib.pyplot as plt
import pandas as pd

REGISTRO = logging.getLogger("informe")
COLUMNAS = ["fecha", "canal", "importe"]


def cargar_ventas(ruta_datos: Path) -> pd.DataFrame:
    """Lee el CSV de ventas y deja la fecha como fecha.

    Si faltan columnas, avisa del error con el nombre del fichero y vuelve a
    lanzarlo: quien llama tiene que saber que los datos están mal.
    """
    ventas = pd.read_csv(ruta_datos)
    faltan = [columna for columna in COLUMNAS if columna not in ventas.columns]
    if faltan:
        raise ValueError(f"Faltan columnas en {ruta_datos.name}: {', '.join(faltan)}")
    return ventas.assign(fecha=pd.to_datetime(ventas["fecha"]))


def tabla_mensual(ventas: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una fila por mes con el importe vendido, con el año y el mes."""
    mensual = ventas.assign(anio=ventas["fecha"].dt.year, mes=ventas["fecha"].dt.month)
    return mensual.groupby(["anio", "mes"], as_index=False)["importe"].sum()


def figura_mensual(mensual: pd.DataFrame):
    """Dibuja el importe por mes y devuelve la figura."""
    etiquetas = [f"{anio}-{mes:02d}" for anio, mes in zip(mensual["anio"], mensual["mes"])]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(range(len(mensual)), mensual["importe"], color="#2f6f9f", linewidth=2)
    ax.set_xticks(range(len(mensual)), labels=etiquetas, rotation=45, ha="right")
    ax.set_title("Importe vendido por mes")
    ax.set_ylabel("Importe (€)")
    ax.grid(axis="y", color="#e7e7e7")
    return fig


def figura_canal(ventas: pd.DataFrame):
    """Dibuja el importe por canal, de menor a mayor, y devuelve la figura."""
    canales = ventas.groupby("canal")["importe"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.barh(canales.index, canales.values, color="#2f6f9f")
    ax.set_title("Importe vendido por canal")
    ax.set_xlabel("Importe (€)")
    return fig


def guarda_con_reintentos(
    fig,
    destino: Path,
    guardar: Callable | None = None,
    intentos: int = 3,
    espera: float = 0.0,
) -> Path:
    """Guarda `fig` en `destino` y devuelve la ruta.

    Vuelve a intentarlo hasta `intentos` veces. `guardar` permite pasar una
    función de guardado falsa en las pruebas; por defecto es `fig.savefig`.
    Si al final no se puede, lanza el último error.
    """
    guardar = guardar or fig.savefig
    ultimo: Exception | None = None
    for intento in range(1, intentos + 1):
        try:
            guardar(destino, dpi=150, bbox_inches="tight")
            REGISTRO.info("Guardada %s en el intento %d", destino.name, intento)
            return destino
        except OSError as error:
            ultimo = error
            REGISTRO.warning("No se pudo guardar %s (intento %d): %s", destino.name, intento, error)
            time.sleep(espera)
    assert ultimo is not None
    REGISTRO.error("Se rindió con %s tras %d intentos", destino.name, intentos)
    raise ultimo


def genera_informe(ruta_datos: Path, carpeta_salida: Path, intentos: int = 3) -> dict:
    """Genera todas las figuras y devuelve un resumen de lo que ha hecho.

    El resumen lleva `figuras` con las rutas guardadas y `errores` con los
    motivos de las que no se pudieron guardar.
    """
    carpeta_salida.mkdir(parents=True, exist_ok=True)
    ventas = cargar_ventas(ruta_datos)
    mensual = tabla_mensual(ventas)
    dibujos = {
        "mensual": (figura_mensual, mensual),
        "canal": (figura_canal, ventas),
    }
    resumen = {"figuras": {}, "errores": {}}
    for nombre, (dibuja, datos) in dibujos.items():
        destino = carpeta_salida / f"{nombre}.png"
        fig = dibuja(datos)
        try:
            guarda_con_reintentos(fig, destino, intentos=intentos)
            resumen["figuras"][nombre] = str(destino)
        except OSError as error:
            resumen["errores"][nombre] = str(error)
        finally:
            plt.close(fig)
    return resumen


def escribe_indice(carpeta_salida: Path, resumen: dict) -> Path:
    """Escribe un Markdown con las figuras hechas y los errores."""
    lineas = ["# Figuras del informe", ""]
    for nombre, ruta in resumen["figuras"].items():
        lineas.append(f"- {nombre}: `{Path(ruta).name}`")
    for nombre, motivo in resumen["errores"].items():
        lineas.append(f"- {nombre}: no se pudo guardar ({motivo})")
    indice = carpeta_salida / "indice.md"
    indice.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return indice


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    raiz = Path(__file__).resolve().parents[2]
    resumen = genera_informe(raiz / "datos" / "ventas.csv", raiz / "salidas" / "informe")
    escribe_indice(raiz / "salidas" / "informe", resumen)
    print(f"Figuras: {', '.join(resumen['figuras']) or 'ninguna'}")
    print(f"Errores: {len(resumen['errores'])}")