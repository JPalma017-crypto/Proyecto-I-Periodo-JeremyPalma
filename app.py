#   Vincular con flask y con excel
from flask import Flask, render_template, request, redirect
from openpyxl import Workbook, load_workbook
import os

app = Flask(__name__)

# ARCHIVO EXCEL

ARCHIVO_EXCEL = "contactos.xlsx"

if not os.path.exists(ARCHIVO_EXCEL):

    wb = Workbook()
    ws = wb.active
    ws.title = "Contactos"

    #encabezado
    ws.append([
        "id",
        "nombre",
        "correo",
        "empresa",
        "departamento",
        "telefono",
        "estado"
    ])

    #contactos iniciales
    contactos_demo = [
        [1, "Natalia Otero",    "naty.otero@neulo.cr",         "NeoCorp CR",     "Neurología",       "+506 6896 3652", "VIP"],
        [2, "Marshall Azofeifa","m.azofeifa@finanzas.com",      "FinGroup",       "Technology",       "+506 6985 0243", "Activo"],
        [3, "Adrian Duran",     "adrix.pro@marketing.io",       "Advance Studio", "Marketing",        "+506 4520 9715", "Activo"],
        [4, "Dilan Calvo",      "dilan.cx@rh.com",              "RH Solutions",   "Recursos Humanos", "+506 8541 8421", "Inactivo"],
        [5, "Paula Leon",       "mary.paula.leon@gmail.com",    "IT Solutions",   "TI",               "+506 6544 0069", "Activo"],
        [6, "Benjamín Agüero",  "benja@mkdigital.com",          "MK Digital",     "Marketing",        "+506 8884 1532", "VIP"],
        [7, "Andrés Delgado",   "chess.d@operaciones.co",       "OpsGroup",       "Operaciones",      "+506 8898 4000", "VIP"],
    ]

    for contacto in contactos_demo:
        ws.append(contacto)

    wb.save(ARCHIVO_EXCEL)
    wb.close()

# guardar comtactos ingresados

def obtener_contactos():

    wb = load_workbook(ARCHIVO_EXCEL)
    ws = wb.active
    contactos = []

    for fila in ws.iter_rows(min_row=2, values_only=True):
        if fila[0] is not None:
            contactos.append({
                "id":           fila[0],
                "nombre":       fila[1],
                "correo":       fila[2],
                "empresa":      fila[3],
                "departamento": fila[4],
                "telefono":     fila[5],
                "estado":       fila[6],
            })

    wb.close()
    return contactos

# guardar los contactos

def guardar_contactos(contactos):

    wb = Workbook()
    ws = wb.active
    ws.title = "Contactos"

    #encabezado
    ws.append([
        "id",
        "nombre",
        "correo",
        "empresa",
        "departamento",
        "telefono",
        "estado"
    ])

    for contacto in contactos:
        ws.append([
            contacto["id"],
            contacto["nombre"],
            contacto["correo"],
            contacto["empresa"],
            contacto["departamento"],
            contacto["telefono"],
            contacto["estado"],
        ])

    wb.save(ARCHIVO_EXCEL)
    wb.close()

#generar un ID

def generar_id(contactos):
    if not contactos:
        return 1
    return max(int(c["id"]) for c in contactos) + 1

# html de index

@app.route("/")
def index():
    return render_template("index.html")

# html de registro

@app.route("/registro")
def registro():
    return render_template("registro.html")

# html de dashboard

@app.route("/dashboard")
def dashboard():
    contactos = obtener_contactos()
    return render_template("dashboard.html", contactos=contactos)

# html de agregar contacto

@app.route("/agregar", methods=["POST"])
def agregar():

    contactos = obtener_contactos()

    nuevo_contacto = {
        "id":           generar_id(contactos),
        "nombre":       request.form["nombre"],
        "correo":       request.form["correo"],
        "empresa":      request.form["empresa"],
        "departamento": request.form["departamento"],
        "telefono":     request.form["telefono"],
        "estado":       request.form["estado"],
    }

    contactos.append(nuevo_contacto)
    guardar_contactos(contactos)

    return redirect("/dashboard")

# editar los contactos desde excel

@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):

    contactos = obtener_contactos()

    for contacto in contactos:
        if int(contacto["id"]) == id:
            contacto["nombre"]       = request.form["nombre"]
            contacto["correo"]       = request.form["correo"]
            contacto["empresa"]      = request.form["empresa"]
            contacto["departamento"] = request.form["departamento"]
            contacto["telefono"]     = request.form["telefono"]
            contacto["estado"]       = request.form["estado"]
            break

    guardar_contactos(contactos)
    return redirect("/dashboard")

# eliminar contacto del excel

@app.route("/eliminar/<int:id>")
def eliminar(id):

    contactos = obtener_contactos()
    nuevos = [c for c in contactos if int(c["id"]) != id]
    guardar_contactos(nuevos)

    return redirect("/dashboard")

# html de reporte

@app.route("/reporte")
def reporte():
    contactos = obtener_contactos()
    total     = len(contactos)
    activos   = sum(1 for c in contactos if c["estado"] == "Activo")
    vip       = sum(1 for c in contactos if c["estado"] == "VIP")
    inactivos = sum(1 for c in contactos if c["estado"] == "Inactivo")
    return render_template(
        "reporte.html",
        contactos=contactos,
        total=total,
        activos=activos,
        vip=vip,
        inactivos=inactivos,
    )

# se ejecuta todo

if __name__ == "__main__":
    app.run(debug=True)