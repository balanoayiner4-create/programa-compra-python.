productos = [
    {"nombre": "Cuaderno", "precio": 5000, "cantidad": 2},
    {"nombre": "Lápiz", "precio": 2000, "cantidad": 3}
]


def calcular_subtotal(precio, cantidad):
    return precio * cantidad


def formato_pesos(valor):
    return "$" + format(valor, ",").replace(",", ".")


total = 0

print("================================")
print("       PROGRAMA DE COMPRAS")
print("================================")

for producto in productos:
    precio = producto["precio"]
    cantidad = producto["cantidad"]

    if precio < 0 or not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        print("Producto inválido")
        continue

    subtotal = calcular_subtotal(precio, cantidad)

    print("Producto:", producto["nombre"])
    print("Precio:", formato_pesos(precio))
    print("Cantidad:", cantidad)
    print("Subtotal:", formato_pesos(subtotal))
    print("--------------------------------")

    total += subtotal

print("TOTAL DE LA COMPRA:", formato_pesos(total))
print("================================")