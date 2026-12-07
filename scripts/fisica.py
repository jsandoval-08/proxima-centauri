"""Genera src/data/fisica.json: series F(t), a(t), v(t), s(t) del modelo final
y la curva de empuje medida. Mismo modelo que la predicción oficial (61.4 m).
Uso: python3 scripts/fisica.py"""
import json, numpy as np, pathlib
R = pathlib.Path(__file__).resolve().parent
d = np.loadtxt(R / "curva_A10-3T_pasco.csv", delimiter=",", skiprows=1); TT, FF = d[:, 0], d[:, 1]
cumI = np.concatenate([[0], np.cumsum((FF[1:] + FF[:-1]) / 2 * np.diff(TT))]); I0 = cumI[-1]; TB = TT[-1]
G, A, MP = 9.80665, np.pi * 0.013**2, 0.0035
M0, RHO, K = 0.0491, 1.20, 1.0249          # masa medida, ρ del pronóstico, k calibrado (apogeo 61.4 m)
T_EY, T_DESP = 4.11, 0.4                    # eyección prevista y tiempo de despliegue
M_OJ, CDA_P = 0.023, 0.0514                 # ojiva+altímetro+paracaídas, área de arrastre calibrada
dt = 1e-3

def fuerzas(t, v):
    if t < T_EY:
        T = float(np.interp(t, TT, FF, right=0)); m = M0 - MP * float(np.interp(t, TT, cumI, right=I0)) / I0
        cdA = (0.49 if t < TB else 0.61) * K * A
    else:
        T, m = 0.0, M_OJ
        cdA = CDA_P if t >= T_EY + T_DESP else 0.0
    D = -0.5 * RHO * cdA * v * abs(v)
    return T, D, -m * G, m

t = h = v = 0.0; filas = []
while True:
    T, D, W, m = fuerzas(t, v); a = (T + D + W) / m
    if h <= 0 and v <= 0 and a < 0 and t < 0.5: a = 0.0
    filas.append((t, T, D, W, a, v, h))
    if t > T_EY and h <= 0: break
    def f(tt, hh, vv):
        T_, D_, W_, m_ = fuerzas(tt, vv); aa = (T_ + D_ + W_) / m_
        return 0.0 if (hh <= 0 and vv <= 0 and aa < 0 and tt < 0.5) else aa
    k1 = f(t, h, v); k2 = f(t + dt/2, h + dt/2*v, v + dt/2*k1); k3 = f(t + dt/2, h + dt/2*(v + dt/2*k1), v + dt/2*k2)
    k4 = f(t + dt, h + dt*(v + dt/2*k2), v + dt*k3)
    h += dt * (v + dt/6*(k1 + k2 + k3)); v += dt/6*(k1 + 2*k2 + 2*k3 + k4); t += dt
F = np.array(filas)
iq = int(np.argmax(F[:, 5])); iap = int(np.argmax(F[:, 6]))
fases = {"maxq": round(F[iq, 0], 2), "apogeo": round(F[iap, 0], 2), "eyeccion": T_EY, "aterrizaje": round(F[-1, 0], 1)}

def muestreo(tf):
    ts = np.concatenate([np.arange(0, 1.2, 0.01), np.arange(1.2, T_EY, 0.05), [T_EY - 1e-3],
                         np.arange(T_EY, T_EY + 1.5, 0.02), np.arange(T_EY + 1.5, tf, 0.5), [F[-1, 0]]])
    return [ts[ts <= tf]][0]
def serie(col, tf, dec=3):
    ts = muestreo(tf); return [[round(float(x), 3), round(float(np.interp(x, F[:, 0], F[:, col])), dec)] for x in ts]

out = {
  "_nota": "Generado con scripts/fisica.py (modelo final, masa 49.1 g). No editar a mano.",
  "fases": fases,
  "vmax": round(float(F[iq, 5]), 1), "amax": round(float(F[:, 4].max()), 1), "apogeo": round(float(F[iap, 6]), 1),
  "empuje": serie(1, 6.0), "arrastre": serie(2, 6.0), "peso": serie(3, 6.0),
  "aceleracion": serie(4, 6.0, 2), "velocidad": serie(5, F[-1, 0], 2), "posicion": serie(6, F[-1, 0], 2),
  "curva_motor": [[float(a), float(b)] for a, b in zip(TT, FF)],
}
(R.parent / "src/data/fisica.json").write_text(json.dumps(out, ensure_ascii=False))
print(fases, out["vmax"], out["amax"], out["apogeo"], len(out["velocidad"]))
