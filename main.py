from flask import Flask, render_template, request
app = Flask(__name__)
PRECIO_TARRO = 9000

USUARIOS = {
        "juan": ("admin", "Bienvenido administrador juan"),
        "pepe": ("user", "Bienvenido usuario pepe"),
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    nombre = ""
    edad = None
    cantidad = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", 0))
        cantidad = int(request.form.get("cantidad", 0))

        total_sin_descuento = cantidad * PRECIO_TARRO
        if 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        elif edad > 30:
            porcentaje_descuento = 0.25
        else:
            porcentaje_descuento = 0.0

        descuento = total_sin_descuento * porcentaje_descuento
        total_pagar = total_sin_descuento - descuento

        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "descuento": descuento,
            "total_pagar": total_pagar,
        }
    return render_template(
    "ejercicio1.html",
    resultado=resultado,
    nombre=nombre,
    edad=edad,
    cantidad=cantidad,
)
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    nombre =""

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena")

        usuario_info = USUARIOS.get (nombre)
        if usuario_info and usuario_info[0] == contrasena:
            mensaje =usuario_info[1]
        else:
            mensaje = "Usuario o contraseña incorrectos"
    return render_template("ejercicio2.html", mensaje=mensaje, nombre=nombre)
if __name__ == "__main__":
    app.run(debug=True)