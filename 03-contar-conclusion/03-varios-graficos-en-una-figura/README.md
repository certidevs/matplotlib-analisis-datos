# Varios gráficos en una figura

`varios_graficos.ipynb`: seis categorías en una cuadrícula 2x3, con escala
vertical compartida, 2024 en gris y 2025 en azul, leyenda única y título para
la figura. Al ejecutarlo genera una figura en `salidas/`, en la raíz del
repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout varios_graficos.ipynb > /dev/null
```