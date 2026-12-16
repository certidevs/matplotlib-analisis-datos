# Chuleta: el primer gráfico

Las órdenes que más se usan en este módulo. Todas se llaman desde los ejes
(`ax.`), salvo las de la figura (`fig.`).

## Crear y guardar

| Qué | Orden | Notas |
|---|---|---|
| Figura y ejes | `fig, ax = plt.subplots(layout="constrained")` | Reparte el espacio para que los textos no se pisen |
| Tamaño | `plt.subplots(figsize=(7, 3.5), dpi=100)` | Pulgadas; 100 dpi basta para pantalla, 300 para imprimir |
| Dos gráficos | `fig, (ax1, ax2) = plt.subplots(1, 2, sharey=True)` | `sharey=True` da la misma escala vertical |
| Enseñar | `plt.show()` o `fig` en la última línea | |
| Guardar | `fig.savefig("nombre.png", dpi=150)` | El formato sale de la extensión |

## Textos

| Qué | Orden |
|---|---|
| Título | `ax.set_title("...")` |
| Nombre del eje horizontal | `ax.set_xlabel("...")` |
| Nombre del eje vertical | `ax.set_ylabel("...")` |
| Texto suelto | `ax.text(x, y, "...", va="center")` |
| Etiqueta junto a un punto | `ax.annotate("...", (x, y), xytext=(0, 10), textcoords="offset points")` |

## Números y marcas de los ejes

| Qué | Orden | Notas |
|---|---|---|
| Cambiar los números por nombre | `ax.set_xticks(posiciones, labels=etiquetas)` | Meses con su nombre |
| Formateador | `ax.yaxis.set_major_formatter(FuncFormatter(lambda valor, pos: ...))` | Cada número se convierte en texto |
| Tamaño de la letra | `ax.tick_params(axis="both", labelsize=9)` | |
| Límites | `ax.set_xlim(0, 330000)`, `ax.set_ylim(0, 550000)` | Las barras empiezan en cero |

## Aspecto

| Qué | Orden |
|---|---|
| Quitar bordes | `ax.spines[["top", "right"]].set_visible(False)` |
| Cuadrícula | `ax.grid(axis="y", color="#e7e7e7")` |
| Leyenda | `ax.legend(frameon=False)` |

## Tipos de gráfico

| Pregunta | Orden | Cuidado |
|---|---|---|
| Evolución | `ax.plot(x, y)` | La línea sí puede empezar arriba, si el eje lo dice |
| Comparación | `ax.barh(etiquetas, valores)` | Empieza en cero; `ax.bar_label(barras)` pone el valor |
| Reparto | `ax.pie(valores, labels=..., autopct="%1.0f %%")` | Solo con dos o tres partes muy distintas |
| Relación | `ax.scatter(x, y)` | |
| Composición | `ax.bar(..., bottom=...)` | Solo la parte de abajo se lee bien |
| Segunda escala | `ax2 = ax.twinx()` | Engaña: usa dos gráficos apilados |