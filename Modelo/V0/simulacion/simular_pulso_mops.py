"""Simulación sintética del Pulso CLAVE para el área de Operaciones (MOPS) de PayJoy Colombia — 20 personas.

Mismo generador jerárquico que simular_pulso.py (n50, Delirio); cambian la estructura y el perfil base.
Estructura (organigrama provisional, 29/11): Gerencia 1 · Merchant Ops 13 (3 líderes) · Logística 3 (1 líder) · Administración 3.
Salidas en mops-n20/: respuestas sintéticas, puntuación y prueba de umbrales de reporte por tasa de respuesta.
Sin nombres: solo códigos sintéticos. Semilla fija: 2026.
"""
import csv, json, pathlib, subprocess, sys
import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / "mops-n20"; OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(2026)
P = ["C", "L", "A", "V", "E"]
FACT = [p + str(f) for p in P for f in (1, 2, 3)]
ITEMS = [f + "." + str(k) for f in FACT for k in (1, 2, 3)]

# Perfil base plausible para un área de servicio en una fintech: más fuerte en digital e IA que Delirio,
# débil en presupuesto propio, reconocimiento y registro de ideas.
MU = {
 "C1.1":2.6,"C1.2":3.0,"C1.3":3.0,"C2.1":3.8,"C2.2":4.1,"C2.3":3.0,"C3.1":2.8,"C3.2":3.6,"C3.3":3.2,
 "L1.1":3.8,"L1.2":3.5,"L1.3":3.1,"L2.1":3.9,"L2.2":3.3,"L2.3":3.4,"L3.1":3.2,"L3.2":2.2,"L3.3":3.0,
 "A1.1":2.3,"A1.2":4.3,"A1.3":2.9,"A2.1":1.9,"A2.2":2.4,"A2.3":3.1,"A3.1":3.4,"A3.2":4.5,"A3.3":3.6,
 "V1.1":2.4,"V1.2":2.0,"V1.3":3.7,"V2.1":3.4,"V2.2":2.6,"V2.3":2.9,"V3.1":2.3,"V3.2":2.5,"V3.3":2.8,
 "E1.1":3.3,"E1.2":3.9,"E1.3":3.8,"E2.1":3.5,"E2.2":3.9,"E2.3":3.4,"E3.1":3.2,"E3.2":3.0,"E3.3":2.6,
}
EF_NIVEL = {"Gerencia del área": {"C":1.0,"L":0.5,"A":0.6,"V":0.9,"E":0.7},
            "Líder de frente":   {"C":0.45,"L":0.25,"A":0.3,"V":0.4,"E":0.3},
            "Analista u operación": {p: 0 for p in P}}
EF_AREA = {"Merchant Ops": {"L2":0.3,"V1":0.3,"E1":0.3},
           "Logística": {"C3":-0.4,"L2":-0.3,"E2":0.4},
           "Administración": {"A3":0.3,"E1":-0.5,"V3":-0.3}}
ESTRUCTURA = [("Gerencia del área","Gerencia del área",1), ("Merchant Ops","Líder de frente",3), ("Merchant Ops","Analista u operación",10),
              ("Logística","Líder de frente",1), ("Logística","Analista u operación",2), ("Administración","Analista u operación",3)]
perfil = [(a, n) for a, n, k in ESTRUCTURA for _ in range(k)]
D3 = ["Menos de 1 año", "De 1 a menos de 3 años", "De 3 a 5 años", "Más de 5 años"]
D4 = ["Contrato directo con PayJoy", "Contrato temporal"]

filas = []
for i, (area, niv) in enumerate(perfil):
    r = {"resp_id": f"M{i+1:03d}", "D1": area, "D2": niv,
         "D3": rng.choice(D3, p=[0.25, 0.40, 0.20, 0.15]),
         "D4": "Contrato directo con PayJoy" if niv != "Analista u operación" else rng.choice(D4, p=[0.7, 0.3])}
    g, estilo = rng.normal(), rng.normal(0, 0.2)
    for p in P:
        lp = 0.70 * g + 0.714 * rng.normal()
        for f in (1, 2, 3):
            fa = p + str(f); lf = 0.80 * lp + 0.60 * rng.normal()
            for k in (1, 2, 3):
                it = f"{fa}.{k}"; y = 0.80 * lf + 0.60 * rng.normal()
                x = MU[it] + EF_NIVEL[niv][p] + EF_AREA.get(area, {}).get(fa, 0) + estilo + 1.05 * y
                r[it] = int(np.clip(np.rint(x), 1, 6))
    r["Q0"] = 2
    filas.append(r)
filas[10]["Q0"] = 5            # un analista de Merchant Ops falla el control de atención
cols = ["resp_id", "D1", "D2", "D3", "D4", "Q0"] + ITEMS
with open(OUT / "respuestas-sinteticas.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(filas)

punt = AQUI.parent / "elementos" / "06-puntuacion" / "puntuar_clave.py"
subprocess.run([sys.executable, str(punt), str(OUT / "respuestas-sinteticas.csv"), str(OUT / "salida-puntuar-clave.json")], check=True)

# Prueba de umbrales: probabilidad de que cada grupo de reporte llegue a 5 respuestas válidas.
modelo = json.loads((AQUI.parent / "elementos" / "modelo-clave.json").read_text(encoding="utf-8"))["reporte"]
g1, g2 = modelo["grupos_d1"], modelo["grupos_d2"]
grupos = {"D1 · Merchant Ops": [g1.get(a) == "Merchant Ops" for a, _ in perfil],
          "D1 · Soporte": [g1.get(a) == "Soporte" for a, _ in perfil],
          "D2 · Liderazgo": [g2[n] == "Liderazgo" for _, n in perfil],
          "D2 · Operación": [g2[n] == "Operación" for _, n in perfil]}
TASAS, R = [0.6, 0.7, 0.8, 0.9, 1.0], 20000
umbral = {"n_universo": len(perfil), "replicas": R, "tasas": TASAS, "prob_publicable": {}}
for nombre, m in grupos.items():
    m = np.array(m)
    umbral["prob_publicable"][nombre] = {"n_grupo": int(m.sum()),
        "p": [round(float(((rng.random((R, len(perfil))) < t)[:, m].sum(1) >= 5).mean()), 3) for t in TASAS]}
(OUT / "prueba-umbrales.json").write_text(json.dumps(umbral, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok", len(filas), "respuestas →", OUT.name)
print(f"{'grupo':<20}{'n':>3}  " + "  ".join(f"{int(t*100)}%" .rjust(5) for t in TASAS))
for k, v in umbral["prob_publicable"].items():
    print(f"{k:<20}{v['n_grupo']:>3}  " + "  ".join(f"{x:5.2f}" for x in v["p"]))
