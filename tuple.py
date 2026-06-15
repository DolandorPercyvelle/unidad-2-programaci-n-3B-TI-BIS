"""
Las tuplas se utilizan para almacenar varios elementos en una sola variable.

Una tupla es una colección ordenada e inmutable.

Las tuplas se escriben entre paréntesis.
"""
print("\033c")  # Limpiar la consola

"""paises1 = ("México", "Canada", "EUA")
paises2 = {"España", "Francia", "Italia"}
paises3 = ["Brasil", "Argentina", "Uruguay"]
varios = ("Hola", True, 33, 3.1416) """

# No se puede modificar una tupla, esto generará un error
""" paises1[0] = "Argentina"
paises3[0] = "Chile"  # Se puede modificar una lista, esto no generará un error
print(paises1)
print(paises2)
print(paises3)
print(varios) """

""" for i in paises1:
    print(i) """

# print(f"El país que ignaugura la copa del mundo 2026 es: {paises1[0]}")

""" for i in range(0, len(paises1)):
    print(paises1[i])
 """
# mismo proceso con while:
""" i = 0
while i < len(paises1):
    print(paises1[i])
    i += 1 """

edades = (18, 25, 30, 40, 50, 60, 70, 80, 90, 100, 18, 24)

cuantos = edades.count(18)
print(cuantos)
num_encontrados = {""}
num_encontrados.clear()
# Crear un programa que me lea un numero y me diga en qué posiciónes se encuentra
numero = int(input("Dame el numero: "))
# recorrer tupla edades
for i in range(0, len(edades)):
    if edades[i] == numero:
        num_encontrados.add(i)
        num_encontrados = tuple(num_encontrados)
print(
    f"Las posiciones donde se encuentra el numero {numero} son: {num_encontrados}")
