# Chuleta: personalizar la figura

Las órdenes de títulos, colores, ejes, textos, tamaño y subplots del módulo 3.

## Escribir en la figura

| Qué | Orden | Notas |
|---|---|---|
| Título | `ax.set_title("...", fontsize=14, fontweight="bold")` | Los argumentos van sueltos, no en un diccionario |
| Nombres de los ejes | `ax.set_xlabel("...")`, `ax.set_ylabel("...")` | |
| Texto suelto | `ax.text(x, y, "...", va="center")` | No reserva espacio: puede pisar la línea |
| Texto con flecha | `ax.annotate("...", xy=(x, y), xytext=(0, 12), textcoords="offset points")` | El texto se mueve en puntos |
| Subtítulo | `ax.text(0, 1.02, "...", transform=ax.transAxes)` | Coordenadas de los ejes, de 0 a 1, no de los datos |
| Leyenda | `ax.legend(frameon=False, loc="upper left")` | Con `label=` en cada línea |

## Color, marcadores y líneas

| Qué | Orden | Notas |
|---|---|---|
| Formas de escribir un color | `"coral"`, `"#f08080"`, `(0.94, 0.5, 0.5)` | Nombre, hexadecimal o tupla de 0 a 1 |
| Transparencia | `color=(0.94, 0.5, 0.5, 0.6)` | El cuarto número es el alfa |
| Estilo corto | `ax.plot(x, y, "o--", color="coral", linewidth=2)` | Marcador, línea y color en una cadena |
| Marcadores | `marker="o"`, `markersize=6`, `markeredgecolor="white"` | |
| Línea | `linestyle="--"`, `solid_capstyle="round"` | `"-"`, `"--"`, `"-."`, `":"` |
| Color por valor | `cmap="viridis"`, `norm=Normalize(min, max)` | |

## Ejes, marcas y cuadrícula

| Qué | Orden | Notas |
|---|---|---|
| Límites | `ax.set_xlim(0, 330000)`, `ax.set_ylim(bottom=0)` | |
| Escala | `ax.set_xscale("log")` | |
| Marcas y nombres | `ax.set_xticks(posiciones, labels=etiquetas)` | |
| Números en miles | `ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v/1000:.0f}k"))` | |
| Tamaño de los números | `ax.tick_params(axis="both", labelsize=9)` | |
| Cuadrícula | `ax.grid(axis="y", color="#e7e7e7")` | Solo las líneas horizontales, y claras |
| Quitar bordes | `ax.spines[["top", "right"]].set_visible(False)` | |
| Segunda escala | `ax2 = ax.twinx()` | Engaña: mejor dos gráficos apilados |

## Tamaño y salida

| Qué | Orden | Notas |
|---|---|---|
| Tamaño | `plt.subplots(figsize=(7, 3.5))` | Pulgadas |
| Resolución | `fig.savefig("figura.png", dpi=300)` | 100 dpi para pantalla, 300 para imprimir |
| Píxeles de verdad | `fig.canvas.get_width_height()` | Pulgadas por dpi |
| Proporción | `ax.set_aspect("equal")` | Un punto por unidad en los dos ejes |
| Márgenes | `fig.subplots_adjust(left=0.1, right=0.95)` | En fracciones de la figura |

## Temas y subplots

| Qué | Orden | Notas |
|---|---|---|
| Estilo predefinido | `plt.style.use("seaborn-v0_8-whitegrid")` | Antes de dibujar |
| Un ajuste suelto | `with plt.rc_context({"font.size": 14}):` | Solo dentro del bloque |
| Cuadrícula de ejes | `fig, ejes = plt.subplots(2, 3, sharey=True)` | `sharey=True` da la misma escala |
| Recorrerlos | `for ax, categoria in zip(ejes.flat, columnas):` | |
| Una leyenda sola | `ejes[0, 0].legend(frameon=False)` | Si todos usan los mismos colores |
| Título de la figura | `fig.suptitle("...")` | Reserva sitio con `layout="constrained"` |