edad = int(input("Ingresar tu edad "))

if edad >= 60:
    print("Adulto mayor")
elif edad >= 18:
    print("Adulto")
elif edad >= 13:
    print("Adolescente")
else:
    print("Niño")