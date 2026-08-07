# Fundamentos Python - Programación Orientada a Objetos (POO)

## Descripción

Este repositorio contiene el desarrollo de la actividad de fundamentos de
Python sobre Programación Orientada a Objetos (POO), realizada para el
SENA. Incluye ejemplos básicos de clases y objetos, dos talleres
independientes (Clases y Objetos, y Encapsulación) y un proyecto final
llamado "Sistema de Préstamos de Equipos".

## Objetivo

Aplicar los conceptos fundamentales de la Programación Orientada a
Objetos en Python: clases, objetos, atributos, métodos, constructores y
encapsulación, a través de ejemplos guiados y de un proyecto final que
integra todos estos conceptos en un sistema funcional de consola.

## Estructura de carpetas

```
Fundamentos-Python-POO/
│
├── ejemplos_clases_objetos/   -> Ejemplos básicos de clases (Persona,
│                                  Estudiante, Producto) para entender
│                                  constructor, atributos y métodos.
│
├── taller_clases_objetos/     -> Taller con 5 clases distintas (Persona,
│                                  Empleado, Vehiculo, Libro, Mascota)
│                                  y un menú de consola para probarlas.
│
├── taller_encapsulacion/      -> Taller que muestra atributos públicos,
│                                  protegidos y privados, junto con
│                                  getters, setters y validaciones
│                                  (CuentaBancaria, Empleado, Producto).
│
├── sistema_prestamos/         -> Proyecto final: sistema de consola
│                                  para gestionar el préstamo de equipos.
│
├── README.md                  -> Este archivo.
└── .gitignore                 -> Archivos y carpetas que Git debe ignorar.
```

## Explicación de las clases

### Ejemplos de clases y objetos
- **Persona**: nombre, edad y ciudad; incluye métodos para saludar,
  cumplir años y verificar si es mayor de edad.
- **Estudiante**: nombre, programa y una lista de notas; incluye un
  método para registrar notas y calcular el promedio.
- **Producto**: nombre, precio y cantidad; incluye métodos para calcular
  el valor total, aplicar descuentos y vender unidades.

### Taller de clases y objetos
Se crearon 5 clases independientes (Persona, Empleado, Vehiculo, Libro y
Mascota), cada una con su propio constructor, atributos y métodos. El
archivo `main.py` contiene un menú de consola para crear y probar cada
clase por separado.

### Taller de encapsulación
- **CuentaBancaria**: `titular` es público, `_tipo_cuenta` es protegido y
  `__saldo` es privado. El saldo solo se puede modificar mediante los
  métodos `depositar()` y `retirar()`, que validan los montos.
- **Empleado**: `nombre` es público, `_cargo` es protegido y `__salario`
  es privado. El salario se controla con `set_salario()`, que valida
  que no sea inferior al salario mínimo.
- **Producto**: `nombre` es público, mientras que `__precio` y `__stock`
  son privados y solo se modifican mediante setters con validación.

### Sistema de Préstamos de Equipos (proyecto final)
- **Equipo** (`equipo.py`): id, nombre, marca, serial, y los atributos
  privados `__estado` y `__disponible`. Tiene métodos para mostrar su
  información, cambiar de estado, prestarse y devolverse.
- **Usuario** (`usuario.py`): id, nombre, correo, documento y programa.
  Tiene métodos para mostrar su información y modificar sus datos.
- **Prestamo** (`prestamo.py`): relaciona un objeto Usuario con un
  objeto Equipo, guarda la fecha de préstamo y de devolución, y el
  atributo privado `__estado` ("Activo" o "Finalizado").
- **SistemaPrestamos** (`sistema.py`): administra listas de equipos,
  usuarios y préstamos, además de diccionarios para buscar equipos y
  usuarios rápidamente por su id. Permite registrar, consultar,
  modificar, prestar y devolver, validando que no se presten equipos
  ocupados ni se dupliquen registros.

## Cómo ejecutar el proyecto

Se necesita tener Python 3 instalado. Cada carpeta se ejecuta de forma
independiente desde la terminal, ubicándose dentro de la carpeta
correspondiente:

```bash
# Ejemplos de clases y objetos
cd ejemplos_clases_objetos
python ejemplo_persona.py
python ejemplo_estudiante.py
python ejemplo_producto.py

# Taller de clases y objetos
cd taller_clases_objetos
python main.py

# Taller de encapsulación
cd taller_encapsulacion
python main.py

# Sistema de préstamos de equipos
cd sistema_prestamos
python main.py
```

## Ejemplos de funcionamiento

**Ejemplo (ejemplo_persona.py):**
```
Hola, mi nombre es Laura Gómez, tengo 20 años y vivo en Medellín.
Hola, mi nombre es Carlos Pérez, tengo 17 años y vivo en Bogotá.
¿Persona1 es mayor de edad? True
¿Persona2 es mayor de edad? False
Laura Gómez ahora tiene 21 años.
```

**Taller de encapsulación:**
```
Cuenta de Sofía Ramírez (Ahorros) - Saldo: $500,000.00
Depósito realizado. Saldo actual: $700,000.00
Error: fondos insuficientes.
Error: el monto a retirar debe ser mayor a 0.
Saldo (getter): 700000
```

**Sistema de préstamos:**
```
==============================
     SISTEMA DE PRÉSTAMOS
==============================
1. Registrar equipo
2. Registrar usuario
3. Registrar préstamo
4. Devolver equipo
5. Consultar equipos
6. Consultar usuarios
7. Consultar préstamos
8. Modificar equipo
9. Modificar usuario
10. Salir
==============================
Seleccione una opción (1-10): 1

--- Registrar equipo ---
Nombre del equipo: Portátil Dell
Marca: Dell
Serial: DL123
Equipo 'Portátil Dell' registrado con id 1.
```

## Reflexión personal

Desarrollar esta actividad me ayudó a entender de una forma mucho más
práctica qué es la Programación Orientada a Objetos y por qué se usa
tanto en el desarrollo de software. Al principio me costaba diferenciar
entre una clase y un objeto, pero al ir creando varios ejemplos
(Persona, Estudiante, Producto, Vehículo, etc.) fui entendiendo que la
clase es como un molde y el objeto es lo que se crea a partir de ese
molde, con sus propios datos.

La parte que más trabajo me costó fue la encapsulación, porque no es
solo poner dos guiones bajos delante de un atributo, sino entender por
qué es importante proteger ciertos datos (como el saldo de una cuenta o
la disponibilidad de un equipo) y obligar a que se modifiquen solo a
través de métodos que validan la información. Resolví esta dificultad
haciendo pruebas directamente en la consola, intentando "romper" mis
propias clases (por ejemplo, retirando más dinero del que había en la
cuenta o intentando prestar un equipo ya prestado) hasta que las
validaciones funcionaron correctamente.

La Programación Orientada a Objetos ofrece muchas ventajas: permite
organizar el código en partes más pequeñas y reutilizables, facilita
mantener y modificar el sistema sin dañar otras partes, y hace que el
código se parezca más a cómo pensamos en la vida real (equipos,
usuarios, préstamos). La encapsulación, en particular, es muy
importante porque evita que los datos queden en un estado inválido o
inconsistente, lo cual es clave en cualquier sistema real, como el de
préstamos de equipos que desarrollé en este proyecto.
