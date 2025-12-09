estudiantes = {}
def agregar_estudiante(nombre, nota):
    if 0 <= nota <= 20:
        estudiantes[nombre] = nota
        print(f" Estudiante '{nombre}' agregando nota {nota}.")
    else:
        print(f" Error: ingresar nota de 0-20 para {nombre}.")
def mostrar_lista_completa():
    if not estudiantes:
        print("La lista de estudiantes está vacía.")
        return
    print("\n--- Lista de Estudiantes y Notas ---")

    for nombre, nota in estudiantes.items():
        print(f"  {nombre}: {nota}")

def calcular_estadisticas():
    """Calcula la nota más alta y el promedio."""
    if not estudiantes:
        return
    notas = list(estudiantes.values())
    nota_mas_alta = max(notas)
    estudiantes_destacados = [nombre for nombre, nota in estudiantes.items() if nota == nota_mas_alta]
    promedio_notas = sum(notas) / len(notas)
    print(f"El promedio de todas las notas es: {promedio_notas:}")
    print(f"La nota más alta es {nota_mas_alta}, obtenida por: {', '.join(estudiantes_destacados)}")
agregar_estudiante("Ana", 18)
agregar_estudiante("Luis", 12)
agregar_estudiante("Marta", 20)
agregar_estudiante("Juan", 20)

mostrar_lista_completa()
calcular_estadisticas()