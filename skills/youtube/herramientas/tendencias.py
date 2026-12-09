#!/usr/bin/env python3
"""tendencias.py - ordena videos por cuánto superaron a SU PROPIO canal y nombra la fórmula.

    python3 tendencias.py videos.json
    python3 tendencias.py videos.json --min 2.0 --json

La entrada es una lista que juntaste, un objeto por video:

    [{"channel":"Un canal","title":"...","views":412000,"url":"...","duration":613}, ...]

(También acepta "canal", "titulo" y "vistas".)

Las vistas a secas ordenan el tamaño del canal, no las ideas. 400 mil vistas en un canal de 2
millones es un martes cualquiera; 400 mil en un canal cuya mediana es 30 mil es lo que vale la
pena estudiar. Por eso cada video se mide como MÚLTIPLO DE LA MEDIANA DE SU CANAL, y para eso hacen
falta al menos cuatro videos por canal: la herramienta lo dice en vez de ordenar ruido.

La fórmula sale de ganchos.json y se compara con el TÍTULO. Es un juicio sobre las palabras, no una
afirmación sobre por qué funcionó el video.

Adaptado de swipe.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import json, os, re, statistics, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(AQUI, "ganchos.json"), encoding="utf-8"))["ganchos"]


def clasificar(titulo):
    puntos = []
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, titulo, re.I))
        if n:
            puntos.append((n, f["nombre"]))
    puntos.sort(reverse=True)
    return puntos[0][1] if puntos else "Sin clasificar"


def campo(v, *nombres, defecto=None):
    for n in nombres:
        if n in v and v[n] is not None:
            return v[n]
    return defecto


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    minimo = float(a[a.index("--min") + 1]) if "--min" in a else 1.5
    archivos = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not archivos or not os.path.exists(archivos[0]):
        print(__doc__)
        sys.exit(1)
    filas = json.load(open(archivos[0], encoding="utf-8"))
    if isinstance(filas, dict):
        filas = filas.get("videos", [])
    por = {}
    for r in filas:
        por.setdefault(campo(r, "channel", "canal", defecto="?"), []).append(r)
    salida, flacos = [], []
    for canal, vids in por.items():
        vistas = [float(campo(v, "views", "vistas", defecto=0) or 0) for v in vids]
        med = statistics.median(vistas) if vistas else 0
        if len(vids) < 4:
            flacos.append((canal, len(vids)))
            continue
        for v, n in zip(vids, vistas):
            titulo = campo(v, "title", "titulo", defecto="")
            salida.append({"canal": canal, "titulo": titulo, "vistas": int(n), "mediana": int(med),
                           "multiplo": round(n / med, 2) if med else 0,
                           "formula": clasificar(titulo), "url": campo(v, "url", defecto="")})
    salida = [r for r in salida if r["multiplo"] >= minimo]
    salida.sort(key=lambda r: -r["multiplo"])
    if como_json:
        print(json.dumps({"destacados": salida, "canales_con_pocos_videos": flacos},
                         ensure_ascii=False, indent=1))
        return
    print(f"\n  {len(filas)} videos de {len(por)} canales; destacados desde {minimo}x\n")
    for r in salida[:25]:
        print(f"    {r['multiplo']:5.2f}x  {r['vistas']:>9,}  vs mediana {r['mediana']:>9,}   "
              f"{r['canal'][:22]:<22} {r['titulo'][:52]}")
        print(f"            {r['formula']}")
    if not salida:
        print("    nada superó el umbral: junta más videos por canal o baja --min")
    if flacos:
        print(f"\n  omití {len(flacos)} canal(es) con menos de 4 videos: la mediana de uno o dos")
        print("  videos no es una mediana. " + ", ".join(f"{c} ({n})" for c, n in flacos[:6]))
    cuenta = {}
    for r in salida:
        cuenta[r["formula"]] = cuenta.get(r["formula"], 0) + 1
    if cuenta:
        print("\n  fórmulas entre los destacados")
        for f, n in sorted(cuenta.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {f}")
    print()


if __name__ == "__main__":
    main()
