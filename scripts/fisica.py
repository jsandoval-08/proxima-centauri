"""Genera src/data/fisica.json y prediccion.curva de mision.json a partir de la salida
de MATLAB (scripts/serie_MATLAB_ProximaCentauri.csv, exportada de prediccion_vuelo_ProximaCentauri.m)
y de la curva de empuje medida. Uso: python3 scripts/fisica.py"""
import csv, json, pathlib
import numpy as np
R = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(R / "serie_MATLAB_ProximaCentauri.csv", encoding="utf-8")))
c = {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}
t = c["t_s"]
d = np.loadtxt(R / "curva_A10-3T_pasco.csv", delimiter=",", skiprows=1)
T_EY = 4.11
iq = int(np.argmax(np.where(t < T_EY, c["v_ms"], -1e9))); iap = int(np.argmax(c["s_m"]))
fases = {"maxq": round(float(t[iq]), 2), "apogeo": round(float(t[iap]), 2), "eyeccion": T_EY, "aterrizaje": round(float(t[-1]), 1)}
def muestreo(tf):
    ts = np.concatenate([np.arange(0, 1.2, 0.01), np.arange(1.2, T_EY, 0.05), [T_EY - 1e-3],
                         np.arange(T_EY, T_EY + 1.5, 0.02), np.arange(T_EY + 1.5, tf, 0.5), [t[-1]]])
    return ts[ts <= tf]
def serie(k, tf, dec=3):
    return [[round(float(x), 3), round(float(np.interp(x, t, c[k])), dec)] for x in muestreo(tf)]
out = {
  "_nota": "Generado con scripts/fisica.py a partir de la salida de MATLAB. No editar a mano.",
  "fuente": "MATLAB R2026b · prediccion_vuelo_ProximaCentauri.m",
  "fases": fases,
  "vmax": round(float(c["v_ms"].max()), 1), "amax": round(float(c["a_ms2"].max()), 1), "apogeo": round(float(c["s_m"].max()), 1),
  "empuje": serie("empuje_N", 6.0), "arrastre": serie("arrastre_N", 6.0), "peso": serie("peso_N", 6.0),
  "aceleracion": serie("a_ms2", 6.0, 2), "velocidad": serie("v_ms", t[-1], 2), "posicion": serie("s_m", t[-1], 2),
  "curva_motor": [[float(a), float(b)] for a, b in d],
}
(R.parent / "src/data/fisica.json").write_text(json.dumps(out, ensure_ascii=False))
mp = R.parent / "src/data/mision.json"; m = json.loads(mp.read_text(encoding="utf-8"))
tc = sorted(set([0, 0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, 3.5, round(float(t[iap]), 2), 4.11] + list(range(6, int(t[-1]) + 1, 2)) + [round(float(t[-1]), 2)]))
m["prediccion"]["curva"]["puntos"] = [[x, round(float(np.interp(x, t, c["s_m"])), 1)] for x in tc]
m["prediccion"]["curva"]["fuente"] = out["fuente"]
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
print(fases, out["vmax"], out["amax"], out["apogeo"])
