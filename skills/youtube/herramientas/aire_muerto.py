#!/usr/bin/env python3
"""aire_muerto.py - lista de cortes (EDL) a partir de una transcripción con tiempos.

    python3 aire_muerto.py transcripcion.srt            # o .vtt, o el .json de whisper
    python3 aire_muerto.py transcripcion.srt --piso 0.35 --json

Encuentra tres cosas y las imprime como una lista de cortes:
  SILENCIO  pausas entre frases más largas que el piso
  RELLENO   frases que son solo muletillas («eh», «este», «o sea», «um», «you know»)
  REPETIDO  una frase que se empezó de nuevo: la segunda toma del mismo inicio

LO QUE NO HACE. No corta el archivo. Imprime la lista, cuánto se quitaría y cuánto duraría el video,
y tú aplicas los cortes en tu editor. Aquí nada toca el video.

Adaptado de deadair.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import json, os, re, sys

SOLO_RELLENO = re.compile(
    r"^[\s,.¿?¡!-]*((um+|uh+|er+|ah+|eh+|mm+|so|okay|ok|right|yeah|like|anyway|basically|actually|"
    r"you know|i mean|let me see|hold on|este|esto|bueno|pues|o sea|entonces|vale|digamos|"
    r"básicamente|basicamente|a ver|déjame ver|dejame ver|cómo se dice|como se dice)[\s,.¿?¡!-]*)+$",
    re.I)


def leer_tiempo(s):
    s = s.strip().replace(",", ".")
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])


def cargar(ruta):
    crudo = open(ruta, encoding="utf-8", errors="replace").read()
    if ruta.endswith(".json"):
        d = json.loads(crudo)
        segs = d.get("segments", []) if isinstance(d, dict) else d
        return [(float(s["start"]), float(s["end"]), (s.get("text") or "").strip()) for s in segs]
    frases, actual = [], None
    for linea in crudo.splitlines():
        m = re.match(r"\s*(\d[\d:.,]+)\s*-->\s*(\d[\d:.,]+)", linea)
        if m:
            actual = [leer_tiempo(m.group(1)), leer_tiempo(m.group(2)), []]
            frases.append(actual)
        elif actual is not None and linea.strip() and not linea.strip().isdigit():
            actual[2].append(linea.strip())
    return [(a, b, " ".join(t)) for a, b, t in frases if t]


def normalizar(t):
    return re.sub(r"[^a-záéíóúüñ ]", "", t.lower()).split()


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    marca = "--piso" if "--piso" in a else "--floor" if "--floor" in a else None
    piso = float(a[a.index(marca) + 1]) if marca else 0.45
    a = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not a or not os.path.exists(a[0]):
        print(__doc__)
        sys.exit(1)
    frases = cargar(a[0])
    if not frases:
        print("no encontré frases: ¿es un srt, un vtt o un json de whisper?")
        sys.exit(1)
    dur = frases[-1][1]
    cortes = []
    for i, (s, e, t) in enumerate(frases):
        if SOLO_RELLENO.match(t):
            cortes.append({"tipo": "RELLENO", "inicio": s, "fin": e, "motivo": t.strip()[:48]})
        if i:
            pausa = s - frases[i - 1][1]
            if pausa > piso:
                deja = piso / 2  # se corta el MEDIO, para que ambos lados conserven un respiro
                cortes.append({"tipo": "SILENCIO", "inicio": round(frases[i - 1][1] + deja, 3),
                               "fin": round(s - deja, 3), "motivo": f"pausa de {pausa:.2f} s"})
        # Una frase reiniciada se compara con la última frase que fue HABLA. Compararla con la frase
        # anterior literal no detecta las tomas repetidas con un «eh» entre los dos intentos, que son
        # la mayoría.
        if t.strip() and not SOLO_RELLENO.match(t):
            j = i - 1
            while j >= 0 and (SOLO_RELLENO.match(frases[j][2]) or not frases[j][2].strip()):
                j -= 1
            if j >= 0:
                a1, b1 = normalizar(frases[j][2])[:5], normalizar(t)[:5]
                if len(a1) >= 3 and a1 == b1:
                    cortes.append({"tipo": "REPETIDO", "inicio": frases[j][0], "fin": frases[j][1],
                                   "motivo": f"se reinició «{' '.join(a1)}»"})
    cortes = [c for c in cortes if c["fin"] > c["inicio"]]
    cortes.sort(key=lambda c: c["inicio"])
    quitado = sum(c["fin"] - c["inicio"] for c in cortes)
    if como_json:
        print(json.dumps({"archivo": a[0], "duracion": dur, "cortes": cortes,
                          "quitado": round(quitado, 3), "resultado": round(dur - quitado, 3)},
                         ensure_ascii=False, indent=1))
        return
    print(f"\n  {a[0]}   {dur:.2f} s, {len(frases)} frases, piso de silencio {piso} s\n")
    for c in cortes:
        print(f"    {c['tipo']:<9} {c['inicio']:8.2f} → {c['fin']:8.2f}   {c['fin'] - c['inicio']:5.2f} s   {c['motivo']}")
    print(f"\n  {len(cortes)} cortes, {quitado:.2f} s menos, queda en {dur - quitado:.2f} s "
          f"({quitado / dur * 100:.1f} % más corto)\n")


if __name__ == "__main__":
    main()
