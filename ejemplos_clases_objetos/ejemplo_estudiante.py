"""
Ejemplo de Clases y Objetos: Estudiante

Este ejemplo muestra una clase con un atributo de tipo lista (notas)
y un método que hace un cálculo (promedio) usando esa lista.
"""


class Estudiante:
    def __init__(self, nombre, programa):
        self.nombre = nombre
        self.programa = programa
        self.notas = []  # lista vacía porque el estudiante inicia sin notas

    # Agrega una nota a la lista, validando que esté en un rango válido.
    def registrar_nota(self, nota):
        if 0.0 <= nota <= 5.0:
            self.notas.append(nota)
            return f"Nota {nota} registrada para {self.nombre}."
        return "Error: la nota debe estar entre 0.0 y 5.0."

    def calcular_promedio(self):
        if len(self.notas) == 0:
            return 0.0
        return sum(self.notas) / len(self.notas)

    def mostrar_info(self):
        return f"{self.nombre} ({self.programa}) - Notas: {self.notas} - Promedio: {self.calcular_promedio():.2f}"


# Creación de un objeto Estudiante.
estudiante1 = Estudiante("Mariana Ríos", "Análisis y Desarrollo de Software")

# Registro de varias notas usando un ciclo for.
notas_de_ejemplo = [4.5, 3.8, 4.9, 2.5]
for nota in notas_de_ejemplo:
    print(estudiante1.registrar_nota(nota))

# Prueba de la validación con una nota fuera de rango.
print(estudiante1.registrar_nota(6.0))

print(estudiante1.mostrar_info())
