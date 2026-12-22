# Chuleta: los gráficos de cada pregunta

Las órdenes de líneas, barras, histogramas, dispersión, sectores y tallos del
módulo 2.

## Elegir el gráfico

| Pregunta | Orden | Cuidado |
|---|---|---|
| Evolución en el tiempo | `ax.plot(x, y)` | Ordena las fechas antes de trazar |
| Comparación | `ax.bar(etiquetas, valores)` | Empieza en cero; `barh` para etiquetas largas |
| Relación entre dos números | `ax.scatter(x, y)` | El tamaño también puede llevar un dato: `s=` |
| Reparto de un total | `ax.pie(valores, labels=..., autopct="%1.0f %%")` | Solo con dos o tres partes muy distintas |
| Cuántos caen en cada tramo | `ax.hist(valores, bins=20)` | El número de bins cambia la forma que se ve |
| Valores sueltos en posiciones concretas | `ax.stem(x, y)` | Poca gente lo conoce: explícalo |
| Composición apilada | `ax.bar(x, y, bottom=acumulado)` | Solo la parte de abajo se lee bien |

## Líneas y bandas

| Qué | Orden | Notas |
|---|---|---|
| Estilo corto | `ax.plot(x, y, "o--", color="coral")` | Marcador, línea y color en una cadena |
| Media móvil | `serie.rolling(7).mean()` | Suaviza el ruido del día |
| Banda de confianza | `ax.fill_between(x, bajo, alto, alpha=0.2)` | Entre dos columnas de la tabla |
| Etiqueta para la leyenda | `ax.plot(x, y, label="2025")` y `ax.legend()` | |

## Barras e histogramas

| Qué | Orden | Notas |
|---|---|---|
| El valor al lado de la barra | `ax.bar_label(barras)` | |
| Barras agrupadas | `ax.bar(x, alto, width=0.4)` junto a `x + 0.4` | Y una leyenda por grupo |
| Barras apiladas | `ax.bar(x, parte2, bottom=parte1)` | |
| Ordenar y resaltar | `orden = valores.sort_values()` y un color por barra | La respuesta queda arriba o al final |
| Bins a mano | `ax.hist(valores, bins=np.arange(minimo, maximo, 25))` | Los bordes los pones tú |
| Dos distribuciones, una al lado de otra | `ax.hist([a, b], bins=20, label=["a", "b"])` | Las dos en una lista |
| Dos distribuciones superpuestas | `ax.hist(a, bins=cortes, alpha=0.6)` y otra igual con `b` | Con los mismos `cortes` en las dos |
| La cola a la vista | `ax.set_xlim(0, 300)` | Recorta el eje, y se avisa de que está recortado |

## Dispersión y sectores

| Qué | Orden | Notas |
|---|---|---|
| Tamaño por un dato | `ax.scatter(x, y, s=unidades * 3)` | El área, no el radio |
| Nombre junto al punto | `for xi, yi, nombre in zip(x, y, etiquetas): ax.annotate(nombre, (xi, yi))` | |
| Color por un dato | `ax.scatter(x, y, c=valores, cmap="viridis")` | Y `fig.colorbar()` para la escala |
| Sectores con el más grande separado | `ax.pie(valores, explode=[0, 0.1, 0])` | |

## Antes de enseñar un gráfico

- Las barras y los sectores empiezan en cero. Una línea sí puede empezar arriba, si el eje lo dice.
- Los periodos comparados tienen que durar lo mismo.
- Dos ejes verticales cuentan dos historias: mejor dos gráficos apilados.