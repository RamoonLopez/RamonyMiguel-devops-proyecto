from HotelService import HotelService

def main():
    hotel = HotelService()

    while True:
        print("\n Bienvenido, ¿que desea hacer?")
        print("1. Registrar cliente")
        print("2. Crear habitación")
        print("3. Crear reserva")
        print("4. Mostrar habitaciones")
        print("5. Mostrar reservas")
        print("6. Cancelar reserva")
        print("7. Check-in")
        print("8. Check-out")
        

        opcion = input("Elige una opción: ")

        if opcion == "1": #Registrar al cliente
            
            nombre = input("Nombre: ")
            dni = input("DNI: ")
            email = input("Email: ")
            telefono = input("Teléfono: ")
            hotel.registrar_cliente(nombre, dni, email, telefono)

        elif opcion == "2": #crear la habitacion
    
            numero = int(input("Número de habitación: "))
            tipo = input("Tipo (simple, doble o suite): ")
            precio = float(input("Precio por noche: "))
            hotel.crear_habitacion(numero, tipo, precio)

        elif opcion == "3": #crear la reserva
           
            dni = input("DNI del cliente: ")
            numero_habitacion = int(input("Número de habitación: "))
            fecha_inicio = input("Fecha de entrada: ")
            fecha_fin = input("Fecha de salida: ")
            
            nuevo_id = str(len(hotel.reservas) + 1)
            hotel.crear_reserva(nuevo_id, dni, numero_habitacion, fecha_inicio, fecha_fin)

        elif opcion == "4": #Enseñar la shabitaciones
            
            hotel.mostrar_habitaciones()

        elif opcion == "5": #Enseñar las reservas
            
            hotel.mostrar_reservas()

        elif opcion == "6": #cancelar lsa reservas
           
            id_reserva = input("ID de la reserva a cancelar: ")
            hotel.cancelar_reserva(id_reserva)

        elif opcion == "7": #Check in
            
            id_reserva = input("ID de la reserva: ")
            for reserva in hotel.reservas:
                if reserva.id_reserva == id_reserva:
                    reserva.check_in()
                    break
            else:
                print("Reserva no encontrada.")

        elif opcion == "8": #Check out
            
            id_reserva = input("ID de la reserva: ")
            for reserva in hotel.reservas:
                if reserva.id_reserva == id_reserva:
                    reserva.check_out()
                    break
            else:
                print("Reserva no encontrada.")

        
        else:
            print("Error")

if __name__ == "__main__":
    main()
