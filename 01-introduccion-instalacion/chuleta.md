# Chuleta: la figura y sus primeras órdenes

Las órdenes del módulo 1. Todas se llaman desde los ejes (`ax.`) o desde la
figura (`fig.`), salvo las de pyplot, que actúan sobre la figura activa.

## Crear y enseñar

| Qué | Orden | Notas |
|---|---|---|
| Figura y ejes | `fig, ax = plt.subplots()` | La forma recomendada: dice sobre qué actúas |
| Varios gráficos | `fig, (ax1, ax2) = plt.subplots(1, 2)` | Devuelve una tupla de ejes |
| Ejes sueltos | `fig.add_subplot(1, 1, 1)` | Filas, columnas y posición dentro de la rejilla |
| pyplot | `plt.plot(x, y)` | Trabaja sobre la figura y los ejes activos |
| Ejes activos | `plt.gca()` | Devuelve los ejes sobre los que actúa pyplot |
| Enseñar | `plt.show()` | En un script abre una ventana; en un cuaderno pinta debajo |

## Las partes de una figura

| Qué | Orden |
|---|---|
| Título | `ax.set_title("...")` |
| Nombre del eje horizontal | `ax.set_xlabel("...")` |
| Nombre del eje vertical | `ax.set_ylabel("...")` |
| Leyenda | `ax.legend()` con `label="..."` en cada línea |
| Cuadrícula | `ax.grid(True)` |
| Límites | `ax.set_xlim(0, 10)`, `ax.set_ylim(0, 20)` |

## Guardar y cerrar

| Qué | Orden | Notas |
|---|---|---|
| Guardar | `fig.savefig("figura.png")` | El formato sale de la extensión |
| Sin bordes de sobra | `fig.savefig("figura.png", bbox_inches="tight")` | |
| Cuántas figuras hay | `plt.get_fignums()` | Una lista con los números de cada figura |
| Cerrar | `plt.close(fig)` o `plt.close("all")` | Libera la memoria al final del script |
| Backend activo | `plt.get_backend()` | `"agg"` en un servidor sin pantalla, `"inline"` en un cuaderno |

## Los tres modos de Jupyter

| Modo | Orden | Para qué |
|---|---|---|
| inline | `%matplotlib inline` | La figura aparece debajo de la celda. Es el que trae Jupyter |
| widget | `%matplotlib widget` | Zoom y guardar. Necesita `ipympl` |
| notebook | `%matplotlib notebook` | Solo en Jupyter antiguo. Mejor `widget` |