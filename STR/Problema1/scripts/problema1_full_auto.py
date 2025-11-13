#!/usr/bin/env python3

from pathlib import Path
from sympy import symbols, Rational, Eq, latex
import sympy as sp
import pandas as pd
import math
import matplotlib.pyplot as plt
import datetime

# ----------------------
# Rutas
# ----------------------
ROOT = Path("/home/axel/Documentos/proyecto_informes")
RESULTS = ROOT / "resultados"
RESULTS.mkdir(exist_ok=True, parents=True)

# ----------------------
# Datos de las tareas
# ----------------------
tasks = {
    't1': {'C':100,'T':400,'D':400},
    't2': {'C':30,'T':150,'D':150},
    't3': {'C':20,'T':100,'D':100},
    't4': {'C':70,'T':210,'D':210},
}

task_names = list(tasks.keys())

# ----------------------
# Utilidades
# ----------------------
def write_tex(path: Path, content: str):
    path.write_text(content, encoding="utf-8")
    print(f"✔ Escrito: {path.name}")

def append_tex(path: Path, content: str):
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    path.write_text(old + "\n" + content, encoding="utf-8")

# ----------------------
# 1. Factor de utilización
# ----------------------
def apartado1():
    U = sum(Rational(tasks[t]['C'], tasks[t]['T']) for t in task_names)
    terms = " + ".join([f"\\frac{{{tasks[t]['C']}}}{{{tasks[t]['T']}}}" for t in task_names])
    value_frac = sp.nsimplify(U)
    value_dec = float(U.evalf(6))

    tex = r"""\subsection*{1. Factor de utilización}
El factor de utilización global $U$ se define como:
$$
U = \sum_i \frac{C_i}{T_i}
$$
Sustituyendo valores:
$$
U = """ + terms + f" = {latex(value_frac)} = {value_dec:.6f}" + "$$\n"

    write_tex(RESULTS / "problema1_1_utilizacion.tex", tex)
    return float(value_dec)

# ----------------------
# 2. Test RMS
# ----------------------
def apartado2(U):
    n = len(task_names)
    bound = n * (2**(1/n) - 1)

    tex = f"""\\subsection*{{2. Test de planificabilidad RMS}}
Según Liu y Layland, la cota suficiente para $n$ tareas es:
$$
U_{{LL}} = n \\left(2^{{1/n}} - 1\\right)
$$
Para $n={n}$, se obtiene:
$$
U_{{LL}} = {n}\\left(2^{{1/{n}}}-1\\right) = {bound:.6f}
$$
"""

    comp = ">" if U > bound else "\\le"
    if U <= bound:
        conclusion = "La condición suficiente se cumple, el conjunto es planificable bajo RMS."
    else:
        conclusion = "La condición suficiente no se cumple; es necesario comprobar los tiempos de respuesta."

    tex += f"Como $U = {U:.6f} {comp} {bound:.6f}$, {conclusion}\n"
    write_tex(RESULTS / "problema1_2_rms_test.tex", tex)

# ----------------------
# 3. Tiempos de respuesta RMS
# ----------------------
def compute_response_time(task, tasks, order):
    C_i = tasks[task]['C']
    D_i = tasks[task]['D']
    T_i = tasks[task]['T']
    HP = [t for t in order if tasks[t]['T'] < T_i]
    R = C_i
    iterations = [R]
    for _ in range(50):
        I = sum(math.ceil(R / tasks[j]['T']) * tasks[j]['C'] for j in HP)
        R_next = C_i + I
        iterations.append(R_next)
        if R_next == R:
            return iterations, (R_next <= D_i)
        if R_next > D_i:
            return iterations, False
        R = R_next
    return iterations, False

def apartado3():
    order = sorted(task_names, key=lambda t: tasks[t]['T'])
    tex = r"""\subsection*{3. Tiempos de respuesta (RMS)}
El orden de prioridades (menor período $\Rightarrow$ mayor prioridad) es: """ + ", ".join(order) + ".\n\n"

    resumen = []
    for t in order:
        iters, ok = compute_response_time(t, tasks, order)
        C_i = tasks[t]['C']
        D_i = tasks[t]['D']
        HP = [x for x in order if tasks[x]['T'] < tasks[t]['T']]

        tex += f"\\paragraph{{Tarea {t}}}\n"
        rhs = " + ".join([f"\\left\\lceil \\frac{{R_{{{t}}}}}{{{tasks[h]['T']}}}\\right\\rceil {tasks[h]['C']}" for h in HP])
        rhs_total = f"{C_i}" + (" + " + rhs if rhs else "")
        tex += f"$$R_{{{t}}} = {rhs_total}$$\n"
        tex += "Iteraciones:\n$$\n"
        for k, val in enumerate(iters):
            tex += f"R_{{{t}}}^{{({k})}} = {val}\\\\\n"
        tex += "$$\n"

        if ok:
            tex += f"Cumple: $R_{{{t}}} = {iters[-1]} \\le D_{{{t}}} = {D_i}$.\\\\[0.5em]\n"
        else:
            tex += f"Incumple: $R_{{{t}}} = {iters[-1]} > D_{{{t}}} = {D_i}$.\\\\[0.5em]\n"
        resumen.append((t, iters[-1], "Sí" if ok else "No"))

    df = pd.DataFrame(resumen, columns=["Tarea", "R (ms)", "Cumple"])
    write_tex(RESULTS / "problema1_3_responses.tex", tex)
    df.to_latex(RESULTS / "problema1_3_responses_table.tex", index=False, caption="Tiempos de respuesta worst-case (RMS)")

# ----------------------
# 4 & 6. Cronogramas RMS y EDF
# ----------------------
def simulate(policy="RMS", horizon=1000):
    jobs = []
    for name, p in tasks.items():
        k = 0
        while True:
            r = k * p['T']
            if r > horizon: break
            jobs.append({'task': name, 'release': r, 'C': p['C'], 'D': p['D'], 'deadline': r + p['D'], 'remaining': p['C']})
            k += 1
    t = 0
    timeline = []
    while t < horizon:
        ready = [j for j in jobs if j['release'] <= t and j['remaining'] > 0]
        if not ready:
            fut = [j['release'] for j in jobs if j['release'] > t]
            if not fut: break
            nxt = min(fut)
            timeline.append({'start': t, 'end': nxt, 'task': 'idle'})
            t = nxt
            continue
        if policy == "RMS":
            ready.sort(key=lambda x: tasks[x['task']]['T'])
        else:
            ready.sort(key=lambda x: x['deadline'])
        cur = ready[0]
        nxt_rel = [j['release'] for j in jobs if j['release'] > t]
        next_event = min(nxt_rel) if nxt_rel else horizon
        run = min(cur['remaining'], next_event - t, horizon - t)
        timeline.append({'start': t, 'end': t + run, 'task': cur['task']})
        cur['remaining'] -= run
        t += run
    return pd.DataFrame(timeline)

def plot_gantt(df, outpath: Path, title):
    tasks_u = [t for t in df['task'].unique() if t != 'idle']
    mapping = {t:i for i,t in enumerate(reversed(tasks_u))}

    fig, ax = plt.subplots(figsize=(20, 4))  # igual que antes
    for _, row in df.iterrows():
        if row['task'] == 'idle':
            continue
        ax.barh(mapping[row['task']], row['end']-row['start'],
                left=row['start'], height=0.6, color='steelblue',
                edgecolor='black', linewidth=0.8)

    # Eje Y
    ax.set_yticks(list(mapping.values()))
    ax.set_yticklabels(list(mapping.keys()))

    # Eje X
    max_time = math.ceil(df['end'].max())
    tick_interval = 10  # marcas cada 10 ms
    ax.set_xticks(range(0, max_time + tick_interval, tick_interval))
    ax.set_xlim(0, max_time)
    ax.set_xlabel("Tiempo (ms)")

    # Rotar etiquetas 90 grados
    plt.setp(ax.get_xticklabels(), rotation=90)

    # Rejilla vertical ligera
    for x in range(0, max_time + tick_interval, tick_interval):
        ax.axvline(x, color='gray', linestyle='--', alpha=0.3, linewidth=0.6)

    # Título y estilo
    ax.set_title(title)
    ax.grid(True, axis='x', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()




def apartados_4y6():
    rms = simulate("RMS")
    edf = simulate("EDF")
    rms.to_latex(RESULTS / "problema1_4_rms_schedule_table.tex", index=False, caption="Cronograma RMS (0–1000 ms)")
    edf.to_latex(RESULTS / "problema1_6_edf_schedule_table.tex", index=False, caption="Cronograma EDF (0–1000 ms)")
    plot_gantt(rms, RESULTS / "problema1_4_rms_gantt.pdf", "Cronograma RMS (0–1000 ms)")
    plot_gantt(edf, RESULTS / "problema1_6_edf_gantt.pdf", "Cronograma EDF (0–1000 ms)")

# ----------------------
# 5. Test EDF
# ----------------------
def apartado5(U):
    tex = r"""\subsection*{5. Test de planificabilidad EDF}
Para EDF con $D_i = T_i$, la condición suficiente y necesaria es:
$$U \le 1$$
"""
    if U <= 1.0:
        tex += f"Dado que $U = {U:.6f} \\le 1$, el conjunto es planificable bajo EDF."
    else:
        tex += f"Dado que $U = {U:.6f} > 1$, el conjunto no es planificable bajo EDF."
    write_tex(RESULTS / "problema1_5_edf_test.tex", tex)

# ----------------------
# MAIN
# ----------------------
def main():
    print("Generando todos los apartados del Problema 1 (sin compilación LaTeX automática)...")
    U = apartado1()
    apartado2(U)
    apartado3()
    apartados_4y6()
    apartado5(U)
    print("Archivos .tex y .pdf generados en:", RESULTS)

if __name__ == "__main__":
    main()
