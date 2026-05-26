# ==========================================
# FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 5
# ==========================================

# Matriz de datos:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Carlos", 8, 9, 8, 9, 8],
    ["Laura", 7, 8, 7, 8, 7],
    ["Andrés", 10, 9, 10, 9, 8],
    ["Sofía", 8, 8, 8, 8, 8]
]

# Función para calcular horas y clasificación
def calcular_jornada(horas):
    
    total_horas = sum(horas)
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    
    return total_horas, clasificacion


# Encabezado
print("======================================")
print("REPORTE SEMANAL DE HORAS TRABAJADAS")
print("======================================")

# Recorrer matriz
for recurso in recursos:
    
    nombre = recurso[0]
    horas = recurso[1:]
    
    total, clasificacion = calcular_jornada(horas)
    
    print(f"\nRecurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
