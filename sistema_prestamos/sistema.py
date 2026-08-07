"""
Clase SistemaPrestamos

Administra los equipos, usuarios y préstamos del sistema. Usa listas
para guardar los registros en orden, y diccionarios para poder buscar
un equipo o un usuario rápidamente por su id.
"""

from equipo import Equipo
from usuario import Usuario
from prestamo import Prestamo


class SistemaPrestamos:
    def __init__(self):
        # Listas: guardan todos los registros en el orden en que se crean.
        self.equipos = []
        self.usuarios = []
        self.prestamos = []

        # Diccionarios: permiten buscar un equipo o usuario por su id sin
        # tener que recorrer toda la lista.
        self.equipos_por_id = {}
        self.usuarios_por_id = {}

        # Contadores para generar ids automáticamente.
        self.contador_equipo = 1
        self.contador_usuario = 1
        self.contador_prestamo = 1

    # ---------------------- EQUIPOS ----------------------
    def registrar_equipo(self, nombre, marca, serial):
        if not nombre or not marca or not serial:
            return "Error: nombre, marca y serial son obligatorios."

        # Se evita registrar dos equipos con el mismo serial.
        for equipo in self.equipos:
            if equipo.serial.lower() == serial.lower():
                return f"Error: ya existe un equipo con el serial '{serial}'."

        nuevo_equipo = Equipo(self.contador_equipo, nombre, marca, serial)
        self.equipos.append(nuevo_equipo)
        self.equipos_por_id[nuevo_equipo.id_equipo] = nuevo_equipo
        self.contador_equipo += 1
        return f"Equipo '{nombre}' registrado con id {nuevo_equipo.id_equipo}."

    def consultar_equipos(self):
        if not self.equipos:
            print("No hay equipos registrados.")
            return
        for equipo in self.equipos:
            equipo.mostrar()

    def modificar_equipo(self, id_equipo, nombre=None, marca=None):
        equipo = self.equipos_por_id.get(id_equipo)
        if equipo is None:
            return f"Error: no existe un equipo con id {id_equipo}."
        if nombre:
            equipo.nombre = nombre
        if marca:
            equipo.marca = marca
        return "Equipo actualizado correctamente."

    # ---------------------- USUARIOS ----------------------
    def registrar_usuario(self, nombre, correo, documento, programa):
        if not nombre or not correo or not documento or not programa:
            return "Error: todos los campos del usuario son obligatorios."

        # Se evita registrar dos usuarios con el mismo documento.
        for usuario in self.usuarios:
            if usuario.documento == documento:
                return f"Error: ya existe un usuario con el documento '{documento}'."

        nuevo_usuario = Usuario(self.contador_usuario, nombre, correo, documento, programa)
        self.usuarios.append(nuevo_usuario)
        self.usuarios_por_id[nuevo_usuario.id_usuario] = nuevo_usuario
        self.contador_usuario += 1
        return f"Usuario '{nombre}' registrado con id {nuevo_usuario.id_usuario}."

    def consultar_usuarios(self):
        if not self.usuarios:
            print("No hay usuarios registrados.")
            return
        for usuario in self.usuarios:
            usuario.mostrar()

    def modificar_usuario(self, id_usuario, nombre=None, correo=None, programa=None):
        usuario = self.usuarios_por_id.get(id_usuario)
        if usuario is None:
            return f"Error: no existe un usuario con id {id_usuario}."
        return usuario.modificar(nombre=nombre, correo=correo, programa=programa)

    # ---------------------- PRESTAMOS ----------------------
    def registrar_prestamo(self, id_usuario, id_equipo):
        usuario = self.usuarios_por_id.get(id_usuario)
        equipo = self.equipos_por_id.get(id_equipo)

        if usuario is None:
            return f"Error: no existe un usuario con id {id_usuario}."
        if equipo is None:
            return f"Error: no existe un equipo con id {id_equipo}."

        # No se permite prestar un equipo que ya está ocupado o dañado.
        if not equipo.prestar():
            return f"Error: el equipo '{equipo.nombre}' no está disponible para préstamo."

        nuevo_prestamo = Prestamo(self.contador_prestamo, usuario, equipo)
        self.prestamos.append(nuevo_prestamo)
        self.contador_prestamo += 1
        return f"Préstamo #{nuevo_prestamo.id_prestamo} registrado: '{equipo.nombre}' a '{usuario.nombre}'."

    def devolver_equipo(self, id_prestamo):
        prestamo = None
        for p in self.prestamos:
            if p.id_prestamo == id_prestamo:
                prestamo = p
                break

        if prestamo is None:
            return f"Error: no existe un préstamo con id {id_prestamo}."
        if prestamo.get_estado() == "Finalizado":
            return f"Error: el préstamo #{id_prestamo} ya fue finalizado."

        # No se permite devolver un equipo que no estaba prestado.
        if not prestamo.equipo.devolver():
            return "Error: el equipo asociado no se encuentra prestado."

        prestamo.cerrar_prestamo()
        return f"Equipo '{prestamo.equipo.nombre}' devuelto correctamente."

    def consultar_prestamos(self):
        if not self.prestamos:
            print("No hay préstamos registrados.")
            return
        for prestamo in self.prestamos:
            prestamo.mostrar()
