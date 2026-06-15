# Un módulo es simplemente un archivo con extensión .py que contiene código de Python (funciones, clases, variables, etc.).

# Un paquete es una carpeta que contiene varios módulos (archivos .py) y un archivo especial llamado __init__.py, que le indica a Python que esa carpeta debe tratarse como un paquete.

def funcion4(nom, ape):
    mensaje = f"El nombre completo del alumno es: {nom} {ape}"
    return mensaje


def funcion5():
    edad = int(input("Ingrese su edad: "))
    return edad
