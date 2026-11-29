---
title: "Documento Ancla: Hoja de Ruta, Tareas y Seguimiento de Entregables"
modulo: "Haciéndolo Posible (2026-2)"
programa: "Maestría en Gestión de la Innovación (MGinn) / Especialización (EGinn)"
institucion: "Universidad Icesi — iNNLab"
profesor: "Andrés Felipe Naranjo Cadena ('Orange')"
empresa_cliente: "PayJoy Colombia — equipo de Merchant Operations (MOPS)"
empresa_cliente_anterior: "Fundación Delirio (sin respuesta por agenda; ver D-009)"
interlocutor_cliente: "Gerente de Merchant Operations de PayJoy Colombia"
equipo_consultor: "Grupo 4"
integrantes:
  - "Jose Bolaños (Maestría)"
  - "Katherine Castro (Maestría)"
  - "Maria del Mar Espinel (Maestría)"
  - "Paola Giraldo (Maestría)"
  - "Jorge Mario Murillo (Especialización)"
documento_tipo: "Documento Ancla y Control de Tareas (Single Source of Truth)"
ultima_actualizacion: "2026-11-29"
---

# Documento Ancla: Tareas, Entregables y Control de Avance
### Módulo "Haciéndolo Posible" — Universidad Icesi
**Caso de Aplicación Real:** PayJoy Colombia · Merchant Operations (desde el 29/11; antes Fundación Delirio, ver [D-009](decisiones.md))  
**Sesión de Referencia:** [YouTube Live — Sesión 1 Intro (v-j7xeznE00)](https://www.youtube.com/live/v-j7xeznE00)  

---

## 1. Propósito de este Documento Ancla

Este documento actúa como el **eje rector y bitácora de control central** para el Grupo 4 durante todo el desarrollo del módulo *Haciéndolo Posible*. Cualquier consulta, desarrollo de prompts en Claude, sesión de trabajo o interacción con el cliente debe remitirse a las definiciones, tareas y criterios de calidad establecidos aquí por el profesor Andrés Felipe Naranjo Cadena (*Orange*).

---

## 2. Mapa de Fases y Roadmap del Proyecto

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 ROADMAP DEL PROYECTO                                   │
└────────────────────────────────────────────────────────────────────────────────────────┘
  FASE 1 (Semana 1)     FASE 2 (Semana 2)     FASE 3 (Semana 3)     FASE 4 (Semana 4)     FASE 5 (Semana 5)
 ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐
 │ • Contacto con  │   │ • Envío correo  │   │ • Procesamiento │   │ • Taller Micro- │   │ • Reporte final │
 │   cliente       │   │   expectativa   │   │   de datos      │   │   intervención  │   │   interactivo   │
 │ • Correo previo │   │ • Aplicación de │   │ • Análisis      │   │ • Medición post │   │ • Portafolio y  │
 │ • Construcción  │──>│   encuesta en   │──>│   matricial     │──>│ • Prototipo de  │──>│   cotizador     │
 │   Megamodelo    │   │   cliente       │   │ • Detección de  │   │   Dashboard     │   │ • Pitch de      │
 │ • Formulario    │   │ • Cierre de     │   │   brechas y     │   │ • Plan de       │   │   Consultoría   │
 │   Digital       │   │   muestra       │   │   quick wins    │   │   mejora        │   │   (Venta)       │
 └─────────────────┘   └─────────────────┘   └─────────────────┘   └─────────────────┘   └─────────────────┘
```

---

## 3. Matriz Maestra de Tareas Vertidas en Clase

| ID | Tarea / Compromiso | Indicación Específica del Profesor (Timestamp) | Responsable(s) | Criterio de Aceptación / Entregable | Estado |
|:---:|---|---|:---:|---|:---:|
| **T-01** | **Contacto con la líder del cliente** | Enviar carta formal firmada por el profesor y validar disposición de la empresa `[121:37 - 123:08]`. | Jose Bolaños / Grupo 4 | Disposición confirmada por la gerente de Merchant Ops de PayJoy y entrevista de contexto grabada (`Contexto/`, local). | **Completado** · Delirio 02-Oct sin respuesta posterior; PayJoy MOPS confirmado 29-Nov (D-009) |
| **T-02** | **Envío de Correo de Expectativa Previo (Líder a Empleados)** | El líder de la empresa debe enviar un correo a todo el personal/área *antes* de que llegue el formulario para evitar que sea tratado como spam o llegue en frío `[121:45 - 123:08]`. | Jose Bolaños (Paola Giraldo de respaldo) | Comunicado redactado para PayJoy y enviado por la gerente de MOPS a su equipo anunciando el diagnóstico. | **Pendiente** · reescribir los correos de `Modelo/V0/elementos/07-formulario/` para PayJoy |
| **T-03** | **Obtención de Estructura Demográfica (Áreas y Jerarquías)** | Solicitar organigrama y categorización de áreas y cargos para perfilamiento matricial `[50:33 - 51:40]`. | Maria del Mar Espinel / Jose Bolaños | Organigrama de MOPS con frentes y niveles jerárquicos (Dirección, Mandos Medios, Operación) para reescribir D1 y D2. | **En progreso** · organigrama pedido a Jose (29-Nov) |
| **T-04** | **Construcción del Megamodelo Homologado (Maciada)** | Homologar con IA los 10–15 modelos de referencia de `Herramientas/` y Miro en una taxonomía simétrica propia `[31:39 - 37:20, 126:43 - 128:20]`. | Equipo Completo (Asistido por Claude) | Documento con matriz taxonómica: Pilares, Factores, Indicadores/Preguntas y justificación conceptual. | **En progreso** · V0.7 validada como base en el Sync 1; V1 tras el Sync 2 |
| **T-05** | **Definición de Escala de Medición Ácida** | Seleccionar escala sin neutralidad complaciente (ej. Likert 6 puntos o -2 a +2 con ponderaciones argumentadas) `[41:14 - 43:00]`. | Jorge Mario Murillo | Rúbrica de calificación formalmente descrita y validada en el modelo. | **Completado** · Likert de 6 puntos sin punto medio |
| **T-06** | **Redacción Quirúrgica de Preguntas (Anti-Preguntas Dobles)** | Cada pregunta debe evaluar un solo hecho o comportamiento observable, integrando variables de IA y herramientas colaborativas `[93:53 - 94:53, 132:26 - 132:46]`. | Jose Bolaños | Batería final de preguntas revisada con cero preguntas compuestas y variables de fluidez digital/IA incluidas. | **Completado** · 45 ítems, cero preguntas dobles |
| **T-07** | **Montaje del Instrumento Digital** | Crear el formulario en Google Forms, Typeform o SurveyMonkey listo para distribución `[125:00 - 125:09]`. | Maria del Mar Espinel / Paola Giraldo | Enlace funcional del formulario digital listo para pruebas de campo. | **Pendiente** |
| **T-08** | **Check-in de Avance con el Profesor (Lunes/Martes)** | Escribir al profesor Naranjo reportando avances de la empresa, el borrador del modelo y dudas `[125:21 - 125:35, 133:24 - 133:40]`. | Jose Bolaños (video) / Maria del Mar Espinel (envío) | Correo / mensaje enviado al profesor con resumen ejecutivo del estado del Grupo 4. | **En progreso** · envío máximo mar 13 |
| **T-09** | **Levantamiento y Captura de Respuestas en el cliente** | Distribuir encuesta y hacer seguimiento para asegurar representatividad estadística (idealmente 100% o muestra balanceada) `[123:15 - 124:03]`. | Grupo 4 / Gerente de MOPS | Base de datos consolidada con respuestas completas por área y jerarquía. | **Pendiente** (Semana 2) |
| **T-10** | **Procesamiento de Datos y Análisis Matricial** | Calcular índices globales, por pilar y cruces matriciales (Área x Jerarquía x Dimensión) `[47:26 - 51:50]`. | Equipo Analítico | Matriz de datos procesada, mapas de calor y detección de brechas críticas. | **Pendiente** (Semana 3) |
| **T-11** | **Diseño del Prototipo de Dashboard para el Gerente** | Crear la maqueta visual del panel de control que monitoree los signos vitales de la innovación en Merchant Ops (metáfora de la cámara de seguridad) `[52:15 - 54:06]`. | Jose Bolaños / Diseñador | Dashboard de alta fidelidad (Figma/HTML/Slides) con KPIs adaptados a la madurez de Merchant Ops. | **Pendiente** (Semana 4) |
| **T-12** | **Diseño y Ejecución de la Micro-Intervención (Bonus)** | Taller corto de 1–2 horas enfocado en un "mango bajito" con medición pre y post del indicador `[55:11 - 57:00]`. | Grupo 4 | Guía del taller, acta de ejecución y gráfico comparativo de mejora porcentual del indicador. | **Pendiente** · el equipo propone mínimo 4 h; Paola entrega propuesta vie 16 |
| **T-13** | **Portafolio de la Consultora y Cotizador Comercial** | Diseñar marca, manifiesto, portafolio de servicios y cotizador de honorarios referenciado con precios del mercado `[43:30 - 46:25, 54:22 - 54:58]`. | Grupo 4 | Documento comercial de la firma consultora con catálogo de servicios y cotizador paramétrico. | **Pendiente** (Semana 5) |
| **T-14** | **Informe Final Interactivo de Consultoría** | Redactar el reporte ejecutivo (formato HTML/Markdown o portal interactivo) con diagnóstico, hallazgos y plan de mejora `[46:27 - 47:40]`. | Grupo 4 | Informe gerencial completo entregado a PayJoy Colombia (Merchant Ops) y al profesor. | **Pendiente** (Semana 5) |
| **T-15** | **Pitch Final de Venta de la Consultora** | Presentar el caso de intervención y vender la consultora ante el panel evaluador `[43:08 - 44:15, 56:26 - 56:45]`. | Grupo 4 | Pitch deck estructurado, ensayo y sustentación final. | **Pendiente** (Semana 5) |

---

## 4. Estructura de Calidad y Criterios del Profesor Andrés Naranjo

Para que un entregable se considere aprobado por la dirección del curso, debe superar esta lista de verificación:

### Checklist de Calidad Técnica:
- [ ] **No hay preguntas dobles:** Cada ítem mide un solo comportamiento o recurso específico.
- [ ] **Escala justificada:** La escala de medición tiene argumento metodológico claro y penaliza la neutralidad pasiva.
- [ ] **Mapeo matricial activo:** Las respuestas se pueden segmentar tanto por piso/nivel jerárquico como por departamento.
- [ ] **Variables de futuro:** Incluye al menos 2–3 preguntas sobre adopción de Inteligencia Artificial, licencias y herramientas colaborativas digitales.
- [ ] **Metáfora visual:** El modelo se puede explicar en menos de 2 minutos usando una imagen metafórica clara.
- [ ] **Enfoque de valor empresarial:** Las recomendaciones apuntan a cómo la cultura y los procesos de innovación impactan la sostenibilidad y diferenciación de PayJoy Colombia.

---

## 5. Bitácora de reuniones del equipo

| Fecha | Reunión | Acuerdos | Documento |
|---|---|---|---|
| 2026-11-29 | Pivote de cliente | Delirio no respondió por agenda; CLAVE se aplica al equipo de Merchant Ops de PayJoy Colombia; customizar perfil, ítems y correos con el organigrama y la entrevista a la gerente | [D-009](decisiones.md) |
| 2026-10-10 | Sync 1 | V0.7 como base; modelo transversal con capa personalizable por industria; azul rey reemplaza la lavanda; taller de mínimo 4 h por definir; benchmarks por industria antes del Sync 2 | [Plan de acción](Reuniones/Sync-1/plan-accion-sync1.html) |

---

## 6. Directorio de Recursos y Enlaces Clave

- **Tablero de Miro de la Clase (Herramientas):** [https://miro.com/app/board/uXjVEcCxJ2o=/](https://miro.com/app/board/uXjVEcCxJ2o=/)
- **Grabación de la Sesión 1:** [YouTube Live (v-j7xeznE00)](https://www.youtube.com/live/v-j7xeznE00)
- **Repositorio GitHub del Proyecto:** [josebdiaz/innovation-model](https://github.com/josebdiaz/innovation-model)
- **Modelos de referencia en Markdown:** [`Herramientas/`](../Herramientas/)
- **Transcripción completa de la Sesión 1:** [`Curso/sesion-1-transcripcion.txt`](../Curso/sesion-1-transcripcion.txt)
- **Prompt maestro de Claude:** [`Contexto/prompt-proyecto-claude.md`](../Contexto/prompt-proyecto-claude.md)
- **Logs analizados de la Sesión 1:** [`Curso/sesion-1-logs.md`](../Curso/sesion-1-logs.md)
- **Registro de decisiones:** [`Gestion/decisiones.md`](decisiones.md)
- **Hallazgos del equipo:** [`Hallazgos/registro.md`](../Hallazgos/registro.md)
- **Cómo colaborar en el repositorio:** [`CONTRIBUTING.md`](../CONTRIBUTING.md) · historial en [`CHANGELOG.md`](../CHANGELOG.md)
- **Guía de conexión del equipo:** [página publicada](https://josebdiaz.github.io/innovation-model/Contexto/guia-conexion-equipo.html)
- **Hoja de Grupos de la Clase (Google Sheets):** [Grupos Haciéndolo Posible](https://docs.google.com/spreadsheets/d/1m4E4jqq1xnLoIAKJzdRiC6cfx5nW8Ji-Q0w6db8oRsI)
