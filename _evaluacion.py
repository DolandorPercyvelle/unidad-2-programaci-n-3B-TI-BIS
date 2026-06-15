"""
Desarrolle en Python un programa para gestionar ventas en una tienda pequeña. El
sistema debe permitir registrar múltiples productos vendidos en una jornada y
calcular importes, descuentos y totales usando estructuras de control selectivas y
repetitivas.
El programa deberá:
1. Solicitar el nombre del cajero (cadena) y la fecha de la jornada (cadena o
formato simple).
2. Permitir el registro de ventas de manera repetitiva hasta que el usuario indique
que desea terminar (por ejemplo, introduciendo una opción de salida).
3. Para cada venta, capturar: código del producto (cadena), descripción
(cadena), cantidad (entero positivo) y precio unitario (real positivo).
4. Calcular el subtotal de cada venta 𝑠𝑢𝑏𝑡𝑜𝑡𝑎𝑙 = 𝑐𝑎𝑛𝑡𝑖𝑑𝑎𝑑 × 𝑝𝑟𝑒𝑐𝑖𝑜.
5. Aplicar un descuento usando una estructura if o match según el subtotal:
• Subtotal < 500: sin descuento.
subtotal=cantidad×precio
• 500–999.99: 5%.
• 1000–1999.99: 10%.
• ≥ 2000: 15%.
6. Calcular el total a pagar por venta y acumular en variables:
• Total de la jornada.
• Número total de productos vendidos (suma de cantidades).
• Número de ventas registradas.
7. Al terminar, mostrar un resumen de la jornada: datos del cajero, fecha, total de
ventas, número de productos, ticket promedio (total de la jornada / número de
ventas) y la venta de mayor importe.
Restricciones y lineamientos:
• Use validación básica de entrada (no permitir cantidades ni precios negativos
o cero).
• Utilice tipos de datos numéricos adecuados (enteros y reales) y operadores
aritméticos y lógicos.
• Implemente al menos una estructura while y, de forma opcional, una for.
• Integre funciones para mejorar la modularidad: por ejemplo, una función para
capturar una venta y otra para mostrar el resumen.
• Documente el código mediante comentarios que indiquen la finalidad de las
secciones principales
"""
# entrada
cajero = input("nombre del cajero: ")
fecha = input("fecha de la jornada (dd/mm/yyyy): ")
ventas = []
while True:
    codigo = input(
        "código del producto o salir: ")
    if codigo.lower() == 'salir':
        break
    descripcion = input("Ingrese la descripción: ")
    try:
        cantidad = int(input("Ingrese la cantidad: "))
        precio_unitario = float(
            input("Ingrese el precio: "))
        if cantidad <= 0 or precio_unitario <= 0:
            raise ValueError("Cantidad y precio deben ser positivos.")
    except ValueError as e:
        print(f"Error: {e}")
        continue
    ventas.append({"codigo": codigo, "descripcion": descripcion,
                  "cantidad": cantidad, "precio_unitario": precio_unitario})
# proceso
total_jornada = 0
total_productos = 0
venta_mayor = 0
for venta in ventas:
    subtotal = venta["cantidad"] * venta["precio_unitario"]
    if subtotal < 500:
        descuento = 0
    elif subtotal < 1000:
        descuento = 0.05
    elif subtotal < 2000:
        descuento = 0.10
    else:
        descuento = 0.15
    total_venta = subtotal * (1 - descuento)
    total_jornada += total_venta
    total_productos += venta["cantidad"]
    if total_venta > venta_mayor:
        venta_mayor = total_venta
# salida
numero_ventas = len(ventas)
ticket_promedio = total_jornada / numero_ventas if numero_ventas > 0 else 0
print("\nResumen de la jornada:")
print(f"Cajero: {cajero}")
print(f"Fecha: {fecha}")
print(f"Total de ventas: {total_jornada:.2f}")
print(f"Número total de productos vendidos: {total_productos}")
print(f"Número de ventas registradas: {numero_ventas}")
print(f"Ticket promedio: {ticket_promedio:.2f}")
print(f"Venta de mayor importe: {venta_mayor:.2f}")
