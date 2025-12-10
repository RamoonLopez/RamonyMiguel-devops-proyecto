from datetime import datetime

class Reserva:
    def __init__(self, id_reserva, cliente, habitacion, fecha_inicio, fecha_fin):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_inicio = datetime.strptime(fecha_inicio, "%d-%m-%Y")
        self.fecha_fin = datetime.strptime(fecha_fin, "%d-%m-%Y")

        # Calculo el precio de la reserva
        self.total = (self.fecha_fin - self.fecha_inicio).days * self.habitacion.precio

        # Estado de la reserva
        self.estado = "pendiente" 

        # Guardamos la hora del check-in y check-out
        self.hora_check_in = None
        self.hora_check_out = None



    def check_in(self):
        self.habitacion.ocupar()
        self.estado = "en curso"
        self.hora_check_in = datetime.now().strftime("%H:%M:%S")
        print(f"Check-in realizado para {self.cliente.nombre} a las {self.hora_check_in} - Habitación {self.habitacion.numero} ocupada.") 


    def check_out(self):
        self.habitacion.liberar()
        self.estado = "finalizada"
        self.hora_check_out = datetime.now().strftime("%H:%M:%S")
        print(f"Check-out realizado para {self.cliente.nombre} a las {self.hora_check_out} - Habitación {self.habitacion.numero} libre.") 
    


    def cancelar(self):
        self.habitacion.liberar()
        self.estado = "cancelada"
        print(f"Reserva {self.id_reserva} cancelada. Habitación {self.habitacion.numero} liberada.")

  

    def __str__(self):
        texto = (f"Reserva {self.id_reserva}: {self.cliente.nombre} - Habitación {self.habitacion.numero} - {self.fecha_inicio.date()} a {self.fecha_fin.date()} - Total: {self.total}€ - Estado: {self.estado}")
                 
        
    
        if self.hora_check_in:
            texto += f" | Check-in: {self.hora_check_in}"
        if self.hora_check_out:
            texto += f" | Check-out: {self.hora_check_out}"
        return texto
