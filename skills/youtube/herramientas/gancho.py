#!/usr/bin/env python3
"""gancho.py - puntúa un gancho de YouTube antes de gastar una toma en él (español e inglés).

Cinco propiedades de 0 a 100 y un veredicto que es 60 % el promedio y 40 % la más débil. Pesar la
más débil es a propósito: un gancho con cuatro propiedades fuertes y una muerta pierde gente justo
en la muerta, y el promedio lo esconde.

    python3 gancho.py ganchos.txt            # un gancho por línea, ordenados
    python3 gancho.py --gancho "una línea"   # puntúa uno solo
    python3 gancho.py --json ganchos.txt     # salida JSON

LO QUE PUEDE Y NO PUEDE DECIRTE. Separa bien un gancho mal hecho de uno real, pero casi no separa
los éxitos de un creador de sus fracasos. Un puntaje bajo es una razón para mirar de nuevo; un
puntaje alto nunca es una promesa.

Adaptado de hookscore.py de youtube-agent-skill (Jake Schincariol, MIT). Ver AVISO-TERCEROS.md.
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(AQUI, "ganchos.json"), encoding="utf-8"))["ganchos"]

RELLENO = {
    # en
    "basically", "actually", "literally", "just", "really", "very", "so", "kind", "sort", "like",
    "guys", "hey", "welcome", "today", "video", "subscribe", "channel",
    # es
    "básicamente", "literalmente", "realmente", "solo", "muy", "bueno", "pues", "entonces", "hola",
    "bienvenidos", "bienvenidas", "hoy", "suscríbete", "suscribete", "canal", "chicos", "gente",
}
VAGO = {
    # en
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "game", "changer", "secret",
    "powerful", "ultimate", "best", "revolutionary", "mind", "blowing", "unbelievable",
    # es
    "increíble", "increible", "brutal", "loco", "locura", "enorme", "masivo", "secreto", "poderoso",
    "definitivo", "mejor", "revolucionario", "impresionante", "épico", "epico", "alucinante",
}
CONCRETO = re.compile(
    r"\b(\d[\d,.]*\s?(%|k|m|x|s|h)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year|segundo|"
    r"minuto|hora|día|dia|semana|mes|año)s?)\b", re.I)
TU = re.compile(r"\b(you|your|you're|youre|yourself|tú|tu|tus|te|ti|contigo|usted)\b", re.I)
RIESGO = re.compile(
    r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead|"
    r"pierdes|perder|perdiste|desperdicias|renuncias|fallas|fracasas|cuesta|riesgo|antes|deja|"
    r"nunca|muere|mueren|muerto)\b", re.I)
CURIOSIDAD = re.compile(
    r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually|por qué|"
    r"porqué|cómo|como|qué|cuál|cual|hasta|antes|pero|nadie|casi|excepto|razón|razon|motivo)\b",
    re.I)
CIERRA = re.compile(r"\b(because|so that|which means|porque|así que|lo que significa)\b", re.I)


def palabras(t):
    return re.findall(r"[a-záéíóúüñ0-9'%$.]+", t.lower())


def especificidad(t):
    w = palabras(t)
    if not w:
        return 0
    nums = len(CONCRETO.findall(t))
    vago = sum(1 for x in w if x in VAGO)
    relleno = sum(1 for x in w if x in RELLENO)
    s = 34 + nums * 22 - vago * 16 - relleno * 5
    # nombres propios que no están al inicio se leen como cosas con nombre
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))


def a_ti(t):
    n = len(TU.findall(t))
    primero = 30 if TU.search(" ".join(t.split()[:6])) else 0
    return max(0, min(100, 26 + n * 20 + primero))


def en_juego(t):
    n = len(RIESGO.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETO.search(t) else 0)))


def curiosidad(t):
    n = len(CURIOSIDAD.findall(t))
    p = 18 if t.strip().endswith("?") else 0
    # un gancho que se responde solo no deja ninguna pregunta abierta
    cerrado = -18 if CIERRA.search(t) else 0
    return max(0, min(100, 24 + n * 17 + p + cerrado))


def brevedad(t):
    n = len(palabras(t))
    if n == 0:
        return 0
    # 9 a 24 palabras: lo que cabe hablado en unos 10 segundos a ~150 palabras por minuto
    if 9 <= n <= 24:
        return 100
    if n < 9:
        return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)


PROPS = [("ESPECÍFICO", especificidad), ("A TI", a_ti), ("EN JUEGO", en_juego),
         ("CURIOSIDAD", curiosidad), ("BREVEDAD", brevedad)]

ARREGLO = {
    "ESPECÍFICO": "cambia un adjetivo por un número, un nombre o una fecha",
    "A TI": "di «tú» (o «you») en las primeras seis palabras",
    "EN JUEGO": "di cuánto le cuesta seguir haciéndolo como ahora",
    "CURIOSIDAD": "corta la mitad de la frase que se responde sola",
    "BREVEDAD": "de 9 a 24 palabras. Léelo en voz alta y para donde se te acabe el aire",
}


def clasificar(t):
    mejor, aciertos = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > aciertos:
            mejor, aciertos = f, n
    return (mejor["nombre"] if mejor else "Sin clasificar"), aciertos


def puntuar(t):
    partes = {n: fn(t) for n, fn in PROPS}
    vals = list(partes.values())
    veredicto = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    nombre, aciertos = clasificar(t)
    return partes, veredicto, nombre, aciertos


def banda(v):
    return "FUERTE" if v >= 72 else "SIRVE" if v >= 55 else "DÉBIL"


def informe(t, partes, veredicto, nombre, aciertos):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in partes.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VEREDICTO':<12} {veredicto:3d}  {banda(veredicto)}")
    if aciertos:
        print(f"    fórmula      {nombre}  ({aciertos} {'patrón' if aciertos == 1 else 'patrones'})")
    else:
        print("    fórmula      ninguna (suele ser un resumen, no un gancho)")
    bajo = min(partes, key=partes.get)
    print(f"    más débil    {bajo}: {ARREGLO[bajo]}")


def main():
    a = sys.argv[1:]
    como_json = "--json" in a
    a = [x for x in a if x != "--json"]
    marca = "--gancho" if "--gancho" in a else "--hook" if "--hook" in a else None
    if marca:
        lineas = [a[a.index(marca) + 1]]
    elif a and os.path.exists(a[0]):
        lineas = [l for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__)
        sys.exit(1 if not a else 0)
    salida = []
    for t in lineas:
        partes, veredicto, nombre, aciertos = puntuar(t)
        salida.append({"gancho": t.strip(), "propiedades": partes, "veredicto": veredicto,
                       "banda": banda(veredicto), "formula": nombre, "aciertos": aciertos})
    salida.sort(key=lambda r: -r["veredicto"])
    if como_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "aciertos"} for r in salida],
                         ensure_ascii=False, indent=1))
        return
    for r in salida:
        informe(r["gancho"], r["propiedades"], r["veredicto"], r["formula"], r["aciertos"])
    if len(salida) > 1:
        print(f"\n  ganador: {salida[0]['gancho']}  ({salida[0]['veredicto']}, {salida[0]['banda']})\n")


if __name__ == "__main__":
    main()
