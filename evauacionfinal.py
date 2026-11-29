datos = [
    ["Maria", 7, 8, 7, 8, 7],
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Carlos", 10, 10, 8, 8, 10]
]

def calcular_jornada(horas):
    total = sum(horas)
    return total

for persona in datos:
    nombre = persona[0]
    horas = persona[1:]
    total = calcular_jornada(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    print(nombre, total, clasificacion)