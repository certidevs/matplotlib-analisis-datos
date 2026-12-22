"""La aplicación de Streamlit de la lección.

No se ejecuta en el flujo de comprobación porque abre un servidor. Para
verla:

    uv pip install streamlit
    uv run streamlit run app_streamlit.py
"""

# Instalar: uv pip install streamlit

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.title('Dashboard interactivo con Matplotlib y Streamlit')

# Controles en el sidebar
st.sidebar.header('Parámetros')
amplitud = st.sidebar.slider('Amplitud', 0.5, 3.0, 1.0, step=0.1)
frecuencia = st.sidebar.slider('Frecuencia', 0.5, 5.0, 1.0, step=0.1)
estilo = st.sidebar.selectbox('Estilo', ['default', 'ggplot', 'seaborn-v0_8', 'dark_background'])

# Generar la figura
x = np.linspace(0, 2 * np.pi, 300)
y = amplitud * np.sin(frecuencia * x)

with plt.style.context(estilo):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(x, y, linewidth=2)
    ax.set_title(f'A={amplitud:.1f} · sin({frecuencia:.1f}·x)', fontsize=14)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.grid(True, alpha=0.3)

# Mostrar en Streamlit
st.pyplot(fig)
plt.close(fig)

# Métricas adicionales
col1, col2, col3 = st.columns(3)
col1.metric('Amplitud', f'{amplitud:.1f}')
col2.metric('Frecuencia', f'{frecuencia:.1f}')
col3.metric('Período', f'{2*np.pi/frecuencia:.2f} rad')
