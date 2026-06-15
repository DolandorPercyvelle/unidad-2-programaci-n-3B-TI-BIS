from paquete1 import modulos, modulo_paquete

modulos.borrarPantalla()
modulos.funcion1()

nom = "Daniel"
ape = "Bajo"

name, lastname = modulos.funcion4(nom, ape)
edad = modulo_paquete.funcion5()
print(f"Name: {name}\nLastname: {lastname}\nEdad: {edad}")
