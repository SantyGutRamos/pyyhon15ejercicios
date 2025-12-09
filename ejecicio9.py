def invertir_cadena(cadena): 
    return cadena[::-1]

texto_original = input("Ingrese una palabra o frase: ")

texto_invertido = invertir_cadena(texto_original)
  
print(f"Texto original: {texto_original}")
print(f"Texto invertido: {texto_invertido}")

if texto_original.lower().replace(" ", "") == texto_invertido.lower().replace(" ", ""):
    print("Prueba con es un gato gaa")