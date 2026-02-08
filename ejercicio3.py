inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

categorias = {}

for producto in inventario:
    cat = producto["categoria"]
    prod = producto["producto"]

    if cat not in categorias:
        categorias[cat] = []

    categorias[cat].append(prod)

print(categorias)


agotados = set()

for producto in inventario:
    if producto["stock"] == 0:
        agotados.add(producto["producto"])

print(agotados)


bajo = []

for producto in inventario:
    if producto["stock"] < 5:
        bajo.append(producto["producto"])

bajo = tuple(bajo)
print(bajo)


total = {}

for producto in inventario:
    cat = producto["categoria"]

    if cat in total:
        total[cat] = total[cat] + 1
    else:
        total[cat] = 1

print(total)
