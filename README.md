Proyecto – Sistema de Gestión Hotelera

Autor: Ramon López y Miguel Pujalte 
Esta es una aplicación en Python que permite gestionar un hotel mediante un menú interactivo.
Incluye gestión de clientes, habitaciones y reservas, además de las operaciones de check-in, check-out y cancelación.

Docker
Cómo construir la imagen
docker build -t ramonlo-hotel:1.0 .

Cómo ejecutar la aplicación
docker run --rm -it ramonlo-hotel:1.0

Cómo descargar la imagen desde Docker Hub

docker pull ramonojales/ramonlo-hotel:1.0

Ejecutarla desde Docker Hub
docker run --rm -it ramonojales/ramonlo-hotel:1.0

La aplicación no requiere variables de entorno para funcionar.

Estructura del proyecto

Clientes.py
Habitaciones.py
HotelService.pyçReserva.py
main.py

Programa

El menú principal permite:

Registrar cliente

Crear habitación

Crear reserva

Mostrar habitaciones

Mostrar reservas

Cancelar reserva

Check-in

Check-out

Salida esperada (ejemplo)
Cliente Juan registrado
Habitación 101 creada
Reserva 1 creada correctamente a nombre de Juan

Check-in realizado para Juan a las 12:03:15 - Habitación 101 ocupada.

Check-out realizado para Juan a las 10:11:47 - Habitación 101 libre.

Reserva 1: Juan - Habitación 101 - 2025-05-10 a 2025-05-12 - Total: 160€ - Estado: finalizada
