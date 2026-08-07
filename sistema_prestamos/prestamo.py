"""
Clase Prestamo

Representa el préstamo de un equipo a un usuario. Relaciona un objeto
Usuario con un objeto Equipo. El estado del préstamo es privado porque
es un dato sensible que solo debe cambiar mediante cerrar_prestamo().
"""

from datetime import datetime


class Prestamo:
    def __init__(self, id_prestamo, usuario, equipo):
        self.id_prestamo = id_prestamo
        self.usuario = usuario
        self.equipo = equipo
        self.fecha_prestamo = datetime.now()
        self.fecha_devolucion = None
        self.__estado = "Activo"  # privado: "Activo" o "Finalizado"

    def get_estado(self):
        return self.__estado

    # Cierra el préstamo registrando la fecha de devolución.
    def cerrar_prestamo(self):
        if self.__estado == "Finalizado":
            return False
        self.fecha_devolucion = datetime.now()
        self.__estado = "Finalizado"
        return True

    def mostrar(self):
        fecha_prestamo_texto = self.fecha_prestamo.strftime("%Y-%m-%d %H:%M")
        if self.fecha_devolucion:
            fecha_devolucion_texto = self.fecha_devolucion.strftime("%Y-%m-%d %H:%M")
        else:
            fecha_devolucion_texto = "En curso"

        print(f"Préstamo #{self.id_prestamo} | Usuario: {self.usuario.nombre} "
              f"| Equipo: {self.equipo.nombre} | Prestado: {fecha_prestamo_texto} "
              f"| Devuelto: {fecha_devolucion_texto} | Estado: {self.__estado}")
