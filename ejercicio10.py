def mcd(a, b):

    while b: 

        resto = a % b 
        a = b
        b = resto
    return a

try:
    num1 = int(input("Ingresar primer"))
    num2 = int(input("Ingrese segundo "))
    
    resultado_mcd = mcd(num1, num2)
    print(f"El maximo comun divisor de {num1} y {num2} es: {resultado_mcd}")
except ValueError:
    print("Porfavor ingresar con un numero entero" )
