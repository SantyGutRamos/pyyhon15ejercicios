def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def primos_en_rango(inicio, fin):
    lista_primos = []
    if inicio > fin:
        inicio, fin = fin, inicio 
    for numero in range(inicio, fin + 1):
        if es_primo(numero):
            lista_primos.append(numero) 
            
    return lista_primos
try:
    inicio = int(input("Ingrese el inicio del rango: "))
    fin = int(input("Ingrese el fin del rango: "))
    
    primos_encontrados = primos_en_rango(inicio, fin)
    
    print(f"\nNúmeros primos entre {inicio} y {fin}:")
    print(primos_encontrados)
    
except ValueError:
    print("ingresar numero entero")