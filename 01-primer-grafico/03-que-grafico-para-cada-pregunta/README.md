# Qué gráfico para cada pregunta

`elegir_grafico.ipynb`: las cinco formas de pregunta (evolución, comparación,
reparto, relación y composición) con las ventas de 2025: línea, barras,
sectores, puntos y barras apiladas, y cuándo basta una cifra. Al ejecutarlo
genera una figura en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout elegir_grafico.ipynb > /dev/null
```