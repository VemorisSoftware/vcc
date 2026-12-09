#!/usr/bin/env python3
"""capitulos.py - capítulos de YouTube a partir de una transcripción con tiempos.

    python3 capitulos.py transcripcion.srt            # o .vtt / .json de whisper
    python3 capitulos.py transcripcion.srt --cantidad 8 --json

Imprime un bloque listo para pegar en la descripción. Revisa las reglas de YouTube en vez de
suponerlas: la lista empieza en 0:00, tiene al menos tres capítulos y cada uno dura 10 segundos o
más. Si una lista rompe cualquiera de las tres, YouTube no la convierte en capítulos y no avisa.

Los cortes salen de las pausas que realmente hiciste entre secciones, puntuadas por lo largo de la
pausa y por cuánto cambia el vocabulario antes y después. Es un borrador para retitular, no un
resumen.

Adaptado de chapters.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aire_muerto import cargar  # noqa: E402  (el mismo lector, una sola implementación)

VACIAS = set(
    # en
    "the a an of for to in on and or is are was were be been with this that it as at by from you "
    "your i my we our they them he she but so if then than there here what which who how when where "
    "why not no yes do does did just really very like about into over out up down can could will "
    "would should have has had get got make made go going went one two "
    # es
    "el la los las un una unos unas de del al a en y o u es son era fue ser sido con este esta esto "
    "ese esa eso como por para que qué se te me mi mis tu tus su sus lo le les nos yo tú él ella "
    "nosotros ellos pero si entonces más menos hay aquí ahí allá cuál cuando donde cómo no sí hacer "
    "hace hizo solo muy también ya bueno pues vamos ver tiene tengo tienen puede puedo uno dos".split())

MINIMO = 10.0


def claves(texto):
    return {w for w in re.findall(r"[a-záéíóúüñ']{4,}", texto.lower()) if w not in VACIAS}


def mmss(t):
    t = int(t)
    h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    marca = "--cantidad" if "--cantidad" in a else "--target" if "--target" in a else None
    cantidad = int(a[a.index(marca) + 1]) if marca else 7
    a = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not a or not os.path.exists(a[0]):
        print(__doc__)
        sys.exit(1)
    frases = cargar(a[0])
    if len(frases) < 6:
        print("muy pocas frases para dividir en capítulos")
        sys.exit(1)
    dur = frases[-1][1]
    candidatos = []
    for i in range(1, len(frases)):
        pausa = frases[i][0] - frases[i - 1][1]
        antes = " ".join(c[2] for c in frases[max(0, i - 12):i])
        despues = " ".join(c[2] for c in frases[i:i + 12])
        ka, kd = claves(antes), claves(despues)
        cambio = 1 - (len(ka & kd) / len(ka | kd)) if (ka | kd) else 0
        candidatos.append((pausa * 1.6 + cambio * 3.2, frases[i][0], i))
    candidatos.sort(reverse=True)
    elegidos = [0.0]
    for _, t, _i in candidatos:
        if len(elegidos) >= cantidad:
            break
        if all(abs(t - p) >= MINIMO for p in elegidos) and dur - t >= MINIMO:
            elegidos.append(t)
    elegidos.sort()
    capitulos = []
    for n, t in enumerate(elegidos):
        fin = elegidos[n + 1] if n + 1 < len(elegidos) else dur
        texto = " ".join(c[2] for c in frases if c[0] >= t and c[1] <= fin)
        kw = list(claves(texto))
        kw.sort(key=lambda w: -texto.lower().count(w))
        titulo = " ".join(w.capitalize() for w in kw[:3]) or "Sección"
        capitulos.append({"inicio": round(t, 2), "marca": mmss(t), "titulo_borrador": titulo,
                          "segundos": round(fin - t, 2)})
    valido = (len(capitulos) >= 3 and capitulos[0]["inicio"] == 0
              and all(c["segundos"] >= MINIMO for c in capitulos))
    if como_json:
        print(json.dumps({"valido": valido, "capitulos": capitulos}, ensure_ascii=False, indent=1))
        return
    print()
    for c in capitulos:
        print(f"  {c['marca']} {c['titulo_borrador']}")
    print(f"\n  {len(capitulos)} capítulos"
          + ("" if valido else "  -- NO VÁLIDO: YouTube pide 3 o más, el primero en 0:00 y 10 s mínimo cada uno"))
    print("  Retitula cada línea antes de pegar: son las palabras del tema, no tus palabras.\n")


if __name__ == "__main__":
    main()
