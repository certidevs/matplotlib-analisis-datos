# Chuleta: composiciones con GridSpec y layouts

Las órdenes de rejillas, espaciado, subfiguras y ejes insertados del módulo 4.

## GridSpec

| Qué | Orden | Notas |
|---|---|---|
| La rejilla | `rejilla = fig.add_gridspec(filas, columnas)` | Se reparte la figura en celdas |
| Proporciones | `fig.add_gridspec(2, 3, height_ratios=[2, 1])` | El alto de cada fila |
| Anchuras | `fig.add_gridspec(2, 2, width_ratios=[3, 1])` | Y `wspace` para el hueco entre columnas |
| Huecos | `hspace=0.4`, `wspace=0.3` | En fracciones del tamaño del eje |
| Un eje | `ax = fig.add_subplot(rejilla[0, 0])` | Una celda de la rejilla |
| Varias celdas | `ax = fig.add_subplot(rejilla[0, :])` | Una fila entera |
| Una celda anidada | `anidada = rejilla[1, 0].subgridspec(2, 2)` | Rejilla dentro de una celda |
| Todos los ejes de golpe | `ejes = fig.subplots(2, 3)` | Devuelve un array; con una rejilla, un bucle con `fig.add_subplot(rejilla[fila, columna])` |

## El espaciado

| Qué | Orden | Notas |
|---|---|---|
| Reparto automático | `plt.subplots(2, 2, layout="constrained")` | Reserva sitio a títulos y nombres de ejes |
| Ajuste manual | `fig.tight_layout()` o `fig.tight_layout(rect=[0, 0, 0.9, 1])` | `rect` deja hueco a la derecha |
| A mano | `fig.subplots_adjust(left=0.08, right=0.9, top=0.9, bottom=0.12)` | Fracciones de la figura |
| Título de la figura | `fig.suptitle("...", x=0.01, ha="left")` | Con `layout="constrained"` se le reserva su sitio |
| Ejes comunes | `fig.supylabel("...")`, `fig.supxlabel("...")` | Sí reservan sitio; `fig.text` no |
| Comprobar que cabe | `ax.get_position().bounds` | x, y, ancho y alto en fracciones |

## Subfiguras y ejes insertados

| Qué | Orden | Notas |
|---|---|---|
| Subfigura | `sub_izq, sub_der = fig.subfigures(1, 2, wspace=0.05)` | Cada subfigura tiene sus ejes, su título y su colorbar |
| Ejes de la subfigura | `ax = sub_izq.subplots()` | Igual que en una figura normal |
| Eje insertado | `inset = fig.add_axes([0.6, 0.15, 0.25, 0.25])` | Posición en fracciones de la figura |
| Escala distinta | `inset.set_xlim(-1, 1)` | El inset agranda una parte del gráfico |
| La ampliación señalada | `ax.indicate_inset_zoom(inset)` | Dibuja el rectángulo y las líneas que unen |
| Cuántos ejes hay | `len(fig.axes)` | Cuenta también los ejes de los colores |