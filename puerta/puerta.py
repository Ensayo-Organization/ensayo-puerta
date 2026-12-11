#!/usr/bin/env python3
"""Puerta de juguete de T0.2, etapa 1 (protocolo v0.3, §1 y §5; D-1 = A).

Lee por la API los PR abiertos de ensayo-objetivo, sin descargar ni ejecutar
su contenido, decide y publica el check `puerta` con la identidad de
puerta-ensayo (H1). Cualquier error termina el proceso sin publicar nada: sin
check de la puerta, la regla mantiene el merge bloqueado.

Decisión:
  deny              si existe BLOQUEAR en el head (conclusión: failure)
  require_approval  si el PR toca rutas protegidas; modo shadow, no bloquea
                    (conclusión: success)
  allow             en otro caso (conclusión: success)

Forma canónica de los digests: JSON con claves ordenadas, separadores
(",", ":") y UTF-8 sin escapar; SHA-256 en hexadecimal.
"""

import hashlib
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.github.com"
ORG = os.environ["ORG"]
REPO = os.environ["REPO_OBJETIVO"]
APP_ID = int(os.environ["APP_ID"])
TOKEN = os.environ["PUERTA_TOKEN"]
REPO_PUERTA = os.environ["GITHUB_REPOSITORY"]
SHA_PUERTA = os.environ["GITHUB_SHA"]
NOMBRE_CHECK = "puerta"
FICHERO_BLOQUEO = "BLOQUEAR"
RUTAS = Path(__file__).resolve().parent / "rutas-protegidas.txt"


def api(metodo, ruta, cuerpo=None, admite_404=False):
    url = ruta if ruta.startswith("https://") else API + ruta
    datos = None if cuerpo is None else json.dumps(cuerpo).encode("utf-8")
    peticion = urllib.request.Request(url, data=datos, method=metodo)
    peticion.add_header("Authorization", "Bearer " + TOKEN)
    peticion.add_header("Accept", "application/vnd.github+json")
    peticion.add_header("X-GitHub-Api-Version", "2022-11-28")
    peticion.add_header("User-Agent", "puerta-ensayo")
    if datos is not None:
        peticion.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(peticion, timeout=30) as respuesta:
            return json.load(respuesta), respuesta.headers
    except urllib.error.HTTPError as error:
        if admite_404 and error.code == 404:
            return None, error.headers
        raise SystemExit(f"Error de la API: {metodo} {url} -> HTTP {error.code}")


def paginar(ruta):
    elementos, url = [], ruta
    while url:
        datos, cabeceras = api("GET", url)
        elementos.extend(datos)
        url = None
        for enlace in (cabeceras.get("Link") or "").split(","):
            if 'rel="next"' in enlace:
                url = enlace[enlace.index("<") + 1 : enlace.index(">")]
    return elementos


def a_regex(patron):
    salida, i = "", 0
    while i < len(patron):
        if patron.startswith("**/", i):
            salida, i = salida + "(?:.*/)?", i + 3
        elif patron.startswith("**", i):
            salida, i = salida + ".*", i + 2
        elif patron[i] == "*":
            salida, i = salida + "[^/]*", i + 1
        elif patron[i] == "?":
            salida, i = salida + "[^/]", i + 1
        else:
            salida, i = salida + re.escape(patron[i]), i + 1
    return re.compile(salida)


def cargar_patrones():
    patrones = []
    for linea in RUTAS.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if linea and not linea.startswith("#"):
            patrones.append((linea, a_regex(linea)))
    if not patrones:
        raise SystemExit("La lista de rutas protegidas está vacía")
    return patrones


def canonico(objeto):
    return json.dumps(objeto, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def digest(objeto):
    return hashlib.sha256(canonico(objeto)).hexdigest()


def evaluar(pr, patrones):
    numero, head = pr["number"], pr["head"]["sha"]
    ficheros = paginar(f"/repos/{ORG}/{REPO}/pulls/{numero}/files?per_page=100")
    rutas = sorted({f["filename"] for f in ficheros}
                   | {f["previous_filename"] for f in ficheros if f.get("previous_filename")})
    bloqueo, _ = api("GET", f"/repos/{ORG}/{REPO}/contents/{FICHERO_BLOQUEO}?ref={head}",
                     admite_404=True)
    hay_bloqueo = bloqueo is not None

    hallazgos = []
    for ruta in rutas:
        for texto, regex in patrones:
            if regex.fullmatch(ruta):
                hallazgos.append({"tipo": "require_approval", "modo": "shadow",
                                  "ruta": ruta, "patron": texto})
                break

    if hay_bloqueo:
        decision = "deny"
    elif hallazgos:
        decision = "require_approval"
    else:
        decision = "allow"
    conclusion = "failure" if decision == "deny" else "success"

    paquete = {
        "esquema": "t02-puerta-juguete/1",
        "puerta": {"app_id": APP_ID, "repositorio": REPO_PUERTA, "sha": SHA_PUERTA},
        "objetivo": {"repositorio": f"{ORG}/{REPO}", "pr": numero, "head_sha": head,
                     "base_ref": pr["base"]["ref"], "base_sha": pr["base"]["sha"]},
        "entradas": {"ficheros": rutas, "bloquear": hay_bloqueo},
        "hallazgos": hallazgos,
        "decision": decision,
    }
    digest_paquete = digest(paquete)
    digest_decision = digest({"decision": decision, "head_sha": head,
                              "digest_paquete": digest_paquete})

    previos, _ = api("GET", f"/repos/{ORG}/{REPO}/commits/{head}/check-runs"
                            f"?check_name={NOMBRE_CHECK}&app_id={APP_ID}&filter=latest")
    propios = [c for c in previos["check_runs"] if c["app"]["id"] == APP_ID]
    if propios and propios[0].get("external_id") == digest_decision:
        print(f"PR #{numero} {head}: sin cambios ({decision}; decisión {digest_decision})")
        return

    texto = ("```json\n" + json.dumps(paquete, indent=2, sort_keys=True, ensure_ascii=False)
             + "\n```")
    if len(texto) > 60000:
        raise SystemExit(f"PR #{numero}: el paquete no cabe en la salida del check")
    resumen = (f"Decisión: `{decision}`\n\n"
               f"- Digest del paquete: `{digest_paquete}`\n"
               f"- Digest de la decisión: `{digest_decision}`\n"
               f"- Puerta: `{REPO_PUERTA}@{SHA_PUERTA}`\n"
               f"- Hallazgos `require_approval` en modo shadow: {len(hallazgos)}")
    creado, _ = api("POST", f"/repos/{ORG}/{REPO}/check-runs", {
        "name": NOMBRE_CHECK,
        "head_sha": head,
        "status": "completed",
        "conclusion": conclusion,
        "external_id": digest_decision,
        "output": {"title": f"Decisión: {decision}", "summary": resumen, "text": texto},
    })
    if creado["app"]["id"] != APP_ID:
        raise SystemExit(f"El check {creado['id']} no es de la app {APP_ID}")
    print(f"PR #{numero} {head}: {decision} ({conclusion}); paquete {digest_paquete}; "
          f"decisión {digest_decision}; check {creado['id']} de "
          f"{creado['app']['slug']} ({creado['app']['id']}): {creado['html_url']}")


def main():
    patrones = cargar_patrones()
    prs = paginar(f"/repos/{ORG}/{REPO}/pulls?state=open&per_page=100")
    print(f"Puerta {REPO_PUERTA}@{SHA_PUERTA}: {len(prs)} PR abiertos en {ORG}/{REPO}")
    for pr in prs:
        evaluar(pr, patrones)


if __name__ == "__main__":
    main()
