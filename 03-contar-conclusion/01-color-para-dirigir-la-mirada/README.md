# Color para dirigir la mirada

`colores.ipynb`: la variación acumulada por categoría con Electrónica en azul
y el resto en gris, la paleta secuencial `viridis` para cantidades, la
divergente `RdBu` para desviaciones y las tres versiones de legibilidad
(daltonismo y blanco y negro). Al ejecutarlo genera dos figuras en `salidas/`,
en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout colores.ipynb > /dev/null
```