from enum import Enum

class EstadoReserva(Enum):
    ACTIVA = "Activa"
    PAGADA = "Pagada"
    CANCELADA = "Cancelada"

class TipoSala(Enum):
    DOS_D = "2D"
    TRES_D = "3D"
    IMAX = "IMAX"
    VIP = "VIP"

class Clasificacion(Enum):
    AA = "AA"
    A = "A"
    B = "B"
    B15 = "B15"
    C = "C"

class Persona:
    def __init__(self, idPersona, nombre, email, telefono):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def login(self):
        print(f"\n[SISTEMA] {self.nombre} inició sesión.")

    def logout(self):
        print(f"\n[SISTEMA] {self.nombre} cerró sesión.")

class Usuario(Persona):
    def __init__(self, idPersona, nombre, email, telefono):
        super().__init__(idPersona, nombre, email, telefono)
        self.reservas = []

    def crearReserva(self, reserva):
        self.reservas.append(reserva)
        print(f"\n Reserva {reserva.idReserva} creada para {self.nombre}")

class Pelicula:
    def __init__(self, titulo, duracion, clasificacion, genero):
        self.titulo = titulo
        self.duracion = duracion
        self.clasificacion = Clasificacion(clasificacion)
        self.genero = genero

class Sala:
    def __init__(self, idSala, nombre, ubicacion, tipo, capacidad, tieneVip):
        self.idSala = idSala
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.tipo = TipoSala(tipo)
        self.capacidad = capacidad
        self.tieneVip = tieneVip

class Funcion:
    def __init__(self, idFuncion, pelicula, sala, horario, precio):
        self.idFuncion = idFuncion
        self.pelicula = pelicula
        self.sala = sala
        self.horario = horario
        self.precio = precio

class Reserva:
    def __init__(self, idReserva, usuario, funcion, asientos):
        self.idReserva = idReserva
        self.usuario = usuario
        self.funcion = funcion
        self.asientos = asientos
        self.estado = EstadoReserva.ACTIVA
        self.montoTotal = len(asientos) * funcion.precio

    def confirmarPago(self):
        self.estado = EstadoReserva.PAGADA
        print(f"Pago de ${self.montoTotal} confirmado.")

    def generarTicket(self):
        print("\n" + "="*20)
        print("      TICKET      ")
        print("="*20)
        print(f"Cliente:{self.usuario.nombre}")
        print(f"Pelicula:{self.funcion.pelicula.titulo}")
        print(f"Sala:{self.funcion.sala.nombre} ({self.funcion.sala.tipo.value})")
        print(f"Asientos:{', '.join(self.asientos)}")
        print(f"Total: ${self.montoTotal}")
        print(f"Estado:{self.estado.value}")
        print("="*20)

class Promocion:
    def __init__(self, codigo, descripcion, descuento, fechaVencimiento):
        self.codigo = codigo
        self.descripcion = descripcion
        self.descuento = descuento
        self.fechaVencimiento = fechaVencimiento

if __name__ == "__main__":
    
    peliculas = [Pelicula(f"Pelicula {i}", 120, "B", "Acción") for i in range(1, 11)]
    salas = [Sala(i, f"Sala {i}", "Nivel 1", "2D", 100, False) for i in range(1, 11)]
    usuarios = [Usuario(i, f"Usuario {i}", "test@mail.com", "123") for i in range(1, 11)]
    funciones = [Funcion(100+i, peliculas[i], salas[i], "18:00", 80.0) for i in range(10)]
    
    user = usuarios[0]
    user.login()

    while True:
        print("\n--- MENÚ CINE ---")
        print("1. Ver Cartelera")
        print("2. Comprar Boletos")
        print("3. Ver mis tickets")
        print("4. Salir")
        
        opcion = input("Selecciona: ")

        if opcion == "1":
            print("\n--- CARTELERA ---")
            for f in funciones:
                print(f"ID {f.idFuncion}: {f.pelicula.titulo} | {f.horario} | ${f.precio}")

        elif opcion == "2":
            id_f = int(input("\nID de la función: "))
            func_sel = next((f for f in funciones if f.idFuncion == id_f), None)
            
            if func_sel:
                asientos = input("Asientos (ej: A1,A2): ").split(",")
                nueva_res = Reserva(len(user.reservas)+1, user, func_sel, asientos)
                user.crearReserva(nueva_res)
                
                pago = input("¿Confirmar pago? (s/n): ")
                if pago.lower() == 's':
                    nueva_res.confirmarPago()
                    nueva_res.generarTicket()
            else:
                print("Función no encontrada.")

        elif opcion == "3":
            if not user.reservas: print("\nNo tienes reservas.")
            for r in user.reservas: r.generarTicket()

        elif opcion == "4":
            user.logout()
            break