ventas = [
    ("Ana", "Enero", "Laptop", 2, 15000),
    ("Luis", "Enero", "Mouse", 10, 250),
    ("Ana", "Febrero", "Laptop", 1, 15000),
    ("Luis", "Febrero", "Teclado", 5, 800),
    ("Ana", "Enero", "Mouse", 3, 250),
]

ingresos_por_empleado = {}
for i in range(len(ventas)):
    empleado = ventas[i][0]
    cantidad = ventas[i][3]
    precio = ventas[i][4]
    total = cantidad * precio
    if empleado in ingresos_por_empleado:
        ingresos_por_empleado[empleado] += total
    else:
        ingresos_por_empleado[empleado] = total

print("Ingresos por empleado:")
print(ingresos_por_empleado)

productos_vendidos = []
for i in range(len(ventas)):
    producto = ventas[i][2]
    if producto not in productos_vendidos:
        productos_vendidos.append(producto)

print("Productos vendidos:")
print(productos_vendidos)

ingresos_por_mes = {}
for i in range(len(ventas)):
    mes = ventas[i][1]
    total = ventas[i][3] * ventas[i][4]
    if mes in ingresos_por_mes:
        ingresos_por_mes[mes] += total
    else:
        ingresos_por_mes[mes] = total

print("Ingresos por mes:")
print(ingresos_por_mes)

mayor_ingreso = 0
empleado_top = ""
for nombre in ingresos_por_empleado:
    if ingresos_por_empleado[nombre] > mayor_ingreso:
        mayor_ingreso = ingresos_por_empleado[nombre]
        empleado_top = nombre

print("Empleado con más ingresos:")
print(empleado_top)

