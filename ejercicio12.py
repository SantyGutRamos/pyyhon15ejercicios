def promedio_ponderado(notas, pesos):
    if len(notas) != len(pesos):
        return "debe haber igual cantidad de notas que de pesos"
    suma_productos = sum([nota * peso for nota, peso in zip(notas, pesos)])
    suma_pesos = sum(pesos)

    if suma_pesos == 0:
        return 0
        
    return suma_productos / suma_pesos

print("     Ingrese notas y pesos de 3 asignaturas")

lista_notas = []
lista_pesos = []
for i in range(3):
    try:
        nota = float(input(f"Nota de Asignatura {i+1} (0-20): "))
        peso = float(input(f"Peso o Créditos de Asignatura {i+1}: "))
        lista_notas.append(nota)
        lista_pesos.append(peso)
    except ValueError:
        print("ingresar numeros no letras")
        exit() 
resultado = promedio_ponderado(lista_notas, lista_pesos)
print(f"El promedio ponderado es: {resultado:.2f}")