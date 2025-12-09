n = int(input("Ingrese un numero entero : "))
suma_pares = 0

for i in range(1, n + 1):
    if i % 2 == 0:
      suma_pares += i 

print(f"La suma de todos los números pares desde 1 hasta {n} es: {suma_pares}")