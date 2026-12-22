# Chuleta: estilos, colormaps, animaciones y widgets

Las órdenes del módulo 6.

## rcParams y archivos de estilo

| Qué | Orden | Notas |
|---|---|---|
| Leer un ajuste | `plt.rcParams["lines.linewidth"]` | Devuelve lo que vale ahora |
| Cambiarlo | `plt.rcParams.update({"font.size": 11})` | Para toda la sesión |
| Solo en un bloque | `with plt.rc_context({"font.size": 18}):` | Fuera del bloque vuelve atrás |
| Estilo predefinido | `plt.style.use("ggplot")` | Antes de dibujar |
| Estilo propio | `Path("casa.mplstyle").write_text("lines.linewidth: 2.5\n")` | Una clave y un valor por línea |
| Aplicar el propio | `plt.style.use("casa.mplstyle")` | Sin la ruta, Matplotlib lo busca en sus carpetas |
| Volver al estilo | `plt.style.use("default")` | |
| Los que hay | `plt.style.available` | |

## Colormaps

| Qué | Orden | Notas |
|---|---|---|
| Elegirlo | `ax.scatter(x, y, c=valores, cmap="viridis")` | |
| Cuáles hay | `sorted(mpl.colormaps)` | Los nombres; con `mpl.colormaps["viridis"]` coges uno |
| Normalizar | `norma = mpl.colors.Normalize(vmin=minimo, vmax=maximo)` | Lleva los datos al tramo de 0 a 1 |
| Centro en blanco | `mpl.colors.TwoSlopeNorm(vmin=-5, vcenter=0, vmax=5)` | Para desviaciones de un centro |
| El color de un valor | `mpl.colormaps["viridis"](norma(valor))` | Devuelve RGBA |
| Colormap propio | `mpl.colors.LinearSegmentedColormap.from_list("casa", ["#f5f5f5", "#2f6f9f"])` | Con dos o más colores |
| La barra de colores | `fig.colorbar(im, ax=ax)` | |

## Animaciones

| Qué | Orden | Notas |
|---|---|---|
| Verla en un cuaderno | `%matplotlib widget` | Necesita `ipympl` |
| Función de actualización | `def actualizar(fotograma):` con `linea.set_data(x, y)` y `return linea,` | Devuelve lo que cambia |
| La animación | `ani = animation.FuncAnimation(fig, actualizar, frames=100, interval=50)` | `interval` en milisegundos |
| Más rápida | `blit=True` | Solo redibuja los artistas que cambian |
| Fotogramas hechos | `animation.ArtistAnimation(fig, lista_de_fotogramas)` | Cada fotograma es una lista de artistas |
| Guardar en GIF | `ani.save("onda.gif", writer="pillow", fps=20)` | Necesita Pillow |
| Guardar en MP4 | `ani.save("onda.mp4", writer=animation.FFMpegWriter(fps=20))` | Necesita FFmpeg instalado |
| Parar | `plt.close()` | Libera la animación |

## Widgets

| Qué | Orden | Notas |
|---|---|---|
| El eje del widget | `ax_control = plt.axes([0.2, 0.12, 0.65, 0.03])` | Posición absoluta en la figura |
| Deslizador | `widgets.Slider(ax_control, "Amplitud", 0.1, 3.0, valinit=1.0)` | |
| Selector de rango | `widgets.RangeSlider(ax_control, "Rango", valmin=minimo, valmax=maximo)` | Dos pomos |
| Botón | `widgets.Button(ax_control, "sin(x)")` | Con `hovercolor` se ve al pasar el ratón |
| Casillas | `widgets.CheckButtons(ax_control, etiquetas, [True, False])` | |
| Escuchar un cambio | `deslizador.on_changed(actualizar)` | La función recibe el valor |
| Escuchar un clic | `boton.on_clicked(mostrar)` | |
| Eventos de ratón | `fig.canvas.mpl_connect("button_press_event", al_hacer_clic)` | El evento lleva `xdata`, `ydata` e `inaxes` |
| Redibujar | `fig.canvas.draw_idle()` | Al final de la función que cambia la figura |