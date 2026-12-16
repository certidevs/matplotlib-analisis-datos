# Gráficos que engañan

`graficos_enganan.ipynb`: el eje recortado, los dos ejes verticales y los
periodos que no son iguales, con las ventas de Brújula antes y después de
corregir cada engaño. Al ejecutarlo genera tres figuras en `salidas/`, en la
raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout graficos_enganan.ipynb > /dev/null
```