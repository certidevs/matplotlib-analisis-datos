"""La figura con LaTeX externo de la lección.

Necesita una distribución de LaTeX instalada en el equipo, así que el flujo
de comprobación solo comprueba que compila. El cuaderno de la carpeta usa
mathtext, que no necesita nada instalado.
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

# Requiere LaTeX instalado: sudo apt install texlive-full (Linux)
# o MiKTeX/TeX Live en Windows
matplotlib.rcParams.update({
    'text.usetex': True,           # usar LaTeX externo
    'font.family': 'serif',
    'font.serif': ['Computer Modern Roman'],
    'text.latex.preamble': r'\usepackage{amsmath}'
})

x = np.linspace(0, 2 * np.pi, 200)

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(x, np.sin(x), 'b', linewidth=2,
        label=r'$\sin\left(x\right)$')
ax.set_title(r'Función trigonométrica $\sin(x)$', fontsize=14)
ax.set_xlabel(r'$x \in [0, 2\pi]$', fontsize=12)
ax.set_ylabel(r'$f(x)$', fontsize=12)
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Restaurar configuración
matplotlib.rcParams.update({'text.usetex': False, 'font.family': 'DejaVu Sans'})
