# Relaciones y mapas de calor

`relaciones_calor.ipynb`: precio frente a unidades con el tamaño del punto
según el importe, y el mapa de calor categoría x mes normalizado por fila con
cada valor escrito. Al ejecutarlo genera dos figuras en `salidas/`, en la raíz
del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout relaciones_calor.ipynb > /dev/null
```