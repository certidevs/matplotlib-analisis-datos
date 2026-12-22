# Prácticas del módulo 7: datos, exportación e informe

Tres prácticas nuevas con las ventas de Brújula, para resolver con lo enseñado
en el módulo. El enunciado está al principio de cada fichero y las comprobaciones,
al final: fallan hasta que la función está bien.

| Práctica | Qué se practica |
|---|---|
| `practica_1.py` | Exportar la figura en PNG, SVG y PDF |
| `practica_2.py` | La tabla de pandas que alimenta un gráfico |
| `practica_3.py` | La figura en base64 dentro de un informe HTML |

Además, [`plantillas/generador_informe.py`](../plantillas/generador_informe.py) es
una pieza lista para llevarse a un proyecto propio: genera las figuras de un
informe con reintento y registro, y lleva sus pruebas en
[`plantillas/pruebas/`](../plantillas/pruebas/).

Rellena el código donde pone `raise NotImplementedError` y ejecuta, desde la
carpeta del repositorio:

```bash
uv run python 07-integraciones-produccion/practicas/practica_1.py
```

Cuando termines, compara con la solución en `soluciones/`:

```bash
uv run python 07-integraciones-produccion/practicas/soluciones/practica_1_resuelta.py
```