"""
Taller de Clases y Objetos

Este archivo contiene 5 clases independientes, cada una con su
constructor, sus atributos y algunos métodos.
"""


class Persona:
    def __init__(self, nombre, edad, documento):
        self.nombre = nombre
        self.edad = edad
        self.documento = documento

    def saludar(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años."

    def es_mayor_de_edad(self):
        return self.edad >= 18

    def mostrar(self):
        print(f"Persona -> Nombre: {self.nombre}, Edad: {self.edad}, Documento: {self.documento}")


class Empleado:
    def __init__(self, nombre, cargo, salario):
        self.nombre = nombre
        self.cargo = cargo
        self.salario = salario

    def aumentar_salario(self, porcentaje):
        if porcentaje > 0:
            self.salario += self.salario * (porcentaje / 100)
            return f"Nuevo salario de {self.nombre}: ${self.salario:,.2f}"
        return "Error: el porcentaje debe ser mayor a 0."

    def mostrar(self):
        print(f"Empleado -> Nombre: {self.nombre}, Cargo: {self.cargo}, Salario: ${self.salario:,.2f}")


class Vehiculo:
    def __init__(self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_maxima = velocidad_maxima
        self.velocidad_actual = 0

    # No deja que la velocidad supere la velocidad máxima del vehículo.
    def acelerar(self, incremento):
        self.velocidad_actual = min(self.velocidad_actual + incremento, self.velocidad_maxima)
        return f"{self.marca} {self.modelo} va a {self.velocidad_actual} km/h."

    def frenar(self, decremento):
        self.velocidad_actual = max(self.velocidad_actual - decremento, 0)
        return f"{self.marca} {self.modelo} frenó. Velocidad actual: {self.velocidad_actual} km/h."

    def mostrar(self):
        print(f"Vehiculo -> {self.marca} {self.modelo}, Velocidad: {self.velocidad_actual}/{self.velocidad_maxima} km/h")


class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.pagina_actual = 0

    def leer(self, paginas_leidas):
        self.pagina_actual = min(self.pagina_actual + paginas_leidas, self.paginas)
        if self.pagina_actual == self.paginas:
            return f"Terminaste de leer '{self.titulo}'."
        return f"Vas en la página {self.pagina_actual} de {self.paginas}."

    def mostrar(self):
        print(f"Libro -> {self.titulo} de {self.autor}, Página {self.pagina_actual}/{self.paginas}")


class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.energia = 100

    def jugar(self):
        self.energia = max(self.energia - 20, 0)
        return f"{self.nombre} jugó. Energía actual: {self.energia}"

    def dormir(self):
        self.energia = min(self.energia + 50, 100)
        return f"{self.nombre} durmió. Energía actual: {self.energia}"

    def mostrar(self):
        print(f"Mascota -> {self.nombre} ({self.especie}), Edad: {self.edad}, Energía: {self.energia}")
