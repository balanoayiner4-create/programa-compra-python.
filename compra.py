productos = [
    {"nombre": "Cuaderno", "precio": 5000, "cantidad": 2},
    {"nombre": "Lápiz", ñ"precio": 2000, "cantidad": 3}
]


def calcular_subtotal(precio, cantidad):
    return precio * cantidad


total = 0

for producto in productos:
    precio = producto["precio"]
    cantidad = producto["cantidad"]

    if precio < 0 or not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        print("Producto inválido")
        continue

    subtotal = calcular_subtotal(precio, cantidad)
    print(producto["nombre"], subtotal)
    total += subtotal

print("Total de compra:", total)