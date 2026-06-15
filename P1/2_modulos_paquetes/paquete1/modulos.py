def funcion1():
    nombre = input("Ingrese su nombre: ").upper().strip()
    apellidos = input("Ingrese su apellido: ").upper().strip()
    print(f"El nombre del alumno es: {nombre} {apellidos}")


def funcion3(nom, ape):
    nombre = nom
    apellidos = ape
    print(f"El nombre del alumno es: {nombre} {apellidos}")


def funcion2():
    nombre = input("Nombre: ").upper().strip()
    apellidos = input("Apellido: ").upper().strip()
    print(f"El nombre del alumno es: {nombre} {apellidos}")
    return nombre, apellidos


def funcion4(nom, ape):
    nombre = nom
    apellidos = ape
    return nombre, apellidos


def borrarPantalla():
    print("\n" * 100)


funcion1()
nombre = input("Nombre").upper().strip()
apellidos = input("apellidos").upper().strip()
funcion3(nombre, apellidos)

nombre, apellidos = function2()
print(f"El nombre del alumno es: {nombre} {apellidos}")

nombre = input("Nombre").upper().strip()
apellidos = input("Apellidos").upper().strip()
print(f"El nombre del alumno es: {nombre} {apellidos}")
