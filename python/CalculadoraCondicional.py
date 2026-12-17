print("------------BIENVENIDOS--------------")
print("----------CALCULADORA-----------------")

while True:
    print("¿Qué operación debemos utilizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Radicación")
    print("7. Salir")
    print("-------------------------------------")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))
        print("El resultado de la suma es", num1 + num2)

    elif opcion == "2":
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))
        print("El resultado de la resta es", num1 - num2)

    elif opcion == "3":
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))
        print("El resultado de la multiplicación es", num1 * num2)

    elif opcion == "4":
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))
        
        if num2 == 0:
            print("No se puede dividir entre cero.")
        else:
            print("El resultado de la división es", num1 / num2)

    elif opcion == "5":
        num1 = int(input("Ingresa el número base: "))
        num2 = int(input("Ingresa el exponente: "))
        print("El resultado de la potencia es", num1 ** num2)

    elif opcion == "6":
        num = int(input("Ingresa el número: "))
        indice = int(input("Ingresa el índice de la raíz: "))
        
        if num < 0 and indice % 2 == 0:
            print("No existe una raíz real con índice par.")
        elif indice == 0:
            print("El índice de la raíz no puede ser cero.")
        else:
            print("El resultado de la radicación es", num ** (1 / indice))

    elif opcion == "7":
        print("Gracias por usar mi calculadora")
        break

    else:
        print("Opción inválida. Intenta nuevamente.")

    print("================================")

print("================================")
print("       ¡HASTA PRONTO!")
print("================================")