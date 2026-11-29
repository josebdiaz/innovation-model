# Ajustes al Google Form · Pivote a PayJoy (29/11/2026)

Cambios para pasar el formulario de Delirio al área de Operaciones (MOPS) de PayJoy Colombia. Se recomienda **duplicar** el formulario de Delirio (Más › Hacer una copia) y editar la copia, para no mezclar respuestas. Fuente de verdad: `05-perfil/variables-perfil.csv`, `04-items/cierre-formulario.csv`, `07-formulario/formulario.md` y `modelo-clave.json`.

## 0. Atajo: reconstruir con Apps Script (29/11)

`construir_formulario.py` genera `crear-formulario.gs` desde `modelo-clave.json`. En script.google.com se pega el .gs, se pone en `FORM_ID` el ID de la **copia** y se ejecuta `construirPulso()`. Borra las preguntas de la copia (se detiene si ya tiene respuestas) y crea: consentimiento con salto (No → enviar), perfil D1–D4, Q1 opcional, una sección por pilar con la escala 1–6 y el código en la descripción, Q0 al final de Activos, barra de progreso, sin correos y el mensaje de confirmación. El tema y el encabezado de la copia se conservan: el banner nuevo (sección 1) se sube a mano.

## 1. Encabezado

- Imagen de encabezado: `banner-forms-1600x400.png` (nueva: «¿A qué ritmo innovamos?»). Personalizar tema › Encabezado › Subir.
- Color del tema: `#1F4FA8` · Fondo: `#FFF8E6` (sin cambio).
- Título: **Pulso de innovación · Operaciones PayJoy**
- Descripción:

> El Pulso de innovación del área de Operaciones (MOPS) de PayJoy Colombia, realizado con la Maestría en Gestión de la Innovación de la Universidad Icesi, busca descubrir entre todos cómo hacemos que las buenas ideas lleguen más rápido a la operación y a los comercios. Toma unos 7 minutos. Es anónimo: no pedimos tu nombre ni tu correo, y nadie, tampoco la gerencia del área, verá respuestas individuales; los resultados se presentan siempre agrupados y nunca para grupos de menos de 5 personas. Participar es voluntario y puedes dejar de responder cuando quieras. Los datos se tratan conforme a la Ley 1581 de 2012.

## 2. Perfil (sección 1) · todas selección única y obligatorias

**D1** ¿En qué frente del área de Operaciones trabajas?
- Merchant Ops
- Logística
- Administración
- Gerencia del área

> Sin opción «Otra»: el universo es solo MOPS (gerente del área, 29/11).

**D2** ¿Cuál es tu nivel de responsabilidad?
- Gerencia del área
- Líder de frente
- Analista u operación

**D3** ¿Cuánto tiempo llevas en PayJoy? (mismas bandas)

**D4** ¿Cuál es tu tipo de vinculación?
- Contrato directo con PayJoy
- Contrato temporal

> No se pregunta ciudad: con unas 20 personas en 5 ciudades identificaría a casi todos.

## 3. Pregunta abierta y afirmaciones

- **Q1 · Párrafo · Opcional:** Con tus propias palabras, ¿qué significa innovar en el área de Operaciones?
- Reemplazar la instrucción de las secciones 2 a 6 por:

> Indica qué tan de acuerdo estás con cada afirmación, según lo que observas en el área de Operaciones (Merchant Ops, Logística y Administración). Cuando la afirmación nombra a PayJoy, responde por lo que ves de la compañía. 1 = Totalmente en desacuerdo · 6 = Totalmente de acuerdo. No hay opción intermedia: si nunca lo has visto, eso ya es una respuesta.

- Reemplazar los 45 textos por los de `formulario.md`. El código (C1.1…E3.3) va en la descripción de cada pregunta, no en el título.
- Cambia el nombre del factor E1: **Público → Cliente**.
- Mensaje de confirmación: «Gracias. Tus respuestas ayudan a que toda el área de Operaciones entre en clave.»

## 4. Reglas de análisis (dec. 29/11)

| Corte | Se captura | Se reporta |
|---|---|---|
| D1 · Frente | Merchant Ops · Logística · Administración · Gerencia | Merchant Ops · Soporte (Logística + Administración) |
| D2 · Nivel | Gerencia · Líder de frente · Analista u operación | Liderazgo · Operación |
| D3, D4 | Bandas completas | Solo grupos con 5+ respuestas |
| D1 × D2 | — | No se publica |

- Si Liderazgo queda con menos de 5 respuestas, el corte vertical no se publica y se envía un recordatorio a los líderes.
- Por qué una sola pregunta abierta y sin definir innovación: IBM (Andrews), TLA y Rao & Weintraub (ver la versión del 7 nov en git).
