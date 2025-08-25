import pymysql
from flask import session

def conexion():
    try:
        return pymysql.connect(
            host='localhost',
            user='root',
            password='',
            db='salas_poo'
        )
    except Exception as ex:
        print(ex)

def agregar_usuario(nombre_usuario, correo, contraseña):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO usuarios (nombre_usuario, correo, contraseña) VALUES (%s, %s, %s)", (nombre_usuario, correo, contraseña))
        connection.commit()
    except Exception as ex:
        print(ex)

def agregar_usuario_admin(correo, contraseña):
    connection = conexion
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO admin (correo_admin, password_admin) VALUES (%s, %s)", ( correo, contraseña))
        connection.commit()
    except Exception as ex:
        print(ex)


def verificar_usurio_admin(correo, contraseña):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT correo_admin, password_admin FROM admin WHERE correo_admin = %s AND password_admin = %s", (correo, contraseña))
        datos_admin = cursor.fetchone()

        if datos_admin is None:
            return None

        if datos_admin:
            session["correo_admin"] = datos_admin[0]
            session["contraseña_admin"] = datos_admin[1]
            print("correo admin:", session["correo_admin"])
            print("contraseña: ", session["contraseña_admin"])

        print(session["id_admin"])

        cursor.close()
        print(datos_admin[0])
        print(datos_admin[1])
        return datos_admin

    except Exception as ex:
        print(ex)

def verificar_usurio(correo, contraseña):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT correo, contraseña FROM usuarios WHERE correo = %s AND contraseña = %s", (correo, contraseña))
        datos_usuario = cursor.fetchone()

        cursor.execute("SELECT id_usuario FROM usuarios WHERE correo = %s AND contraseña = %s", (correo, contraseña))
        id_usuario = cursor.fetchone()
        session["id_usuario"] = id_usuario[0]

        print(session["id_usuario"])

        cursor.close()
        print(datos_usuario[0])
        print(datos_usuario[1])
        return datos_usuario

    except Exception as ex:
        print(ex)


def reservas_usuario(id_usuario):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT id_sala, id_reserva, nombre_sala, dia, hora, cantidad_personas from reservas WHERE id_usuario = %s", (id_usuario,))
        reservas = cursor.fetchall()
        cursor.close()
        return reservas
    except Exception as ex:
        print(ex)

def eliminar_reserva(id_reserva):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM reservas WHERE id_reserva = %s", (id_reserva))
        connection.commit()
    except Exception as ex:
        print(ex)

def comprobar_reserva(id_reserva):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM reservas WHERE id_reserva = %s", (id_reserva))
        reserva = cursor.fetchone()
        connection.close()
        return reserva
    except Exception as ex:
        print(ex)

def agregar_salas(nombre_sala, cantidad_personas_maximo):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO salas (nombre_sala, cantidad_personas_maximo) VALUES (%s, %s)", (nombre_sala, cantidad_personas_maximo))
        connection.commit()
    except Exception as ex:
        print(ex)

def comprobar_sala(id_sala):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM salas WHERE id_reserva = %s", (id_sala))
        sala = cursor.fetchone()
        connection.close()
        return sala
    except Exception as ex:
        print(ex)

def obtener_salas():
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * from salas")
        salas = cursor.fetchall()
        cursor.close()
        return salas
    except Exception as ex:
        print(ex)



def eliminar_sala_db(id_sala):
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("DELETE FROM salas WHERE id_sala = %s", (id_sala))
        connection.commit()
    except Exception as ex:
        print(ex)

def obtener_usuario():
    connection = conexion()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
        cursor.close()
        return usuarios
    except Exception as ex:
        print(ex)