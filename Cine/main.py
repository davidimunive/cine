from models import *
from datetime import date



if __name__ == "__main__":
    peliculas = [
        Pelicula("Inception", 148, "B", "Sci-Fi"),
        Pelicula("Toy Story", 81, "AA", "Animación"),
        Pelicula("The Batman", 176, "B15", "Acción"),
        Pelicula("Parasite", 132, "C", "Drama"),
        Pelicula("Spirited Away", 125, "A", "Fantasía"),
        Pelicula("John Wick 4", 169, "C", "Acción"),
        Pelicula("Coco", 105, "AA", "Familiar"),
        Pelicula("Interstellar", 169, "B", "Sci-Fi"),
        Pelicula("Scream", 114, "B15", "Terror"),
        Pelicula("Ratatouille", 111, "A", "Animación")
    ]

    
    salas = [
        Sala(101, "Sala Junior", "Piso 1", "2D", 50, False),
        Sala(102, "Sala Macro XE", "Piso 1", "3D", 120, False),
        Sala(103, "Sala IMAX", "Piso 2", "IMAX", 200, False),
        Sala(104, "Sala VIP 1", "Piso 3", "VIP", 40, True),
        Sala(105, "Sala VIP 2", "Piso 3", "VIP", 40, True),
        Sala(106, "Sala Estándar A", "Piso 1", "2D", 80, False),
        Sala(107, "Sala Estándar B", "Piso 1", "2D", 80, False),
        Sala(108, "Sala 3D Premium", "Piso 2", "3D", 100, False),
        Sala(109, "Sala IMAX 2", "Piso 2", "IMAX", 180, False),
        Sala(110, "Sala Lounge", "Piso 3", "VIP", 30, True)
    ]

    
    usuarios = [
        Usuario(1, "Ana García", "ana@mail.com", "555-0101"),
        Usuario(2, "Luis Pérez", "luis@mail.com", "555-0102"),
        Usuario(3, "María Lopez", "maria@mail.com", "555-0103"),
        Usuario(4, "Carlos Ruiz", "carlos@mail.com", "555-0104"),
        Usuario(5, "Elena Sanz", "elena@mail.com", "555-0105"),
        Usuario(6, "Jorge Vera", "jorge@mail.com", "555-0106"),
        Usuario(7, "Lucía Díaz", "lucia@mail.com", "555-0107"),
        Usuario(8, "Roberto Gil", "roberto@mail.com", "555-0108"),
        Usuario(9, "Sofía Mena", "sofia@mail.com", "555-0109"),
        Usuario(10, "Pablo Tello", "pablo@mail.com", "555-0110")
    ]

    
    funciones = [
        Funcion(501, peliculas[0], salas[2], "18:00", 120.0), # Inception en IMAX
        Funcion(502, peliculas[1], salas[0], "14:00", 60.0),  # Toy Story en Junior
        Funcion(503, peliculas[2], salas[3], "21:00", 250.0), # Batman en VIP
        Funcion(504, peliculas[3], salas[5], "22:30", 85.0),  # Parasite en 2D
        Funcion(505, peliculas[4], salas[7], "16:00", 110.0), # Spirited Away en 3D
        Funcion(506, peliculas[5], salas[4], "20:00", 250.0), # John Wick en VIP
        Funcion(507, peliculas[6], salas[1], "12:00", 95.0),  # Coco en Macro XE
        Funcion(508, peliculas[7], salas[8], "19:00", 150.0), # Interstellar en IMAX
        Funcion(509, peliculas[8], salas[6], "23:00", 85.0),  # Scream en 2D
        Funcion(510, peliculas[9], salas[0], "11:00", 60.0)   # Ratatouille en Junior
    ]

    
    promociones = [
        Promocion("DESC10", "10% de descuento parejo", 10.0, "2024-12-31"),
        Promocion("LUNES", "Lunes de mitad de precio", 50.0, "2024-06-30"),
        Promocion("ESTU", "Descuento Estudiante", 20.0, "2024-12-31"),
        Promocion("CUMPLE", "Regalo de cumpleaños", 100.0, "2024-12-31"),
        Promocion("VIP5", "Descuento en salas VIP", 5.0, "2024-08-15"),
        Promocion("MATINEE", "Funciones matutinas", 30.0, "2024-05-20"),
        Promocion("CLIENTE_F", "Cliente Frecuente", 15.0, "2024-12-31"),
        Promocion("BACK2BACK", "Segunda función", 25.0, "2024-11-10"),
        Promocion("KIDS", "Solo para películas AA", 40.0, "2024-12-31"),
        Promocion("NOCHE", "Funciones de medianoche", 12.0, "2024-09-30")
    ]

    
    reservas = []
    for i in range(10):
        
        res = Reserva(900 + i, usuarios[i], funciones[i], ["A1", "A2"])
        reservas.append(res)
        usuarios[i].crearReserva(res) 

    