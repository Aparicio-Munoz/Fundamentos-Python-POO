"""
Taller de Clases y Objetos - Programa principal

Menú simple en consola para crear y probar objetos de las 5 clases
definidas en clases.py.
"""

from clases import Persona, Empleado, Vehiculo, Libro, Mascota


def probar_persona():
    print("\n--- PERSONA ---")
    persona = Persona("Ana Torres", 22, "1032456789")
    persona.mostrar()
    print(persona.saludar())
    print("¿Es mayor de edad?", persona.es_mayor_de_edad())


def probar_empleado():
    print("\n--- EMPLEADO ---")
    empleado = Empleado("Juan Pérez", "Desarrollador Backend", 3200000)
    empleado.mostrar()
    print(empleado.aumentar_salario(10))


def probar_vehiculo():
    print("\n--- VEHICULO ---")
    vehiculo = Vehiculo("Mazda", "CX-5", 180)
    vehiculo.mostrar()
    print(vehiculo.acelerar(60))
    print(vehiculo.acelerar(200))  # supera el límite, se ajusta al máximo
    print(vehiculo.frenar(30))


def probar_libro():
    print("\n--- LIBRO ---")
    libro = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro.mostrar()
    print(libro.leer(150))
    print(libro.leer(400))


def probar_mascota():
    print("\n--- MASCOTA ---")
    mascota = Mascota("Max", "Perro", 3)
    mascota.mostrar()
    print(mascota.jugar())
    print(mascota.dormir())


def ejecutar_todas():
    probar_persona()
    probar_empleado()
    probar_vehiculo()
    probar_libro()
    probar_mascota()


def mostrar_menu():
    print("\n===== TALLER DE CLASES Y OBJETOS =====")
    print("1. Probar Persona")
    print("2. Probar Empleado")
    print("3. Probar Vehiculo")
    print("4. Probar Libro")
    print("5. Probar Mascota")
    print("6. Ejecutar todas las pruebas")
    print("7. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-7): ")

        if opcion == "1":
            probar_persona()
        elif opcion == "2":
            probar_empleado()
        elif opcion == "3":
            probar_vehiculo()
        elif opcion == "4":
            probar_libro()
        elif opcion == "5":
            probar_mascota()
        elif opcion == "6":
            ejecutar_todas()
        elif opcion == "7":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
