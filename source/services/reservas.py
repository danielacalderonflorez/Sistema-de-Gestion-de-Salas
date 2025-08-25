from database.database import reservas_usuario, eliminar_reserva, comprobar_reserva

def obtener_reservas_usuario(id_usuario):
    reservas = reservas_usuario(id_usuario)
    if reservas:
        for i in reservas:
            print(f"Sala: {i[1]}")
            print(f"dia: {i[2]}")
            print(f"hora: {i[3]}")
            print(f"personas: {i[4]}")
        return reservas
    else:
        print("no hay reservas para este usuario")

def cancelar_reservas(id_reserva):
    if not comprobar_reserva(id_reserva):
        print("no existe esa reserva")
    eliminar_reserva(id_reserva)
    print("reserva eliminada")