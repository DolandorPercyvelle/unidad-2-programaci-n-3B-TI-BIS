def calcular(calif1, calif2, calif3):
    promedio = (calif1 + calif2 + calif3) / 3
    return promedio


calif1 = int(input("Ingrese la calificación 1: "))
calif2 = int(input("Ingrese la calificación 2: "))
calif3 = int(input("Ingrese la calificación 3: "))
promedio = calcular(calif1, calif2, calif3)
print(f"El promedio del alumno es: {promedio}")
