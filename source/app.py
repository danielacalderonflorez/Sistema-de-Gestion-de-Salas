from flask import Flask, render_template, url_for, request, redirect, session
from jinja2 import TemplateNotFound
from utils.logger import Logger
import traceback
from services.registro_usuario import registrar_usuario, iniciar_sesion, obtener_usuarios_creados
from services.reservas import reservas_usuario, cancelar_reservas, obtener_reservas_usuario
from services.crud_salas import registrar_salas, eliminar_sala_de_la_bd, obtener_salas_creadas
from services.inicio_admin import registrar_usuario_admin, iniciar_sesion_admin
from database.database import conexion

app = Flask(__name__)

app.secret_key = "key" 

@app.route("/")
def elegir():
    return render_template('elegir.html')


@app.route("/registrarse", methods = ["POST"])
def index():
    if request.method == "POST":
            nombre_usuario = request.form["Nombre"]
            correo = request.form["Correo"]
            contraseña = request.form["pasword"]
            registrar_usuario(nombre_usuario, correo, contraseña)
            print("Se registró correctamente")
            return render_template('formulario.html')
    try:
        return render_template('index.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/usuarios")
def usuarios():
    return render_template("formulario.html")

@app.route("/administradores")
def administradores():
    usuarios = obtener_usuarios_creados()
    salas = obtener_salas_creadas()
    return render_template("index_admin.html", usuarios = usuarios, salas = salas)

@app.route("/iniciar_sesion", methods = ["POST", "GET"])
def login():
    correo = request.form["Correo"]
    contraseña = request.form["pasword"]
    info = iniciar_sesion(correo, contraseña)
    if info:
        session["correo"] = info[0]
        return render_template("index.html")
    else:
        print("no se pudo iniciar sesion")
        return render_template("formulario.html")

@app.route("/registrarse_admin", methods = ["POST"])
def index_admin():
    if request.method == "POST":
            correo = request.form["Correo"]
            contraseña = request.form["pasword"]
            registrar_usuario_admin(correo, contraseña)
            print("Se registró correctamente")
            return render_template('formulario.html')
    try:
        return render_template('index.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/iniciar_sesion_admin", methods=["POST", "GET"])
def login_admin():
    if request.method == "POST":
        correo = request.form["Correo"]
        contraseña = request.form["pasword"]  # Asegúrate de que el input del formulario se llama exactamente así
        info = iniciar_sesion_admin(correo, contraseña)
        print("Resultado de iniciar_sesion_admin:", info)  # Línea de depuración útil

        if info:
            session["correo_admin"] = info[0]
            usuarios = obtener_usuarios_creados()
            salas = obtener_salas_creadas()
            return render_template("index_admin.html", usuarios=usuarios, salas=salas)
        else:
            print("No se pudo iniciar sesión")
            return render_template("formulario.html")
    else:
        return render_template("formulario.html")

@app.route("/formulario_admin")
def formulario_admin():
    try:
        return render_template('form.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/visualizar_reservas")   
def ver_las_reservas():
    id_usuario = session.get("id_usuario")
    reservas = obtener_reservas_usuario(id_usuario)
    return render_template("visualizar.html", reservas = reservas)

@app.route("/eliminar/<int:id_reserva>")
def cancelar_reserva(id_reserva):
    id_usuario = session.get("id_usuario")
    cancelar_reservas(id_reserva)
    reservas = obtener_reservas_usuario(id_usuario)
    return render_template("visualizar.html", reservas = reservas)

@app.route("/logout")
def logout():
    try:
        return render_template('elegir.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "Fallo al cerrar sesion"

@app.route("/1")
def Sala1():
    try:
        return render_template('Sala1.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/2")
def Sala2():
    try:
        return render_template('Sala2.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/3")
def Sala3():
    try:
        return render_template('Sala3.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/4")
def Sala4():
    try:
        return render_template('Sala4.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/5")
def Sala5():
    try:
        return render_template('Sala5.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/6")
def Sala6():
    try:
        return render_template('Sala6.html')
    except Exception as ex:
        Logger.add_to_log("error", str(ex))
        Logger.add_to_log("error", traceback.format_exc())
        return "No se encontro el archivo"

@app.route("/<int:sala_id>", methods = ["POST", "GET"])
def reservar_sala(sala_id):
    if request.method == "POST":
        dias = request.form.getlist("dias[]")
        horas = request.form.getlist("horas[]")
        cantidad = request.form["cantidad_personas"]
        id_usuario = session.get("id_admin")

    connection = conexion()
    cursor = connection.cursor()

    try:
        for dia in dias:
            for hora in horas:
                cursor.execute("INSERT INTO reservas (id_sala, dia, hora, cantidad_personas, id_usuario) VALUES (%s, %s, %s, %s, %s)", (sala_id, dia, hora, cantidad, id_usuario))

                connection.commit()

    except Exception as ex:
        print(ex)

    return render_template("index.html")
    


@app.route("/formulario_registro_salas", methods = ["GET"])
def formulario_registro_salas():
    return render_template("registrar_sala.html")

@app.route("/registrar_salas", methods = ["POST"])
def crear_salas():
    if request.method == "POST":
        nombre_sala = request.form["nombre_sala"]
        cantidad_personas = request.form["cantidad_personas"]
        registrar_salas(nombre_sala, cantidad_personas)
        print("la sala se ha registrado")
        salas = obtener_salas_creadas()
        return redirect(url_for("ver_las_salas_registradas"))

@app.route("/ver_salas")
def ver_las_salas_registradas():
    salas = obtener_salas_creadas()
    return render_template("ver_sala.html", salas = salas)

@app.route("/eliminar_sala/<int:id_sala>")
def eliminar_sala(id_sala):
    eliminar_sala_de_la_bd(id_sala)
    salas = obtener_salas_creadas()
    return render_template("ver_sala.html", salas = salas)


if __name__ == '__main__':
    app.run(debug=True)
