import json
import sys
import uuid
import urllib.error
import urllib.request

BASE = sys.argv[1].rstrip("/")
fallas = []


def llamar(metodo, ruta, datos=None):
    cuerpo = json.dumps(datos).encode() if datos else None
    req = urllib.request.Request(BASE + ruta, data=cuerpo, method=metodo,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def revisar(nombre, resultado, esperado, extra=True):
    ok = resultado[0] == esperado and extra
    print("OK   " if ok else "FALLA", nombre, resultado[0], resultado[1])
    if not ok:
        fallas.append(nombre)


id_ = "SMOKE-" + uuid.uuid4().hex[:8]
item = {"id": id_, "equipo": "Tablet", "responsable": "Alumno demo", "dias": 2}

revisar("health", llamar("GET", "/health"), 200)
revisar("alta", llamar("POST", "/prestamos", item), 201)
revisar("consulta", llamar("GET", "/prestamos/" + id_), 200)
revisar("duplicado", llamar("POST", "/prestamos", {**item, "equipo": "Proyector"}), 409)
despues = llamar("GET", "/prestamos/" + id_)
revisar("sin sobrescribir", despues, 200, despues[1] == item)
revisar("dias invalidos", llamar("POST", "/prestamos", {**item, "id": id_ + "-X", "dias": 8}), 400)
revisar("inexistente", llamar("GET", "/prestamos/NO-EXISTE"), 404)

sys.exit(1 if fallas else 0)