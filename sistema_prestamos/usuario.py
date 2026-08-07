"""
Clase Usuario

Representa a la persona que solicita el préstamo de un equipo
(aprendiz, instructor, funcionario, etc.).
"""


class Usuario:
    def __init__(self, id_usuario, nombre, correo, documento, programa):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.correo = correo
        self.documento = documento
        self.programa = programa

    # Permite actualizar solo los datos que se envíen (los demás quedan igual).
    def modificar(self, nombre=None, correo=None, programa=None):
        if nombre:
            self.nombre = nombre
        if correo:
            self.correo = correo
        if programa:
            self.programa = programa
        return "Datos del usuario actualizados."

    def mostrar(self):
        print(f"ID: {self.id_usuario} | {self.nombre} | Correo: {self.correo} "
              f"| Documento: {self.documento} | Programa: {self.programa}")
