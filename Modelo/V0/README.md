---
title: "Modelo CLAVE — Versión 0"
version: "V0"
fecha: "2026-10-09"
estado: "Borrador para refinamiento"
cliente: "PayJoy Colombia — Merchant Operations (MOPS)"
equipo: "Grupo 4 — MGinn Icesi"
tareas_ancla: ["T-04", "T-05", "T-06"]
---

# Modelo CLAVE — V0

Megamodelo propio para diagnosticar el sistema y la cultura de innovación del área de Operaciones (Merchant Operations, MOPS) de PayJoy Colombia. Nació para Fundación Delirio y se adaptó el 29/11/2026 (D-009 a D-014).
**5 pilares × 3 factores × 3 indicadores = 45 ítems**, escala Likert forzada de 6 puntos.

Archivos de esta versión:

- `modelo-clave-v0.html`: deck animado de 25 láminas para la gerencia (flechas o deslizar para avanzar; tecla N para notas).
- `onepager-racional.html`: racional del modelo en una página.
- `ficha-tecnica.html`: descripción técnica y académica (constructo, puntuación, agregación, validación, ética, referencias).
- `plan-backend-dashboard.html`: plan de backend, consola interna y dashboard vivo.
- `auditoria-wcag.md`: auditoría de accesibilidad del deck.
- `paleta-clave.html`: paleta V0.9, roles, contraste WCAG 2.2, distinguibilidad bajo daltonismo y QA visual.
- `clave.wav`: golpe de clave usado por el deck.
- `elementos/`: cada elemento del modelo en un archivo aparte (metáfora, taxonomía, escala, ítems, perfil, puntuación con script, formulario, calidad, taller, dashboard, referencias y `modelo-clave.json`).
- `bateria-v0.csv`: batería en tabla, lista para montar en Google Forms (T-07).

---

## 1. Metáfora: la son clave 3-2

En la salsa, la clave es el patrón de cinco golpes que ordena a la orquesta. Si un músico se cruza, la orquesta se descuadra aunque cada uno toque bien. Cada golpe es un pilar.

| Compás | Lo que provoca | Pilares |
|---|---|---|
| Tensión (3 golpes) | Lo que impulsa: las condiciones | **C**onducción · **L**azos · **A**ctivos |
| Resolución (2 golpes) | Lo que resuelve: camino y resultado | **V**ía · **E**fecto |

- **Clave cruzada:** el Desfase (pilar más alto − pilar más bajo) supera 20 puntos. Retoma el hallazgo de Jakopec y Sušanj (2012): las organizaciones avanzan por la "línea de menor resistencia" (ideas y clima) y descuidan estrategia y proceso.
- **Coherencia con la cebolla de clase:** propósito (C) → personas y clima (L) → infraestructura y herramientas (A) → gobernanza del proceso (V) → resultados de valor (E).
- **Foto y video:** el diagnóstico es la foto; el dashboard será el video de la misma clave mes a mes.

**Guion de 90 segundos (junta):** "Operaciones no hace la venta: la hace posible. Y como en una orquesta de salsa, el resultado no depende del mejor solista sino de que todos entren en clave. La innovación funciona igual. Tiene cinco golpes: una Conducción que marca el rumbo, unos Lazos de confianza que permiten arriesgar, unos Activos que dan tiempo, dinero y tecnología, una Vía clara para que las ideas lleguen a la operación y a los comercios, y un Efecto que Ventas y los comercios sienten. Este diagnóstico escucha a toda el área, desde la gerencia hasta la operación en cada ciudad, y nos dice qué golpe se está cruzando."

---

## 2. Taxonomía y homologación

| Código | Factor | Qué mide | Homologado de |
|---|---|---|---|
| **C** | **CONDUCCIÓN** | Estrategia y liderazgo | |
| C1 | Propósito | Definición compartida de innovación y metas explícitas | Jakopec (S) · TLA Liderazgo: Visión, Propósito · Hutch: Tipos de innovación · McKinsey: Aspire, Choose · IBM: alineación de definiciones |
| C2 | Patrocinio | Tiempo y responsabilidad que asumen los líderes | Rao & Weintraub: Energizar · Hutch: Patrocinio ejecutivo, Propiedad · TLA: Champion |
| C3 | Comunicación | Flujo de información, incluida la postura frente a IA | TLA Comunicación · Hutch: Awareness · Rao: Involucrar |
| **L** | **LAZOS** | Clima, valores y confianza | |
| L1 | Seguridad | Seguridad psicológica y trato del error | Rao: Seguridad · Satell (HBR) · TLA: Permiso · Hutch: ideas que fallan |
| L2 | Colaboración | Trabajo entre áreas y con aliados externos | Rao: Colaboración · Rainforest: confianza, diversidad · Satell: brokers · Pentagrowth: Conectar |
| L3 | Reconocimiento | Incentivos y crecimiento por innovar | Jakopec (C): recompensas · Hutch: Reconocimiento · TLA: Incentivos alineados · Rao: Éxito individual |
| **A** | **ACTIVOS** | Recursos, capacidades y tecnología | |
| A1 | Talento | Formación en innovación, fluidez digital, alfabetización en IA | Rao: Personas · TLA: Capacidad · mandato Naranjo |
| A2 | Inversión | Tiempo y dinero protegidos para probar | TLA: Tiempo, Dinero · Rao: Proyectos · Hutch: Tiempo para participar |
| A3 | Tecnología | Licencias de IA, plataformas colaborativas, uso real | Rao: Sistemas · Pentagrowth: Instrumentar · mandato Naranjo |
| **V** | **VÍA** | Proceso que recorre una idea hasta la operación y el comercio | |
| V1 | Ideación | Canales, registro y fuentes de ideas | Jakopec (I, P) · Rao: Idear · Woods (HYPE Canvas) · McKinsey: Discover |
| V2 | Experimentación | Pruebas a pequeña escala y prototipos | Rao: Dar forma · TLA: Hipótesis comprobables · McKinsey: Evolve |
| V3 | Escalamiento | Criterios, decisión e implementación | Rao: Capturar · Hutch: Gobernanza · Jakopec (P): decisor · McKinsey: Accelerate, Scale |
| **E** | **EFECTO** | Valor que el área entrega a Ventas y a los comercios | |
| E1 | Cliente | Servicios y mejoras para los comercios y para Ventas (cliente interno) | Rao: Éxito externo · Jakopec (I) · rol de área de servicio |
| E2 | Sostenibilidad | Ventas facilitadas, eficiencia y capacidad operativa | Rao: Éxito empresa · Pentagrowth: Agregar |
| E3 | Medición | Indicadores de innovación y su revisión | IBM: métricas · Jakopec (S) · TLA: Medir el progreso |

El bloque *Valores* de Rao & Weintraub no se mide como pilar aparte: se observa a través de conductas en Lazos.

---

## 3. Escala ácida

| Respuesta | Etiqueta | Puntaje |
|:---:|---|:---:|
| 1 | Totalmente en desacuerdo | 0 |
| 2 | En desacuerdo | 20 |
| 3 | Ligeramente en desacuerdo | 40 |
| 4 | Ligeramente de acuerdo | 60 |
| 5 | De acuerdo | 80 |
| 6 | Totalmente de acuerdo | 100 |

- **Seis puntos, sin punto medio:** obliga a inclinarse hacia barrera o facilitador y conserva varianza para los cruces.
- **Sin "No sé":** "si nunca lo has visto, eso ya es una respuesta". Que una práctica sea invisible ya es un hallazgo.
- **Doble lectura:** puntaje 0–100 y % de evidencia (respuestas 5 y 6).

**Bandas de madurez (adaptadas de TLA):** Entrando 0–49 · Emergiendo 50–69 · Adaptando 70–84 · Transformando 85–100.

```
Ítem         = (respuesta − 1) × 20
Factor       = promedio de 3 ítems
Pilar        = promedio de 3 factores
Índice CLAVE = promedio simple de 5 pilares (20 % c/u)
Desfase      = pilar máx − pilar mín          → > 20 = clave cruzada
Brecha vertical   = Dirección − Operación     → > 15 = alerta
Brecha horizontal = área máx − área mín       → > 15 = silo
```

**Pesos iguales, argumentados:** (1) Jakopec y Sušanj asumen que todos los factores son igual de necesarios; (2) no hay datos previos para ponderar; (3) el desbalance se mide con el Desfase. Se recalibra tras la primera medición.

---

## 4. Variables matriciales

| Código | Pregunta | Opciones |
|---|---|---|
| D1 | ¿En qué frente del área de Operaciones trabajas? | Merchant Ops · Logística · Administración · Gerencia del área *(se reporta: Merchant Ops y Soporte = Logística + Administración, D-011)* |
| D2 | ¿Cuál es tu nivel de responsabilidad? | Gerencia del área · Líder de frente · Analista u operación *(se reporta: Liderazgo y Operación, sin cruces D1 × D2, D-014)* |
| D3 | ¿Cuánto tiempo llevas en PayJoy? | < 1 año · 1–3 · 3–5 · > 5 años |
| D4 | ¿Cuál es tu tipo de vinculación? | Contrato directo con PayJoy · Contrato temporal |

Anonimato: ningún cruce con menos de 5 respuestas por celda. Fuente de verdad: `elementos/05-perfil/variables-perfil.csv`.

---

## 5. Batería

Ver `bateria-v0.csv`: 45 ítems + control de atención Q0 + abierta opcional Q1 (Q2 se eliminó en el pivote). Incluye 7 ítems contemporáneos (5 IA, 2 digital).

---

## 6. Pendientes para V1

- Contar la clave como el ritmo de la operación en todas las piezas (D-012).
- Incorporar el diseño que entregará el equipo.
- Confirmar D1 y D4 con el organigrama de Rippling (T-03).
- Piloto cognitivo con 3 a 5 personas de MOPS, al menos una de Soporte.
- Validar alfa de Cronbach ≥ 0,70 por pilar tras la recolección.
