result = 0


def calcula(calif1, calif2, calif3):
    result = (calif1+calif2+calif3)/3
    return result


calif1 = int(input("Ingrese la calificacion 1: "))
calif2 = int(input("Ingrese la calificacion 2: "))
calif3 = int(input("Ingrese la calificacion 3: "))
result = calcula(calif1, calif2, calif3)
print(f"El promedio es: {result}")
