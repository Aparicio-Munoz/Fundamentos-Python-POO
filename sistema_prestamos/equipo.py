"""
Clase Equipo

Representa un equipo que puede ser prestado (portátil, videobeam, etc.).
El estado y la disponibilidad son atributos privados porque son datos
sensibles: no queremos que se modifiquen desde afuera sin control.
"""


class Equipo:
    ESTADOS_VALIDOS = ["Bueno", "Regular", "Dañado", "En mantenimiento"]

    def __init__(self, id_equipo, nombre, marca, serial):
        self.id_equipo = id_equipo
        self.nombre = nombre
        self.marca = marca
        self.serial = serial
        self.__estado = "Bueno"      # privado: estado físico del equipo
        self.__disponible = True     # privado: si se puede prestar o no

    # Getters
    def get_estado(self):
        return self.__estado

    def get_disponible(self):
        return self.__disponible

    # Cambia el estado del equipo, validando que sea uno de los permitidos.
    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in self.ESTADOS_VALIDOS:
            return f"Error: estado inválido. Use uno de: {', '.join(self.ESTADOS_VALIDOS)}"

        self.__estado = nuevo_estado
        # Si el equipo queda dañado o en mantenimiento, deja de estar disponible.
        if nuevo_estado in ("Dañado", "En mantenimiento"):
            self.__disponible = False
        return f"Estado del equipo actualizado a '{nuevo_estado}'."

    # Marca el equipo como prestado, solo si está disponible y en buen estado.
    def prestar(self):
        if not self.__disponible:
            return False
        if self.__estado != "Bueno":
            return False
        self.__disponible = False
        return True

    # Marca el equipo como disponible de nuevo.
    def devolver(self):
        if self.__disponible:
            return False
        self.__disponible = True
        return True

    def mostrar(self):
        disponibilidad = "Disponible" if self.__disponible else "No disponible"
        print(f"ID: {self.id_equipo} | {self.nombre} ({self.marca}) | Serial: {self.serial} "
              f"| Estado: {self.__estado} | {disponibilidad}")
