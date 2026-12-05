#Problema Final: Horas trabajadas por equipo 
#Matriz[Nombre, lunes , martes, miercoles, jueves, viernes]

matriz = [
    ["Ana",8,8,8,8,8],
    ["Juan",9,9,8,9,8],
    ["Marria",7,8,7,8,7],
    ["Pedro",8,9,9,8,9]
]

#Modeulo: Calcula el total y clasifica la jornada de trabajo de cada empleado
def clasificar_jornada(fila):
    nombre = fila[0]
    total = sum(fila[1:]) #suma de lunes a viernes

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar"

    return nombre, total, clasificacion

#Salida: Imprime el total de horas trabajadas y la clasificacion de cada empleado
print("Nombre \tTotal Horas semanales \tClasificacion")
print("-----------------------------------------------------")

for recurso in matriz:
    nombre, total, clasificacion = clasificar_jornada(recurso)
    print(f"{nombre} \t{total} \t{clasificacion}")