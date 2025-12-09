def contar_vocales(texto):
  
    conteo_vocales = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    total_vocales = 0

    texto_minuscula = texto.lower()

    for letra in texto_minuscula:
        if letra in conteo_vocales: 
            conteo_vocales[letra] += 1 
            total_vocales += 1

    return total_vocales, conteo_vocales

frase = input("Ingrese un texto o frase: ")

total, detalle = contar_vocales(frase)

print(f"\nNúmero TOTAL de vocales encontradas: {total}")
print("Detalle por vocal:")

for vocal, cantidad in detalle.items():
    if cantidad > 0:
        print(f"  - Vocal '{vocal}': {cantidad}")