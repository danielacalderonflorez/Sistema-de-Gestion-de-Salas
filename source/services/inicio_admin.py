from database.database import agregar_usuario_admin, verificar_usurio_admin
from models import clase_administrador
from flask import session

def registrar_usuario_admin(correo, contraseña):
    agregar_usuario_admin(correo, contraseña)

def iniciar_sesion_admin(correo, contraseña):
    datos_admin = verificar_usurio_admin(correo, contraseña)
    if datos_admin is None:
        print("Usuario o contraseña incorrecto")
        return None

    if session["correo_admin"] == correo and session["contraseña_admin"] == contraseña:
        print("El administrador inicio sesion")
        return datos_admin
    else:
        print("El usuario o la contraseña son incorrectos")