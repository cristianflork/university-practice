while True:
    operador= input(" Ingrese el tipo de operacion matematica (suma, resta, multiplicacion o division): ")
    num1= float(input("ingrese el primer numero: "))
    num2= float(input("Ingrese el segundo numero: "))
    if operador == 'suma' : 
        resultado = num1 + num2
    elif operador == 'resta' :
        resultado = num1 - num2 
    elif operador == 'multiplicacion' : 
        resultado = num1 * num2
    elif operador == 'division' : 
        resultado = num1 / num2 
    else:
        print("Operador no valido ")
        continue
    print("El resultado es: ", resultado)
    respuesta= input ("desea realizar otra operacion? (si/no): ")
    if respuesta == "no":
        print("Hasta luego, vuelva pronto")
        break