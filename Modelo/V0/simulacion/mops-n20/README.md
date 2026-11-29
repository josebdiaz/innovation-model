# Simulación MOPS n = 20 (pivote PayJoy, 29/11/2026)

Datos sintéticos para probar el Modelo CLAVE con la estructura del área de Operaciones (MOPS) de PayJoy Colombia. No son respuestas reales.

- `respuestas-sinteticas.csv`: 20 casos (M001–M020) con un fallo del control Q0. Se generan con `../simular_pulso_mops.py`.
- `salida-puntuar-clave.json`: salida de `06-puntuacion/puntuar_clave.py` con los grupos de reporte de `modelo-clave.json › reporte`.
- `prueba-umbrales.json`: probabilidad de que cada grupo llegue a 5 respuestas válidas según la tasa de respuesta (20 000 réplicas).

| Grupo de reporte | n | 70 % | 80 % | 90 % | 100 % |
|---|---|---|---|---|---|
| D1 · Merchant Ops | 13 | 1,00 | 1,00 | 1,00 | 1,00 |
| D1 · Soporte | 6 | 0,42 | 0,66 | 0,89 | 1,00 |
| D2 · Liderazgo | 5 | 0,17 | 0,34 | 0,59 | 1,00 |
| D2 · Operación | 15 | 1,00 | 1,00 | 1,00 | 1,00 |

**Lectura:** el contraste Liderazgo vs. Operación solo se publica si responden los 5 líderes, y Soporte necesita 5 de 6. El seguimiento de participación se hace por grupo, no solo en total.
