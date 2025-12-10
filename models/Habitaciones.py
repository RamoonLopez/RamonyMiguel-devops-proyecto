#Clase habitaciones

class Habitacion:
    def __init__(self, numero, tipo, precio, estado="libre"):
        self.numero = numero
        self.tipo = tipo           
        self.precio = precio       
        self.estado = estado      

    def ocupar(self):
        self.estado = "ocupada"

    def liberar(self):
        self.estado = "libre"

    def esta_libre(self):
        return self.estado == "libre"

    def __str__(self):
        return f"Habitación {self.numero} ({self.tipo}) - {self.estado} - {self.precio}€/noche"
