emails = []
resp = True
while resp:
    emails.insert(0, input("Ingrese un correo electrónico: "))
    resp = input("¿Desea ingresar otro correo electrónico? (s/n): ") == "s"
    if not resp:
        print("¡Gracias por ingresar los correos electrónicos!")
emails.set = set(emails)  # Eliminar duplicados
emails.list(emails.set)  # Convertir de nuevo a lista
print(emails)
