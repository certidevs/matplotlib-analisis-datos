# Chuleta: contar una conclusión

Las órdenes de color, anotaciones, cuadrículas y exportación del módulo.

## Color con intención

| Qué | Orden | Cuándo |
|---|---|---|
| Resaltar una serie | Color propio para la respuesta y `#9a9a9a` para el resto | Comparaciones con una serie destacada |
| Cantidades | `mpl.colormaps["viridis"](norma(valores))` con `Normalize(min, max)` | El color sigue el orden de los números |
| Desviaciones de un centro | `mpl.colormaps["RdBu"](norma_div(valores))` con `TwoSlopeNorm(vmin=-limite, vcenter=0, vmax=limite)` | El blanco queda en el cero |
| Daltonismo y blanco y negro | La matriz de Machado y la luminosidad `0.299 r + 0.587 g + 0.114 b` | Comprobar que el gráfico se lee sin color |

## Escribir sobre el gráfico

| Qué | Orden | Notas |
|---|---|---|
| Texto en una posición de datos | `ax.text(x, y, "...")` | No reserva espacio: puede pisar la línea |
| Texto con flecha | `ax.annotate("...", xy=(x, y), xytext=(x2, y2), arrowprops={"arrowstyle": "->"})` | El texto va en un hueco libre |
| Referencia horizontal | `ax.axhline(valor, linestyle="--")` | |
| Etiqueta de la referencia en el borde | `ax.text(0.02, valor, "...", transform=ax.get_yaxis_transform())` | Horizontal es fracción del eje, vertical es de los datos |
| Subtítulo | `ax.text(0, 1.02, "...", transform=ax.transAxes)` | |
| Fuente al pie | `fig.supxlabel("...", x=0.01, ha="left")` | Reserva sitio; `fig.text` no |

## Cuadrículas

| Qué | Orden | Notas |
|---|---|---|
| Seis paneles | `fig, ejes = plt.subplots(2, 3, sharey=True, layout="constrained")` | |
| Recorrer los ejes | `for ax, categoria in zip(ejes.flat, columnas)` | |
| Misma escala vertical | `sharey=True` | Sin ella, cada panel eligió su escala y engaña |
| Leyenda única | `ejes[0, 0].legend(frameon=False)` | Todos los paneles usan los mismos colores |
| Título de la figura | `fig.suptitle("...", x=0.01, ha="left")` | Y `fig.supylabel`, `fig.supxlabel` para los ejes comunes |

## Estilo y exportación

| Qué | Orden | Notas |
|---|---|---|
| Archivo de estilo | `Path("brujula.mplstyle").write_text(estilo)` y `plt.style.use("brujula.mplstyle")` | Una clave y un valor por línea |
| Cambiar ajustes solo en un bloque | `with plt.rc_context({"font.size": 16}):` | Fuera del bloque, el estilo sigue igual |
| PNG | `fig.savefig("x.png", dpi=150, bbox_inches="tight")` | Depende del dpi |
| SVG y PDF | `fig.savefig("x.svg")`, `fig.savefig("x.pdf")` | Vectoriales: el dpi no cambia su calidad |
| Cerrar figuras | `plt.close(fig)` | Sin el cierre se acumulan en memoria |