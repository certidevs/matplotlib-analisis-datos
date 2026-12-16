# Comparar con barras

`comparar_barras.ipynb`: importe y margen por categoría, barras ordenadas con
la categoría destacada, barras apiladas de coste y margen, diferencias por
ciudad con valores negativos y los 36 productos resumidos en siete barras y
una de resto. Al ejecutarlo genera dos figuras en `salidas/`, en la raíz del
repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout comparar_barras.ipynb > /dev/null
```