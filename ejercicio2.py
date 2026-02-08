asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

materias = {}

for i in asistencias:
    materia = i[0]
    alumno = i[1]

    if materia not in materias:
        materias[materia] = set()
    materias[materia].add(alumno)

print("Materias:", materias)


alumnos = {}

for i in asistencias:
    nombre = i[1]
    fecha = i[2]

    if nombre not in alumnos:
        alumnos[nombre] = set()
    alumnos[nombre].add(fecha)

print("Alumnos:", alumnos)


mayor = 0
mejor = ""

for nombre in alumnos:
    if len(alumnos[nombre]) > mayor:
        mayor = len(alumnos[nombre])
        mejor = nombre

print("El alumno con mas asistencias es", mejor)
