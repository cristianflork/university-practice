edad=int(input("Ingrese su edad: "))
nota1=float(input("Ingrese su primera nota: "))
nota2=float(input("Ingrese su segunda nota: "))
nota3=float(input("Ingrese su tercera nota: "))
promedio=(nota1+nota2+nota3)/3
if edad<=17 and promedio>=17:
    print("usted es apto para recibir la beca")
else:
    print("Usted no es apto para recibir la beca")