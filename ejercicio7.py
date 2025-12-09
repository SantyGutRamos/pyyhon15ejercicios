while True:
    try:
        entrada = input("Ingrese un número entero positivo : ")
        n = int(entrada)
        
        if n > 0:
            break 
        else:
            print("Error: El número debe ser positivo. Intente de nuevo.")

    except ValueError:
        print("Error: Ingrese un número entero válido. Intente de nuevo.")

suma_pares = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        suma_pares += i

print(f"\nLa suma de todos los números pares desde 1 hasta {n} es: {suma_pares}")