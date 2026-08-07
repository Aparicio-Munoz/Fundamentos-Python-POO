"""
Ejemplo de Clases y Objetos: Producto

Este ejemplo muestra métodos que calculan valores a partir de los
atributos del objeto y métodos que modifican esos atributos.
"""


class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    # Modifica el precio aplicando un porcentaje de descuento.
    def aplicar_descuento(self, porcentaje):
        if 0 <= porcentaje <= 100:
            descuento = self.precio * (porcentaje / 100)
            self.precio -= descuento
            return f"Descuento del {porcentaje}% aplicado. Nuevo precio: ${self.precio:,.2f}"
        return "Error: el porcentaje debe estar entre 0 y 100."

    # Reduce la cantidad disponible si hay suficiente stock.
    def vender(self, unidades):
        if unidades <= self.cantidad:
            self.cantidad -= unidades
            return f"Venta realizada: {unidades} unidad(es) de {self.nombre}."
        return f"Error: stock insuficiente. Disponible: {self.cantidad}."

    def mostrar_info(self):
        return (f"{self.nombre} - Precio: ${self.precio:,.2f} - Cantidad: {self.cantidad} "
                f"- Valor total: ${self.calcular_valor_total():,.2f}")


# Creación de objetos Producto.
producto1 = Producto("Teclado mecánico", 150000, 10)
producto2 = Producto("Mouse inalámbrico", 60000, 25)

print(producto1.mostrar_info())
print(producto2.mostrar_info())

print(producto1.aplicar_descuento(10))
print(producto2.vender(5))
print(producto2.vender(100))  # prueba de validación de stock

print(producto1.mostrar_info())
print(producto2.mostrar_info())
