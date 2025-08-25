from database.database import agregar_salas, eliminar_sala_db, obtener_salas, comprobar_sala
from models import clase_sala

def registrar_salas(nombre_sala, cantidad_personas_maximo):
    agregar_salas(nombre_sala, cantidad_personas_maximo)

def obtener_salas_creadas():
    salas = obtener_salas()
    if salas:
        for i in salas:
            print(f"id_sala: {i[0]}")
            print(f"nombre_sala: {i[1]}")
            print(f"capacidad : {i[2]} personas")
        return salas
    else:
        print("No hay salas en el momento")

def eliminar_sala_de_la_bd(id_sala):
    if not comprobar_sala(id_sala):
        print("no existe esa sala")
    eliminar_sala_db(id_sala)
    print(f"La sala {id_sala} ha sido eliminada eliminada")


