# Backends e integración con entornos

`backends_entornos.ipynb`: guardar la figura, comprobar qué backend está activo y los
modos de Jupyter. Al ejecutarlo se generan figuras en `salidas/`, en la raíz del
repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-introduccion-instalacion/04-backends-entornos/backends_entornos.ipynb > /dev/null
```
