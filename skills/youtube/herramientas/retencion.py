#!/usr/bin/env python3
"""retencion.py - lee la exportación de retención de YouTube Studio y encuentra dónde se va la gente.

    python3 retencion.py retencion.csv
    python3 retencion.py retencion.csv --duracion 600
    python3 retencion.py retencion.csv --transcripcion transcripcion.srt   # qué decías en cada caída
    python3 retencion.py retencion.csv --json

El archivo sale de Studio: Estadísticas → un video → Interacción → gráfico de retención de la
audiencia → icono de descarga → «Retención de la audiencia». Son dos columnas: la posición
(porcentaje o segundos) y el porcentaje que sigue mirando.

Informa tres cosas, porque son tres problemas distintos con arreglos distintos:
  FUGA DEL GANCHO  lo que perdiste en los primeros 30 segundos
  CAÍDAS           bajadas bruscas puntuales: un momento concreto en que la gente se fue
  DESLIZ           la pérdida constante a lo largo del medio

Con --transcripcion imprime qué estabas diciendo en cada caída, que es lo que vuelve útil el informe.

Adaptado de retention.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import csv, json, os, sys


def cargar_csv(ruta):
    filas = []
    with open(ruta, newline="", encoding="utf-8-sig", errors="replace") as fh:
        for r in csv.reader(fh):
            nums = []
            for c in r:
                c = c.strip().replace("%", "")
                # admite 12,5 (coma decimal) y 1,234 (separador de miles)
                if c.count(",") == 1 and "." not in c and len(c.split(",")[1]) != 3:
                    c = c.replace(",", ".")
                else:
                    c = c.replace(",", "")
                try:
                    nums.append(float(c))
                except ValueError:
                    nums.append(None)
            vals = [n for n in nums if n is not None]
            if len(vals) >= 2:
                filas.append((vals[0], vals[1]))
    return filas


def valor(a, *marcas):
    for m in marcas:
        if m in a:
            return a[a.index(m) + 1]
    return None


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    tr = valor(a, "--transcripcion", "--transcript")
    dur_txt = valor(a, "--duracion", "--duration")
    archivos = [x for x in a if not x.startswith("--") and x not in (tr, dur_txt)]
    if not archivos or not os.path.exists(archivos[0]):
        print(__doc__)
        sys.exit(1)
    filas = cargar_csv(archivos[0])
    if len(filas) < 8:
        print("no pude leer al menos 8 puntos de ese csv")
        sys.exit(1)
    xs = [r[0] for r in filas]
    ys = [r[1] for r in filas]
    eje_pct = max(xs) <= 100.5
    dur = float(dur_txt) if dur_txt else None

    def en_seg(x):
        return (x / 100.0 * dur) if (eje_pct and dur) else x

    inicio = ys[0] or 100.0
    # GANCHO: los primeros 30 s, o el primer 10 % si el eje es porcentaje y no hay duración
    corte = 30.0 if not eje_pct else (30.0 / dur * 100 if dur else 10.0)
    fin_gancho = min((y for x, y in filas if x <= corte), default=inicio)
    fuga = inicio - fin_gancho
    bajadas = []
    for i in range(1, len(filas)):
        d = ys[i - 1] - ys[i]
        tramo = xs[i] - xs[i - 1] or 1
        bajadas.append((d / tramo, xs[i - 1], xs[i], d))
    bajadas.sort(reverse=True)
    caidas = [{"desde": round(a1, 2), "hasta": round(b1, 2), "perdido": round(d, 2),
               "segundo": round(en_seg(a1), 1) if (not eje_pct or dur) else None}
              for _, a1, b1, d in bajadas[:5] if d > 0.8]
    medio = [r[0] for r in bajadas if r[1] > corte]
    desliz = sum(medio) / len(medio) if medio else 0
    dicho = {}
    if tr and os.path.exists(tr):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from aire_muerto import cargar
        frases = cargar(tr)
        for c in caidas:
            if c["segundo"] is None:
                continue
            t = c["segundo"]
            cerca = [q[2] for q in frases if q[0] <= t + 4 and q[1] >= t - 4]
            dicho[str(c["desde"])] = " ".join(cerca)[:140]
    salida = {"puntos": len(filas), "inicio": inicio, "fuga_gancho": round(fuga, 2),
              "final": ys[-1], "caidas": caidas, "desliz_por_unidad": round(desliz, 3), "dicho": dicho}
    if como_json:
        print(json.dumps(salida, ensure_ascii=False, indent=1))
        return
    print(f"\n  {archivos[0]}   {len(filas)} puntos   {ys[0]:.1f} % → {ys[-1]:.1f} %\n")
    estado = "sana" if fuga < 25 else "con fuga" if fuga < 40 else "grave"
    print(f"  FUGA DEL GANCHO  {fuga:.1f} % perdido al inicio   [{estado}]")
    print("                   bajo 25 es sano. Arregla la primera frase antes que cualquier otra cosa.\n")
    print("  CAÍDAS           los momentos en que la gente se fue")
    for c in caidas:
        donde = f"{c['segundo']:.0f} s" if c["segundo"] is not None else f"{c['desde']}"
        extra = f"   «{dicho.get(str(c['desde']), '')}»" if dicho else ""
        print(f"    -{c['perdido']:5.1f} %  en {donde:>8}{extra}")
    if not caidas:
        print("    ninguna mayor a 0,8 %: la pérdida es desliz, no momentos puntuales")
    print(f"\n  DESLIZ           {desliz:.3f} % por unidad a lo largo del medio")
    print("                   un desliz parejo es ritmo, no contenido. Corta el medio; no lo reescribas.\n")


if __name__ == "__main__":
    main()
