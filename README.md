# matplotlib-analisis-datos

Código, datos y prácticas del curso **Matplotlib para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con las ventas de Brújula, y varios extras
para practicar. **No sustituye al curso**: las explicaciones, las capturas y
los retos evaluables están en el campus.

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
| 1. El primer gráfico | 4 | [`01-primer-grafico`](01-primer-grafico/) |
| 2. Los gráficos del analista | 4 | [`02-graficos-analista`](02-graficos-analista/) |
| 3. Contar una conclusión | 4 | [`03-contar-conclusion`](03-contar-conclusion/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el cuaderno de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 1. El primer gráfico

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Un gráfico que se entiende solo | `01-un-grafico-que-se-entiende-solo` | `ventas_mensuales.ipynb` |
| Figura, ejes y sus partes | `02-figura-y-ejes` | `figura_ejes.ipynb` |
| Qué gráfico para cada pregunta | `03-que-grafico-para-cada-pregunta` | `elegir_grafico.ipynb` |
| Gráficos que engañan | `04-graficos-que-enganan` | `graficos_enganan.ipynb` |

### Módulo 2. Los gráficos del analista

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Evolución en el tiempo | `01-evolucion-en-el-tiempo` | `series_tiempo.ipynb` |
| Comparar con barras | `02-comparar-con-barras` | `comparar_barras.ipynb` |
| Cómo se reparten los datos | `03-como-se-reparten-los-datos` | `distribuciones.ipynb` |
| Relaciones y mapas de calor | `04-relaciones-y-mapas-de-calor` | `relaciones_calor.ipynb` |

### Módulo 3. Contar una conclusión

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Color para dirigir la mirada | `01-color-para-dirigir-la-mirada` | `colores.ipynb` |
| Escribir sobre el gráfico | `02-escribir-sobre-el-grafico` | `anotaciones.ipynb` |
| Varios gráficos en una figura | `03-varios-graficos-en-una-figura` | `varios_graficos.ipynb` |
| Estilo propio y exportación | `04-estilo-propio-y-exportacion` | `estilo_exportar.ipynb` |

Cada módulo termina con su carpeta `practicas/`: tres prácticas nuevas con
enunciado al principio y comprobaciones al final, y sus soluciones en
`soluciones/`. Los módulos 1 y 3 llevan además su `chuleta.md` con las órdenes
en tabla.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-primer-grafico/01-un-grafico-que-se-entiende-solo/ventas_mensuales.ipynb > /dev/null
```

Y las prácticas, desde su carpeta:

```bash
uv run python 01-primer-grafico/practicas/soluciones/practica_1_resuelta.py
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Los cuadernos guardan sus figuras en
  `salidas/`, en la raíz del repositorio; el cuaderno de estilo y exportación
  deja ahí también el SVG y el PDF. Esos ficheros no están en el repositorio:
  `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan un gráfico que engaña
  o un texto que pisa la línea. Aquí esos cuadernos se ejecutan enteros: el
  engaño se dibuja y se corrige en la celda siguiente.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos y ejecuta todos los cuadernos y todos los
scripts del repositorio, y comprueba que las figuras se generaron. Las
prácticas, que se rellenan a mano, solo se comprueban de que compilan; lo que
se ejecuta es su solución.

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