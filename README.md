# matplotlib-analisis-datos

Código, datos y prácticas del curso **Matplotlib** de [CertiDevs](https://certidevs.com/itinerarios/data-analytics/),
uno de los repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con las ventas de Brújula, y varios extras para
practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

Ningún ejemplo llama a un modelo de lenguaje ni gasta saldo: todo se dibuja con
los datos del repositorio.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Introducción y entorno | 4 | [`01-introduccion-instalacion`](01-introduccion-instalacion/) |
| 2. Gráficos básicos | 6 | [`02-graficos-basicos`](02-graficos-basicos/) |
| 3. Personalización de gráficos | 7 | [`03-personalizacion`](03-personalizacion/) |
| 4. Subplots y layouts | 3 | [`04-subplots-layouts`](04-subplots-layouts/) |
| 5. Gráficos avanzados | 4 | [`05-graficos-avanzados`](05-graficos-avanzados/) |
| 6. Estilos y animaciones | 4 | [`06-estilos-animaciones`](06-estilos-animaciones/) |
| 7. Integraciones y producción | 5 | [`07-integraciones-produccion`](07-integraciones-produccion/) |

### Módulo 1. Introducción y entorno

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Introducción e instalación de Matplotlib | [`01-introduccion`](01-introduccion-instalacion/01-introduccion/) | `introduccion.ipynb` |
| Conceptos básicos de Matplotlib | [`02-conceptos-basicos`](01-introduccion-instalacion/02-conceptos-basicos/) | `conceptos_basicos.ipynb` |
| Primer gráfico con pyplot | [`03-primer-grafico-pyplot`](01-introduccion-instalacion/03-primer-grafico-pyplot/) | `primer_grafico_pyplot.ipynb` |
| Backends e integración con entornos | [`04-backends-entornos`](01-introduccion-instalacion/04-backends-entornos/) | `backends_entornos.ipynb` |

### Módulo 2. Gráficos básicos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Gráficos de líneas con Matplotlib | [`01-graficos-lineas`](02-graficos-basicos/01-graficos-lineas/) | `graficos_lineas.ipynb` |
| Gráficos de dispersión (scatter) | [`02-graficos-dispersion`](02-graficos-basicos/02-graficos-dispersion/) | `graficos_dispersion.ipynb` |
| Gráficos de barras en Matplotlib | [`03-graficos-barras`](02-graficos-basicos/03-graficos-barras/) | `graficos_barras.ipynb` |
| Histogramas con Matplotlib | [`04-histogramas`](02-graficos-basicos/04-histogramas/) | `histogramas.ipynb` |
| Gráficos de pastel, stem y áreas | [`05-graficos-pastel-stem`](02-graficos-basicos/05-graficos-pastel-stem/) | `graficos_pastel_stem.ipynb` |
| Gráficos que engañan | [`06-graficos-que-enganan`](02-graficos-basicos/06-graficos-que-enganan/) | `graficos_que_enganan.ipynb` |

### Módulo 3. Personalización de gráficos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Títulos, etiquetas y leyenda | [`01-titulos-etiquetas-leyenda`](03-personalizacion/01-titulos-etiquetas-leyenda/) | `titulos_etiquetas_leyenda.ipynb` |
| Colores, marcadores y estilos de línea | [`02-colores-marcadores-estilos-linea`](03-personalizacion/02-colores-marcadores-estilos-linea/) | `colores_marcadores_estilos.ipynb` |
| Ejes y ajustes de ejes | [`03-ejes-axis`](03-personalizacion/03-ejes-axis/) | `ejes_axis.ipynb` |
| Cuadrícula, anotaciones y ejes gemelos | [`04-grillas-anotaciones`](03-personalizacion/04-grillas-anotaciones/) | `grillas_anotaciones.ipynb` |
| Tamaño de figura, DPI y aspect ratio | [`05-tamano-figura-dpi`](03-personalizacion/05-tamano-figura-dpi/) | `tamano_figura_dpi.ipynb` |
| Temas predefinidos, colores y estilos | [`06-temas-colores-estilos`](03-personalizacion/06-temas-colores-estilos/) | `temas_colores_estilos.ipynb` |
| Subplots y grillas | [`07-subplots-grillas`](03-personalizacion/07-subplots-grillas/) | `subplots_grillas.ipynb` |

### Módulo 4. Subplots y layouts

| Lección | Carpeta | Qué lleva |
|---|---|---|
| GridSpec: distribuciones avanzadas | [`01-gridspec`](04-subplots-layouts/01-gridspec/) | `gridspec.ipynb` |
| constrained_layout y tight_layout | [`02-constrained-tight-layout`](04-subplots-layouts/02-constrained-tight-layout/) | `constrained_tight_layout.ipynb` |
| Subfiguras y ejes insertados | [`03-subfigures-insets`](04-subplots-layouts/03-subfigures-insets/) | `subfigures_insets.ipynb` |

### Módulo 5. Gráficos avanzados

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Gráficos 3D con Matplotlib | [`01-graficos-3d`](05-graficos-avanzados/01-graficos-3d/) | `graficos_3d.ipynb` |
| Contour, imshow y mapas de calor | [`02-contour-imshow`](05-graficos-avanzados/02-contour-imshow/) | `contour_imshow.ipynb` |
| Gráficos polares en Matplotlib | [`03-graficos-polares`](05-graficos-avanzados/03-graficos-polares/) | `graficos_polares.ipynb` |
| Boxplots, violines y barras de error | [`04-box-violin-errorbar`](05-graficos-avanzados/04-box-violin-errorbar/) | `box_violin_errorbar.ipynb` |

### Módulo 6. Estilos y animaciones

| Lección | Carpeta | Qué lleva |
|---|---|---|
| rcParams y estilos personalizados | [`01-rcparams-estilos-personalizados`](06-estilos-animaciones/01-rcparams-estilos-personalizados/) | `rcparams_estilos.ipynb` |
| Colormaps en Matplotlib | [`02-colormaps`](06-estilos-animaciones/02-colormaps/) | `colormaps.ipynb` |
| Animaciones con Matplotlib | [`03-animaciones`](06-estilos-animaciones/03-animaciones/) | `animaciones.ipynb` |
| Widgets e interactividad en Matplotlib | [`04-widgets-interactividad`](06-estilos-animaciones/04-widgets-interactividad/) | `widgets_interactividad.ipynb` |

### Módulo 7. Integraciones y producción

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Integración de Matplotlib con NumPy | [`01-numpy`](07-integraciones-produccion/01-numpy/) | `numpy.ipynb` |
| Integración de Matplotlib con Pandas | [`02-pandas`](07-integraciones-produccion/02-pandas/) | `pandas.ipynb` |
| Integración de Matplotlib con Seaborn | [`03-seaborn`](07-integraciones-produccion/03-seaborn/) | `seaborn.ipynb` |
| Guardar figuras con Matplotlib | [`04-guardar-figuras`](07-integraciones-produccion/04-guardar-figuras/) | `guardar_figuras.ipynb` |
| Matplotlib en Jupyter, Streamlit y con LaTeX | [`05-jupyter-streamlit-latex`](07-integraciones-produccion/05-jupyter-streamlit-latex/) | `integraciones.ipynb`, `app_streamlit.py` y `latex_externo.py` |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Extras para practicar

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección y de sus retos, con el enunciado al principio y las
comprobaciones al final que fallan hasta que las resuelves. Su solución está en
`soluciones/`. Cada módulo lleva además su `chuleta.md` con las órdenes en
tabla.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Introducción y entorno | [`practicas/`](01-introduccion-instalacion/practicas/) | [`chuleta.md`](01-introduccion-instalacion/chuleta.md) de figura, pyplot y backends |
| 2. Gráficos básicos | [`practicas/`](02-graficos-basicos/practicas/) | [`chuleta.md`](02-graficos-basicos/chuleta.md) de gráficos y de gráficos que engañan |
| 3. Personalización de gráficos | [`practicas/`](03-personalizacion/practicas/) | [`chuleta.md`](03-personalizacion/chuleta.md) y [`plantillas/revisar_figura.py`](03-personalizacion/plantillas/revisar_figura.py) con sus pruebas |
| 4. Subplots y layouts | [`practicas/`](04-subplots-layouts/practicas/) | [`chuleta.md`](04-subplots-layouts/chuleta.md) de rejillas y espaciado |
| 5. Gráficos avanzados | [`practicas/`](05-graficos-avanzados/practicas/) | [`chuleta.md`](05-graficos-avanzados/chuleta.md) de 3D, polares y cajas |
| 6. Estilos y animaciones | [`practicas/`](06-estilos-animaciones/practicas/) | [`chuleta.md`](06-estilos-animaciones/chuleta.md) de estilos, colormaps y widgets |
| 7. Integraciones y producción | [`practicas/`](07-integraciones-produccion/practicas/) | [`chuleta.md`](07-integraciones-produccion/chuleta.md) y [`plantillas/generador_informe.py`](07-integraciones-produccion/plantillas/generador_informe.py) con sus pruebas |

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 02-graficos-basicos/01-graficos-lineas/graficos_lineas.ipynb > /dev/null
```

Y las prácticas, desde la carpeta del repositorio:

```bash
uv run python 02-graficos-basicos/practicas/soluciones/practica_1_resuelta.py
```

Cuatro detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Los cuadernos guardan sus figuras en
  `salidas/`, en la raíz del repositorio. Esos ficheros no están en el
  repositorio: `.gitignore` los deja fuera.
- **Lo que necesita algo instalado aparte.** La aplicación de Streamlit y la
  figura con LaTeX externo del módulo 7 se ejecutan con `streamlit run` y con
  una distribución de LaTeX. El flujo de comprobación solo mira que
  compilan.
- **El MP4 de las animaciones.** El cuaderno del módulo 6 guarda un GIF con
  Pillow y un MP4 con FFmpeg. Si no tienes FFmpeg, comenta esa celda.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos, ejecuta todos los cuadernos y todos los
scripts del repositorio, pasa las pruebas de las plantillas y comprueba que las
figuras se generaron. Las prácticas, que se rellenan a mano, solo se mira que
compilan; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.