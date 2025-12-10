# Clase HotelService
from Habitaciones import Habitacion
from Clientes import Cliente
from Reserva import Reserva

class HotelService:
    def __init__(self):
        self.habitaciones = []
        self.clientes = []
        self.reservas = []

#Habitaciones
    def crear_habitacion(self, numero, tipo, precio):
        habitacion = Habitacion(numero, tipo, precio)
        self.habitaciones.append(habitacion)
        print(f"Habitación {numero} creada")

    def mostrar_habitaciones(self):
        if not self.habitaciones:
            print("No hay habitaciones")
        else:
            for h in self.habitaciones:
                print(h)

#Clientes 

    def registrar_cliente(self, nombre, dni, email, telefono):
        cliente = Cliente(nombre, dni, email, telefono)
        self.clientes.append(cliente)
        print(f"Cliente {nombre} registrado")

    def buscar_cliente(self, dni):
        for cliente in self.clientes:
            if cliente.DNI == dni:
                return cliente
        return None


#Reservas 

    def crear_reserva(self, id_reserva, dni, numero_habitacion, fecha_inicio, fecha_fin):
        # Buscar cliente y habitación
        cliente = self.buscar_cliente(dni)
        habitacion = None
        for h in self.habitaciones:
            if h.numero == numero_habitacion:
                habitacion = h
                break

        # Comprobaciones
        if not cliente:
            print("Cliente no encontrado")
            return
        if not habitacion:
            print("Habitación no encontrada")
            return

        # Crear reserva
        reserva = Reserva(id_reserva, cliente, habitacion, fecha_inicio, fecha_fin)
        self.reservas.append(reserva)
        cliente.añadir_reserva(reserva)
        print(f"Reserva {id_reserva} creada correctmaente a nombre de {cliente.nombre}")

    def mostrar_reservas(self):
        if not self.reservas:
            print(f"No existen reservas")
        else:
            for r in self.reservas:
                print(r)

    def cancelar_reserva(self, id_reserva):
        for reserva in self.reservas:
            if reserva.id_reserva == id_reserva:
                reserva.cancelar()
                return
        print("Reserva no encontrada.")
