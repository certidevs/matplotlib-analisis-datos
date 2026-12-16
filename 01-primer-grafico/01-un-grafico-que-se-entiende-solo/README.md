# Un gráfico que se entiende solo

`ventas_mensuales.ipynb`: el gráfico de las ventas mensuales de 2025 frente a
2024, construido paso a paso: tabla mensual, dos líneas por año, eje en miles
de euros, título con la conclusión y julio señalado. Al ejecutarlo genera dos
figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout ventas_mensuales.ipynb > /dev/null
```