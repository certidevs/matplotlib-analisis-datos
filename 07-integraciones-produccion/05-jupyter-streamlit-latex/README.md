# Matplotlib en Jupyter, Streamlit y con LaTeX

`integraciones.ipynb`: el modo inline de Jupyter, las fórmulas con mathtext, la figura
en base64 dentro de un HTML y la escala log-log con fórmulas. Además, `app_streamlit.py`
es la aplicación de Streamlit de la lección y `latex_externo.py` necesita una
distribución de LaTeX instalada: esos dos ficheros solo se comprueban de que compilan.
Al ejecutarlo se generan figuras en `salidas/`, en la raíz del repositorio.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 07-integraciones-produccion/05-jupyter-streamlit-latex/integraciones.ipynb > /dev/null
```
