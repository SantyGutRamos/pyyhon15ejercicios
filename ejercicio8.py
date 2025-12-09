def es_primo(num):
    if num <= 1:
        return False
        
    for i in range(2, num):
        if num % i == 0:
            return False 
            
    return True

while True:
    try:
        entrada = input("Ingrese un numero para verificar si es primo o colocar -1 para salir")
        if entrada.lower() == '-1':
            break
        
        num_usuario = int(entrada)
        
        if es_primo(num_usuario):
            print(f"El número {num_usuario} es primo.")
        else:
            print(f"El número {num_usuario} NO es primo.")
            
    except ValueError:
        print("No valido.")

print("FIN")