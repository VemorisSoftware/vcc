#!/usr/bin/env python3
"""titulo.py - revisa el par título + miniatura de un video de YouTube antes de publicar.

    python3 titulo.py --titulo "..." --miniatura "LA IA LO HIZO"
    python3 titulo.py titulos.txt            # uno por línea, ordenados
    python3 titulo.py --titulo "..." --json

La unidad es el par, no el título. Un título que repite el texto de la miniatura desperdicia la
mitad de lo que hace clic, y es el error más común que revisa.

Largo: YouTube corta cerca de 60 caracteres en la búsqueda de escritorio y cerca de 40 en el
inicio del celular. Se informan los dos porque fallan distinto: en escritorio se pierde el final;
en el celular se puede perder el tema.

Adaptado de title.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import json, os, re, sys

ESCRITORIO, CELULAR, MAXIMO = 60, 40, 100
VAGO = {
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
    "secret", "revolutionary", "mindblowing", "epic", "perfect", "complete", "everything",
    "increíble", "increible", "brutal", "loco", "enorme", "definitivo", "mejor", "poderoso",
    "secreto", "revolucionario", "épico", "epico", "perfecto", "completo", "todo", "impresionante",
}
VACIAS = {
    "the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your",
    "you", "my", "i", "this", "that", "it", "how", "what", "why",
    "el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del", "para", "a", "en", "y",
    "o", "es", "son", "con", "tu", "tus", "mi", "mis", "yo", "este", "esta", "esto", "eso", "lo",
    "cómo", "como", "qué", "que", "por", "se", "te", "al",
}


def palabras(t):
    return re.findall(r"[a-záéíóúüñ0-9']+", t.lower())


def revisar(titulo, miniatura=None):
    t = titulo.strip()
    n = len(t)
    problemas, bien = [], []
    if n > MAXIMO:
        problemas.append(("largo", f"{n} caracteres; el límite de YouTube es {MAXIMO}"))
    elif n > ESCRITORIO:
        problemas.append(("largo", f"{n} caracteres; la búsqueda de escritorio corta cerca de {ESCRITORIO}"))
    else:
        bien.append(f"{n} caracteres, dentro del corte de escritorio ({ESCRITORIO})")
    if n > CELULAR:
        cabeza = t[:CELULAR].rsplit(" ", 1)[0]
        problemas.append(("celular", f"en el celular se ve más o menos «{cabeza}…»; revisa que el tema sobreviva"))
    mayus = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(mayus) > 2:
        problemas.append(("gritos", f"{len(mayus)} palabras en mayúsculas; con más de dos parece spam"))
    elif mayus:
        bien.append(f"{len(mayus)} palabra en mayúsculas para dar énfasis")
    v = [w for w in palabras(t) if w in VAGO]
    if v:
        problemas.append(("vago", f"{', '.join(sorted(set(v)))}: cámbialo por un número, un nombre o una fecha"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums:
        bien.append(f"tiene una cifra concreta ({', '.join(nums[:3])})")
    else:
        problemas.append(("sin-cifra", "sin número, fecha ni nombre: es el arreglo más confiable"))
    if t.endswith("?"):
        bien.append("pregunta abierta en el título")
    frente = [w for w in palabras(t)[:3] if w not in VACIAS]
    if not frente:
        problemas.append(("inicio", "las tres primeras palabras son relleno; adelanta el tema"))
    if miniatura:
        tw, mw = set(palabras(t)) - VACIAS, set(palabras(miniatura)) - VACIAS
        repetidas = tw & mw
        if repetidas:
            problemas.append(("repite", f"la miniatura repite el título en: {', '.join(sorted(repetidas))}. "
                                        "La miniatura tiene que decir lo que el título no dice"))
        else:
            bien.append("título y miniatura usan palabras distintas")
        if len(palabras(miniatura)) > 4:
            problemas.append(("miniatura", f"{len(palabras(miniatura))} palabras en la miniatura; "
                                           "a tamaño de feed el máximo es tres"))
    puntaje = max(0, min(100, 100 - 14 * len(problemas) + 4 * len(bien)))
    return {"titulo": t, "caracteres": n, "puntaje": puntaje, "problemas": problemas, "bien": bien}


def mostrar(r):
    print(f"\n  «{r['titulo']}»")
    print(f"  {r['caracteres']} caracteres   puntaje {r['puntaje']}/100")
    for k, m in r["problemas"]:
        print(f"    ✗  {k:<11} {m}")
    for m in r["bien"]:
        print(f"    ✓              {m}")


def valor(a, *marcas):
    for m in marcas:
        if m in a:
            return a[a.index(m) + 1]
    return None


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    miniatura = valor(a, "--miniatura", "--thumb")
    titulo = valor(a, "--titulo", "--title")
    if titulo:
        filas = [revisar(titulo, miniatura)]
    elif a and os.path.exists(a[0]):
        filas = [revisar(l, miniatura) for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__)
        sys.exit(1)
    filas.sort(key=lambda r: -r["puntaje"])
    if como_json:
        print(json.dumps(filas, ensure_ascii=False, indent=1))
        return
    for r in filas:
        mostrar(r)
    print()


if __name__ == "__main__":
    main()
