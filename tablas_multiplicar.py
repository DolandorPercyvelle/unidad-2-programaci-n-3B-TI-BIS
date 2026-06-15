"""
Crear un programa que calcule e imprima cualquier tabla de multiplicar

Restricciones:
1.- Sin estructuras de control
2.- Sin funciones
"""
# print("\033c")  # Limpiar la consola
# num_tabla = int(input("Numero para obtener la tabla de multiplicar:"))
# num = 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1
# multi = num_tabla*num
# print(f"{num_tabla} X {num} = {multi}")
# num += 1


"""
Crear un programa que calcule e imprima cualquier tabla de multiplicar

Restricciones:
1.- Con estructuras de control con for con decrementos de 10
2.- Sin funciones
"""
# print("\033c")  # Limpiar la consola
# num_tabla = int(input("Numero para obtener la tabla de multiplicar:"))
# num = 100
# while num >= 0:
#     multi = num_tabla*num
#     print(f"{num_tabla} X {num} = {multi}")
#     num -= 10


"""
Crear un programa que calcule e imprima cualquier tabla de multiplicar

Restricciones:
1.- Sin estructuras de control
2.- Con funciones
"""

print("\033c")  # Limpiar la consola


def tabla(num_tab, n):
    mul = num_tab*n
    print(f"{num_tab} x {n} = {mul}")
    n += 1
    return n


num_tabla = int(input("Numero para obtener la tabla de multiplicar:"))
num = 1

num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
num = tabla(num_tabla, num)
