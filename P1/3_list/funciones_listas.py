"""  
 List (Array)
 son colleciones o conjunto de datos/valores bajo un mismo nombre, para acceder a los valores se hace con un indice numerico 

 Nota: sus valores si son modificables

 La lista es una colección ordenada y modificable. Permite miembros duplicados.

"""


# Funciones más comunes en las listas

# paises = ["Mexico", "Canada", "EUA", "Mexico", "Brasil"]
# numeros = [23, 45, 8, 24, 23, 100, 23]

# num_veces = numeros.count(23)
# print(f"El numero 23 aparece {num_veces} veces en la lista numeros")

# num_paises = paises.count("Mexico")
# print(
#     f"El pais Mexico aparece {num_paises} veces en la lista paises")
# # varios = [33, 3.14, "hola", True]
# # vacio = []
# paises.pop(3)
# print(paises)

# paises.remove("EUA")
# print(paises)


# Imprimir el contenido de una lista

# print(paises)
# print(numeros)
# print(varios)
# print(vacio)

# Recorrer la lista
# 1er forma

""" paises = ["Mexico", "Canada", "EUA", "Mexic"]
for i in paises:  # o también utilizar range(0,5)
    print(i)
 """
# #2do forma
6

""" tamaño= len(paises)
for i in range(0, tamaño):
    print(paises[i])

 """
# ordenar elementos de una lista
# print(paises)
# paises.sort()
# print(paises)

# dar la vuelta a una lista

# paises.reverse()
# print(paises)


# # Agregar, insertar, Añadir un elemento a una lista
# # 1er forma

# paises.append("Argentina") agrega al final de la lista
# print(paises)

# # 2da forma
# paises.insert(1, "Colombia")
# print(paises)

# Eliminar, borrar, suprimir, un elemento de una lista
# 1er forma
# paises = ["Mexico", "Canada", "EUA", "Mexica", "Brasil"]
# # numeros = [23, 45, 8, 24]
# # varios = [33, 3.14, "hola", True]
# # vacio = []
# paises.pop(3)
# print(paises)


# # 2da forma
# paises.remove("EUA")
# print(paises)


# # Buscar un elemento dentro de la lista
# encontro = "EUA" in paises
# print(encontro)


# Contar el numeros de veces que aparece un elemento dentro de una lista


# Conocer la posicion o indice en el que se encuentra un elemento de la lista
# for i in range(0, len(paises)):
#     if paises[i] == "Mexico":
#         posicion = i
#         print(
#             f"El pais Mexico se encuentra en la posicion {posicion} de la lista paises")


# Unir el contenido de una lista dentro de otra lista
""" numeros = [23, 45, 8, 24, 23, 100, 23]
numeros2 = [100, -100]
print(numeros)
print(numeros2)
numeros.extend(numeros2)
print(numeros) """

# Crear a partir de las listas de numeros 1 y 2 un resultante y mostar el contenid ordenado descendentemente
numeros = [23, 45, 8, 24, 23, 100, 23]
numeros2 = [100, -100]
resultante = numeros + numeros2
resultante.sort(reverse=True)
print(resultante)
