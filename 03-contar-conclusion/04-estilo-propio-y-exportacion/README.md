# Estilo propio y exportación

`estilo_exportar.ipynb`: el archivo de estilo de Brújula aplicado con
`plt.style.use`, la sala y el papel con `plt.rc_context`, la exportación en
PNG, SVG y PDF y un gráfico por categoría con una función. Al ejecutarlo
genera en `salidas/` los tres formatos del gráfico general y los seis PNG por
categoría.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout estilo_exportar.ipynb > /dev/null
```