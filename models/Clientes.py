#Clase cliente

class Cliente:
    def __init__(self, nombre, DNI, email, telefono):
        self.nombre = nombre
        self.DNI = DNI
        self.email = email
        self.telefono = telefono
        self.historial_reservas = []


    def añadir_reserva(self, reserva):
        self.historial_reservas.append(reserva)
    

    def historial(self):
        if not self.historial_reservas:
            return f"No existen reservas a nombre de {self.nombre}."
        texto = f""
        for reserva in self.historial_reservas:
            texto += f" - ID {reserva.id_reserva}: {reserva}\n"
        return texto.strip() 
        

    def __str__(self):
        
        return self.historial()
    






  