# Cómo se reparten los datos

`distribuciones.ipynb`: el importe por pedido como histograma recortado con la
media y la mediana marcadas, el efecto del número de tramos y la comparación
de los tres canales con cajas. Al ejecutarlo genera dos figuras en `salidas/`,
en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout distribuciones.ipynb > /dev/null
```