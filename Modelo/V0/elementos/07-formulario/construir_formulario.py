"""Genera crear-formulario.gs (Google Apps Script) desde modelo-clave.json.

Uso: python3 construir_formulario.py  ->  escribe crear-formulario.gs
En Apps Script: pegar, poner FORM_ID (la copia del formulario) y ejecutar construirPulso().
El script borra todas las preguntas de esa copia y la reconstruye: consentimiento,
perfil D1-D4, Q1, una sección por pilar (escala 1-6), Q0 tras Activos y mensaje final.
El tema y el encabezado de la copia se conservan; el banner se cambia a mano.
"""
import json, pathlib

AQUI = pathlib.Path(__file__).parent
M = json.loads((AQUI.parent / "modelo-clave.json").read_text(encoding="utf-8"))

TITULO = "Pulso de innovación · Operaciones PayJoy"
INTRO = ("El Pulso de innovación del área de Operaciones (MOPS) de PayJoy Colombia, realizado con la "
         "Maestría en Gestión de la Innovación de la Universidad Icesi, busca descubrir entre todos cómo "
         "hacemos que las buenas ideas lleguen más rápido a la operación y a los comercios. Toma unos 7 "
         "minutos. Es anónimo: no pedimos tu nombre ni tu correo, y nadie, tampoco la gerencia del área, "
         "verá respuestas individuales; los resultados se presentan siempre agrupados y nunca para grupos "
         "de menos de 5 personas. Participar es voluntario y puedes dejar de responder cuando quieras. "
         "Los datos se tratan conforme a la Ley 1581 de 2012.")
INSTR = ("Indica qué tan de acuerdo estás con cada afirmación, según lo que observas en el área de "
         "Operaciones (Merchant Ops, Logística y Administración). Cuando la afirmación nombra a PayJoy, "
         "responde por lo que ves de la compañía. 1 = Totalmente en desacuerdo · 6 = Totalmente de acuerdo. "
         "No hay opción intermedia: si nunca lo has visto, eso ya es una respuesta.")
Q1 = "Con tus propias palabras, ¿qué significa innovar en el área de Operaciones?"
Q0 = 'Para confirmar que estás leyendo, selecciona "En desacuerdo".'
GRACIAS = "Gracias. Tus respuestas ayudan a que toda el área de Operaciones entre en clave."

secciones = []
for p in M["pilares"]:
    items = [{"c": i["codigo"], "t": i["texto"]} for f in p["factores"] for i in f["items"]]
    if p["codigo"] == "A":
        items.append({"c": "Q0", "t": Q0})
    secciones.append({"titulo": f'{p["nombre"]} · {p["descripcion"]}', "items": items})
assert sum(len(s["items"]) for s in secciones) == 46

datos = {"titulo": TITULO, "intro": INTRO, "instr": INSTR, "q1": Q1, "gracias": GRACIAS,
         "perfil": [{"c": d["codigo"], "t": d["pregunta"], "o": d["opciones"]} for d in M["perfil"]],
         "secciones": secciones}

GS = """// Generado por construir_formulario.py desde modelo-clave.json. No editar a mano.
const FORM_ID = '';  // ID de la COPIA del formulario (entre /d/ y /edit)
const D = %s;

function construirPulso() {
  const f = FormApp.openById(FORM_ID);
  if (f.getResponses().length > 0) throw new Error('La copia ya tiene respuestas: no se toca.');
  f.getItems().forEach(it => f.deleteItem(it));
  f.setTitle(D.titulo).setDescription(D.intro)
   .setCollectEmail(false).setProgressBar(true).setShuffleQuestions(false)
   .setAllowResponseEdits(false).setShowLinkToRespondAgain(false)
   .setConfirmationMessage(D.gracias);

  const consent = f.addMultipleChoiceItem().setTitle('¿Aceptas participar?').setRequired(true);
  const perfil = f.addPageBreakItem().setTitle('Tu perfil')
    .setHelpText('Solo para comparar grupos de 5 o más personas. No pedimos nombre, correo ni ciudad.');
  consent.setChoices([consent.createChoice('Sí', perfil),
                      consent.createChoice('No', FormApp.PageNavigationType.SUBMIT)]);
  D.perfil.forEach(p => f.addMultipleChoiceItem().setTitle(p.t).setHelpText(p.c)
    .setChoiceValues(p.o).setRequired(true));
  f.addParagraphTextItem().setTitle(D.q1).setHelpText('Q1 · Opcional').setRequired(false);

  D.secciones.forEach(s => {
    f.addPageBreakItem().setTitle(s.titulo).setHelpText(D.instr);
    s.items.forEach(i => f.addScaleItem().setTitle(i.t).setHelpText(i.c)
      .setBounds(1, 6).setLabels('Totalmente en desacuerdo', 'Totalmente de acuerdo').setRequired(true));
  });
  Logger.log('Listo: ' + f.getItems().length + ' elementos. Enlace público: ' + f.getPublishedUrl());
}
"""
(AQUI / "crear-formulario.gs").write_text(GS % json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
print("crear-formulario.gs OK")
