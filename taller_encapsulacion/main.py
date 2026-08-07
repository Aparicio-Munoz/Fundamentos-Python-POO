"""
Taller de Encapsulación - Programa principal

Menú simple en consola para probar las clases CuentaBancaria, Empleado
y Producto, y ver cómo funcionan los getters, setters y validaciones.
"""

from clases import CuentaBancaria, Empleado, Producto


def probar_cuenta():
    print("\n--- CUENTA BANCARIA ---")
    cuenta = CuentaBancaria("Sofía Ramírez", "Ahorros", 500000)
    cuenta.mostrar()
    print(cuenta.depositar(200000))
    print(cuenta.retirar(1000000))  # fondos insuficientes
    print(cuenta.retirar(-50))      # monto inválido
    print("Saldo (getter):", cuenta.get_saldo())


def probar_empleado():
    print("\n--- EMPLEADO ---")
    empleado = Empleado("Diego Salazar", "Analista de Datos", 2500000)
    empleado.mostrar()
    empleado.set_salario(800000)  # menor al mínimo, se ajusta
    empleado.set_salario(3800000)
    empleado.mostrar()


def probar_producto():
    print("\n--- PRODUCTO ---")
    producto = Producto("Monitor 24 pulgadas", 450000, 15)
    producto.mostrar()
    producto.set_precio(-100)  # inválido
    producto.set_stock(-5)     # inválido
    producto.set_precio(399000)
    producto.mostrar()


def ejecutar_todas():
    probar_cuenta()
    probar_empleado()
    probar_producto()


def mostrar_menu():
    print("\n===== TALLER DE ENCAPSULACIÓN =====")
    print("1. Probar Cuenta Bancaria")
    print("2. Probar Empleado")
    print("3. Probar Producto")
    print("4. Ejecutar todas las pruebas")
    print("5. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ")

        if opcion == "1":
            probar_cuenta()
        elif opcion == "2":
            probar_empleado()
        elif opcion == "3":
            probar_producto()
        elif opcion == "4":
            ejecutar_todas()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
