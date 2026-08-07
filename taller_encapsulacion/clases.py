"""
Taller de Encapsulación

En Python, la encapsulación se maneja con la siguiente convención de nombres:
    - atributo público:    self.nombre        (se accede libremente)
    - atributo protegido:  self._nombre       (uso interno, por convención)
    - atributo privado:    self.__nombre      (no se puede acceder desde
                                                afuera de la clase directamente)

Los atributos privados se manejan a través de métodos getters (para leer)
y setters (para modificar con validación).
"""


class CuentaBancaria:
    def __init__(self, titular, tipo_cuenta, saldo_inicial=0):
        self.titular = titular            # público
        self._tipo_cuenta = tipo_cuenta   # protegido
        self.__saldo = saldo_inicial      # privado, no se puede cambiar directamente desde afuera

    # Getter: permite consultar el saldo sin exponer el atributo privado.
    def get_saldo(self):
        return self.__saldo

    def depositar(self, monto):
        if monto <= 0:
            return "Error: el monto a depositar debe ser mayor a 0."
        self.__saldo += monto
        return f"Depósito realizado. Saldo actual: ${self.__saldo:,.2f}"

    def retirar(self, monto):
        if monto <= 0:
            return "Error: el monto a retirar debe ser mayor a 0."
        if monto > self.__saldo:
            return "Error: fondos insuficientes."
        self.__saldo -= monto
        return f"Retiro realizado. Saldo actual: ${self.__saldo:,.2f}"

    def mostrar(self):
        print(f"Cuenta de {self.titular} ({self._tipo_cuenta}) - Saldo: ${self.__saldo:,.2f}")


class Empleado:
    SALARIO_MINIMO = 1300000

    def __init__(self, nombre, cargo, salario):
        self.nombre = nombre    # público
        self._cargo = cargo     # protegido
        self.__salario = 0      # privado
        self.set_salario(salario)

    def get_salario(self):
        return self.__salario

    # Setter con validación: no se permite un salario menor al mínimo.
    def set_salario(self, nuevo_salario):
        if nuevo_salario < self.SALARIO_MINIMO:
            print(f"Aviso: el salario no puede ser menor a ${self.SALARIO_MINIMO:,.2f}. Se asignó el mínimo.")
            self.__salario = self.SALARIO_MINIMO
        else:
            self.__salario = nuevo_salario

    def mostrar(self):
        print(f"Empleado {self.nombre} - Cargo: {self._cargo} - Salario: ${self.__salario:,.2f}")


class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre  # público
        self.__precio = 0     # privado
        self.__stock = 0      # privado
        self.set_precio(precio)
        self.set_stock(stock)

    def get_precio(self):
        return self.__precio

    def get_stock(self):
        return self.__stock

    def set_precio(self, nuevo_precio):
        if nuevo_precio <= 0:
            print("Error: el precio debe ser mayor a 0.")
        else:
            self.__precio = nuevo_precio

    def set_stock(self, nuevo_stock):
        if nuevo_stock < 0:
            print("Error: el stock no puede ser negativo.")
        else:
            self.__stock = nuevo_stock

    def mostrar(self):
        print(f"Producto: {self.nombre} - Precio: ${self.__precio:,.2f} - Stock: {self.__stock}")
