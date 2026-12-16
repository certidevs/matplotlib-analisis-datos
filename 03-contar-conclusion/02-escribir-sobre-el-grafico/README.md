# Escribir sobre el gráfico

`anotaciones.ipynb`: el texto que pisa la línea y su arreglo con `annotate`, la
referencia de la media con `axhline` y el gráfico terminado con título,
subtítulo y fuente. Al ejecutarlo genera una figura en `salidas/`, en la raíz
del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout anotaciones.ipynb > /dev/null
```