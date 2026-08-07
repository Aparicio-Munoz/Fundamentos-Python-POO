"""
Sistema de Préstamos de Equipos - Programa principal

Menú en consola que permite registrar equipos, usuarios y préstamos,
devolver equipos, consultar la información y modificar registros.
"""

from sistema import SistemaPrestamos

sistema = SistemaPrestamos()


def registrar_equipo():
    print("\n--- Registrar equipo ---")
    nombre = input("Nombre del equipo: ")
    marca = input("Marca: ")
    serial = input("Serial: ")
    print(sistema.registrar_equipo(nombre, marca, serial))


def registrar_usuario():
    print("\n--- Registrar usuario ---")
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    documento = input("Documento: ")
    programa = input("Programa: ")
    print(sistema.registrar_usuario(nombre, correo, documento, programa))


def registrar_prestamo():
    print("\n--- Registrar préstamo ---")
    sistema.consultar_usuarios()
    sistema.consultar_equipos()
    try:
        id_usuario = int(input("ID del usuario: "))
        id_equipo = int(input("ID del equipo: "))
    except ValueError:
        print("Error: el id debe ser un número.")
        return
    print(sistema.registrar_prestamo(id_usuario, id_equipo))


def devolver_equipo():
    print("\n--- Devolver equipo ---")
    sistema.consultar_prestamos()
    try:
        id_prestamo = int(input("ID del préstamo a devolver: "))
    except ValueError:
        print("Error: el id debe ser un número.")
        return
    print(sistema.devolver_equipo(id_prestamo))


def consultar_equipos():
    print("\n--- Equipos registrados ---")
    sistema.consultar_equipos()


def consultar_usuarios():
    print("\n--- Usuarios registrados ---")
    sistema.consultar_usuarios()


def consultar_prestamos():
    print("\n--- Préstamos registrados ---")
    sistema.consultar_prestamos()


def modificar_equipo():
    print("\n--- Modificar equipo ---")
    sistema.consultar_equipos()
    try:
        id_equipo = int(input("ID del equipo a modificar: "))
    except ValueError:
        print("Error: el id debe ser un número.")
        return
    nombre = input("Nuevo nombre (dejar vacío para no cambiar): ")
    marca = input("Nueva marca (dejar vacío para no cambiar): ")
    print(sistema.modificar_equipo(id_equipo, nombre=nombre or None, marca=marca or None))


def modificar_usuario():
    print("\n--- Modificar usuario ---")
    sistema.consultar_usuarios()
    try:
        id_usuario = int(input("ID del usuario a modificar: "))
    except ValueError:
        print("Error: el id debe ser un número.")
        return
    nombre = input("Nuevo nombre (dejar vacío para no cambiar): ")
    correo = input("Nuevo correo (dejar vacío para no cambiar): ")
    programa = input("Nuevo programa (dejar vacío para no cambiar): ")
    print(sistema.modificar_usuario(id_usuario, nombre=nombre or None,
                                     correo=correo or None, programa=programa or None))


def mostrar_menu():
    print("\n==============================")
    print("     SISTEMA DE PRÉSTAMOS")
    print("==============================")
    print("1. Registrar equipo")
    print("2. Registrar usuario")
    print("3. Registrar préstamo")
    print("4. Devolver equipo")
    print("5. Consultar equipos")
    print("6. Consultar usuarios")
    print("7. Consultar préstamos")
    print("8. Modificar equipo")
    print("9. Modificar usuario")
    print("10. Salir")
    print("==============================")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-10): ")

        if opcion == "1":
            registrar_equipo()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            registrar_prestamo()
        elif opcion == "4":
            devolver_equipo()
        elif opcion == "5":
            consultar_equipos()
        elif opcion == "6":
            consultar_usuarios()
        elif opcion == "7":
            consultar_prestamos()
        elif opcion == "8":
            modificar_equipo()
        elif opcion == "9":
            modificar_usuario()
        elif opcion == "10":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
