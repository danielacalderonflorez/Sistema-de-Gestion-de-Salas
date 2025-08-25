class Reserva:
    def __init__(self, id_reserva, id_sala, nombre_sala, dia, hora, cantidad_personas, disponibilidad, id_usuario):
        self.id_reserva = id_reserva
        self.nombre_sala = nombre_sala
        self.dia = dia
        self.hora = hora
        self.cantidad_personas = cantidad_personas
        self.disponibilidad = disponibilidad
        self.id_usuario = id_usuario