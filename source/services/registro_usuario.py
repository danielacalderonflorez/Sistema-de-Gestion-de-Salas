from database.database import agregar_usuario, verificar_usurio, obtener_usuario
from models import clase_usuario

def registrar_usuario(nombre, correo, contraseña):
    agregar_usuario(nombre, correo, contraseña)

def iniciar_sesion(correo, contraseña):
    datos_usuario = verificar_usurio(correo, contraseña)
    if datos_usuario is None:
        print("Usuario o contraseña incorrecto")

    if datos_usuario[0] == correo and datos_usuario[1] == contraseña:
        print("El usuario inicio sesion")
        return datos_usuario
    else:
        print("El usuario o la contraseña son incorrectos")

def obtener_usuarios_creados():
    usuarios = obtener_usuario()
    if usuarios:
        for i in usuarios:
            print(f"id_usuario: {i[0]}")
            print(f"nombre_usuario: {i[1]}")
            print(f"correo : {i[2]} personas")
        return usuarios
    else:
        print("No hay usuarios en el momento")