"""
Ejemplo de Clases y Objetos: Persona

Este ejemplo muestra los elementos básicos de una clase en Python:
constructor, atributos y métodos.
"""


class Persona:
    # El constructor se ejecuta automáticamente al crear un objeto.
    # Aquí se definen los atributos que va a tener cada persona.
    def __init__(self, nombre, edad, ciudad):
        self.nombre = nombre
        self.edad = edad
        self.ciudad = ciudad

    # Método que usa los atributos del objeto para devolver un saludo.
    def saludar(self):
        return f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y vivo en {self.ciudad}."

    # Método que modifica el estado del objeto (aumenta la edad en 1).
    def cumplir_anios(self):
        self.edad += 1
        return f"{self.nombre} ahora tiene {self.edad} años."

    # Método que retorna True o False según una condición.
    def es_mayor_de_edad(self):
        return self.edad >= 18


# Creación de objetos (instancias) de la clase Persona.
persona1 = Persona("Laura Gómez", 20, "Medellín")
persona2 = Persona("Carlos Pérez", 17, "Bogotá")

# Llamado a los métodos de cada objeto.
print(persona1.saludar())
print(persona2.saludar())

print("¿Persona1 es mayor de edad?", persona1.es_mayor_de_edad())
print("¿Persona2 es mayor de edad?", persona2.es_mayor_de_edad())

print(persona1.cumplir_anios())
