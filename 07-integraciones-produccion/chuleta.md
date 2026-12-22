# Chuleta: datos, exportación e integraciones

Las órdenes de NumPy, pandas, Seaborn, guardado e integraciones del módulo 7.

## NumPy

| Qué | Orden | Notas |
|---|---|---|
| Array desde la tabla | `valores = df["importe"].to_numpy()` | Solo los valores, sin el índice de la tabla |
| Rejilla para una superficie | `X, Y = np.meshgrid(x, y)` | |
| Bins del histograma | `np.arange(minimo, maximo + paso, paso)` | Los bordes, no el número de bins |
| Redondear al mostrar | `f"{valor:,.0f}"` | El formato va en el texto, no en los datos |

## Pandas

| Qué | Orden | Notas |
|---|---|---|
| Serie con su gráfico | `serie.plot(kind="line")` | Devuelve los ejes: personalízalos después |
| Una línea por columna | `df.plot(x="mes", y=["a", "b"])` | Una leyenda por columna |
| Una barra por fila | `df.plot.bar(x="categoria")` | |
| Apilado | `df.plot.bar(x="categoria", stacked=True)` | |
| El mismo gráfico a mano | `ax.plot(df["mes"], df["importe"])` | Más control y menos magia |
| Orden de un `barh` | `serie.sort_values()` | El primero queda abajo |

## Seaborn

| Qué | Orden | Notas |
|---|---|---|
| Estilo | `sns.set_theme(style="whitegrid")` | Activa también el estilo de Matplotlib |
| Distribución | `sns.histplot(datos, kde=True)` | |
| Comparación | `sns.boxplot(data=df, x="canal", y="importe")` | |
| Relación | `sns.scatterplot(data=df, x="a", y="b", hue="canal")` | |
| Mapa de calor | `sns.heatmap(tabla, annot=True, fmt=".0f")` | |
| Volver a Matplotlib | `ax = plt.gca()` después de cada llamada | Seaborn devuelve los ejes que pintó |

## Guardar figuras

| Qué | Orden | Notas |
|---|---|---|
| Guardar | `fig.savefig("figura.png", dpi=300, bbox_inches="tight")` | El formato sale de la extensión |
| Sin borde blanco | `bbox_inches="tight"`, `pad_inches=0.1` | |
| Fondo transparente | `fig.savefig("figura.png", transparent=True)` | |
| Varios formatos | Un `savefig` por extensión | PNG para la web, SVG para editar, PDF para imprimir |
| PDF multipágina | `with matplotlib.backends.backend_pdf.PdfPages("lamina.pdf") as pdf:` y `pdf.savefig(fig)` | Una página por figura |
| Cerrar | `plt.close(fig)` | Si no, la memoria se queda con todas |

## Jupyter, Streamlit, LaTeX e HTML

| Qué | Orden | Notas |
|---|---|---|
| Modo del cuaderno | `%matplotlib inline` | Es el que trae Jupyter |
| Resolución en el cuaderno | `mpl.rcParams["figure.dpi"] = 120` | |
| Fórmula | `ax.set_title(r"$f(x) = e^{-x^2}$")` | Mathtext, sin instalar nada |
| LaTeX de verdad | `mpl.rcParams["text.usetex"] = True` | Necesita una distribución de LaTeX |
| Escalas | `ax.loglog(x, y)` | Y `ax.set_xscale("log")` |
| Figura en un HTML | `base64.b64encode(buffer.getvalue()).decode()` con `savefig(buf, format="png")` | No deja ficheros sueltos |
| En Streamlit | `st.pyplot(fig)` y `plt.close(fig)` | La app se ejecuta con `streamlit run app.py` |