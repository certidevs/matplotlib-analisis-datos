# Chuleta: gráficos avanzados

Las órdenes de 3D, contornos, mapas de calor, polares, cajas y barras de error
del módulo 5.

## Gráficos 3D

| Qué | Orden | Notas |
|---|---|---|
| Los ejes 3D | `ax = fig.add_subplot(projection="3d")` | Con `plt.subplots()` no basta |
| Superficie | `ax.plot_surface(x, y, z, cmap="viridis")` | x, y y z son rejillas de `np.meshgrid` |
| Rejilla de puntos | `X, Y = np.meshgrid(x, y)` | Hace falta para la superficie |
| Puntos | `ax.scatter(x, y, z, s=20)` | |
| Barras | `ax.bar(x, valores, zdir="y")` | `zdir` dice por dónde crecen |
| Ángulo de vista | `ax.view_init(elev=25, azim=-60)` | Elevación y giro |
| Etiquetas del eje z | `ax.set_zlabel("Importe (€)")` | |

## Contorno, imshow y mapas de calor

| Qué | Orden | Notas |
|---|---|---|
| Curvas de nivel | `ax.contour(x, y, z, levels=10)` | Líneas de igual valor |
| Con relleno | `ax.contourf(x, y, z, levels=10, cmap="viridis")` | Y `fig.colorbar()` para la escala |
| Matriz como imagen | `ax.imshow(matriz, cmap="viridis", aspect="auto")` | `aspect="auto"` estira las celdas |
| Celdas de colores | `ax.pcolormesh(x, y, z, shading="auto")` | Acepta los bordes de las celdas |
| Etiquetas en las celdas | `ax.text(col, fila, str(valor), ha="center", va="center")` | Un texto por celda |
| La escala | `fig.colorbar(im, ax=ax, label="Importe (€)")` | |

## Gráficos polares

| Qué | Orden | Notas |
|---|---|---|
| Los ejes polares | `ax = fig.add_subplot(projection="polar")` | |
| Una línea | `ax.plot(angulos, radios)` | Ángulos en radianes |
| Radar | `ax.fill(angulos, radios, alpha=0.3)` | Para cerrar la figura, repite el primer ángulo al final |
| Marcas de ángulo | `ax.set_xticks(angulos, labels=etiquetas)` | |
| Radio máximo | `ax.set_ylim(0, 100)` | |

## Cajas, violines y barras de error

| Qué | Orden | Notas |
|---|---|---|
| Caja | `ax.boxplot(grupos)` | Con `patch_artist=True` se colorean |
| Violín | `ax.violinplot(grupos, showmeans=True)` | Muestra la forma, no solo los cuartiles |
| Cajas y violines a la vez | `parts = ax.violinplot(grupos)` y `ax.boxplot(grupos, widths=0.15)` | |
| Barras de error | `ax.errorbar(x, medias, yerr=errores, fmt="o")` | Di en el gráfico qué es: desviación típica, error estándar o un intervalo |
| Los cuartiles a mano | `np.percentile(valores, [25, 50, 75])` | Lo que dibuja la caja |
| Atípicos | `q1 - 1.5 * iqr` y `q3 + 1.5 * iqr` | Fuera de esos límites se pintan sueltos |