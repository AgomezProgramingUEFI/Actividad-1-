edad = int(input("Ingrese su edad: "))

if edad <= 13:
    print("Eres un niño")
elif edad > 13 and edad < 18:
    print("Eres un adolescente")
elif edad >= 18 and edad < 65:
    print("Eres un adulto")
elif edad > 65:
    print("Eres un adulto mayor")