edad=int(input("Ingrese su eddad: "))
nota1=float(input("Ingrese su primera nota: "))
nota2=float(input("Ingrese su segunda nota: "))
nota3=float(input("Ingrese su tercera nota: "))
promedio=(nota1+nota2+nota3)/3
if edad<=18 and promedio >=12:
    print("Usted es apto para recibir la beca ")
else: 
    print("Usted no puede recibir la beca ")