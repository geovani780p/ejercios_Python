partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]

jugadores = {}

for i in partidas:
    nombre = i[0]
    puntos = i[2]

    if nombre in jugadores:
        jugadores[nombre] = jugadores[nombre] + puntos
    else:
        jugadores[nombre] = puntos

print(jugadores)

mapas = set()

for i in partidas:
    mapas.add(i[1])

print(mapas)

promedio = {}

for nombre in jugadores:
    total = 0
    veces = 0

    for i in partidas:
        if i[0] == nombre:
            total = total + i[2]
            veces = veces + 1

    promedio[nombre] = total / veces

print(promedio)

mapa_puntos = {}

for i in partidas:
    mapa = i[1]
    puntos = i[2]

    if mapa in mapa_puntos:
        mapa_puntos[mapa] = mapa_puntos[mapa] + puntos
    else:
        mapa_puntos[mapa] = puntos

mayor = 0
mejor = ""

for mapa in mapa_puntos:
    if mapa_puntos[mapa] > mayor:
        mayor = mapa_puntos[mapa]
        mejor = mapa

print(mejor)
