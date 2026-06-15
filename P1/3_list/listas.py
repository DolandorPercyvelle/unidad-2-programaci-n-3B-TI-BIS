import os
print("\033c")

# Ejemplo 1 Crear una lista de numeros e imprimir el contenido
# numeros = [23, 45, 8, 24]
# print(numeros)
# lista = ""
# for i in numeros:
#     # lista = lista+str(i)+", "
#     lista += f"{i}, "
# print(f"[{lista}]")


# lista = ""
# for i in range(0, len(numeros)):
#     lista += f"{numeros[i]}, "
# print(f"[{lista}]")


""" lista = ""
i = 0
while len(numeros) > i:
    lista += f"{numeros[i]}, "
    i += 1
print(f"[{lista}]") """
# Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra
""" palabras = ["UTD", "tercer", "cuatrimestre", "TI"]
palabra = input("Ingrese palabra a buscar:").strip() """
# encontro = palabra in palabras
""" if palabra in palabras:
    print(f"La palabra {palabra} se encuentra en la lista palabras")
else:
    print(f"La palabra {palabra} no se encuentra en la lista palabras") """


# 2DA FORMA
""" encontro = False
for i in palabras:
    if i == palabra:
        print(f"La palabra {palabra} se encuentra en la lista palabras")
        encontro = True

if encontro == False:
    print(f"La palabra {palabra} no se encuentra en la lista palabras") """
# 3er FORMA
""" lista = []

valor= input("Dame un valor").strip()
lista.append(valor)

valor= input("Dame un valor").strip()
lista.append(valor)

valor= input("Dame un valor").strip()
lista.append(valor)

print(lista) """

lista = []
# opcion 1
""" bandera = True

while bandera == True:
    valor = input("Dame un valor").strip()
    lista.append(valor)
    true = input("Ingres True/False para continuar:").strip()
    if true == "False":
        bandera = False


print(lista)
 """
# opcion 2 con string
""" bandera = "true"

while bandera == "true":
    valor = input("Dame un valor").strip()
    lista.append(valor)
    bandera = input("Ingres True/False para continuar:").strip().lower()

print(lista) """


""" lista[1]="Como"
lista [0]="Teva" """
# 4ta forma
""" palabras=["UTD", "tercer", "cuatrimestre", "TI"]
palabra = input("Ingrese palabra a buscar:").strip()
 """
# Ejemplo 3 Añadir elementos a la lista


# Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda

agenda = [["Carlos", "123456789"], [
    "Adrian", "987654321"], ["Luis", "456789123"]]

""" print(agenda)
for i in agenda:
    print(i) """

for r in range(0, 3):
    lista = ""
    for c in range(0, 2):
        lista += f"{agenda[r][c]} "
    print(lista)

# opcion 2
lista = ""
for r in range(0, 3):
    for c in range(0, 2):
        lista += f"{agenda[r][c]} "
    lista += "\n"
print(lista)
