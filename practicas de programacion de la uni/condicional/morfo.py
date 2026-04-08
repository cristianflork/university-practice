edad=int(input("Ingrese su edad: "))
if edad<=18:
    nota1=float(input("Ingrese su primera nota: "))
    nota2=float(input("Ingrese su segunda nota: "))
    nota3=float(input("Ingrese su tercera nota: "))
    promedio=(nota1+nota2+nota3)/3
    if promedio>12:
        print("usted es apto")
    else:
        print("Usted no es apto")
else:
    print("Usted no es apto")

print(f"Su promedio es {promedio}")