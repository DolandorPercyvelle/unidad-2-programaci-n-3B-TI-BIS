"""

 
 Sets.- 
  Es un tipo de datos para tener una coleccion de valores pero no tiene ni indice ni orden

  Set es una colección desordenada, inmutable* y no indexada. No hay miembros duplicados.
"""

print("\033c")

set1 = {"Hola", "123", "123", "Mexico", "Holanda", 123, 3.1416}


set1.add("ganador")

print(set1)

set1.pop()


# ejemplo Crear un programa que solicite los email de los alumnos de la UTD almacenar en una lista y posteriormente mostrar en pantalla los email sin duplicados

""" # Solucion 1
emails = []
email = input("Dame un email: ").strip()
emails.append(email)
email = input("Dame un email: ").strip()
emails.append(email)
email = input("Dame un email: ").strip()
emails.append(email)

# Solucion 2
emails_set = set(emails)
print("Emails sin duplicados:")
for email in emails_set:
    print(email) """
