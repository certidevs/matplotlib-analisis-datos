# Evolución en el tiempo

`series_tiempo.ipynb`: las ventas diarias de Brújula como serie temporal,
media móvil de 28 días para quitar el ruido, los dos veranos señalados con
`axvspan` y dos categorías con temporadas opuestas. Al ejecutarlo genera dos
figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout series_tiempo.ipynb > /dev/null
```