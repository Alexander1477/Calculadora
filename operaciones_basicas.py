#--------------------------------------------
#SELECCIONAR CUANTOS TERMINOS SE VAN A SUMAR

import time
import os

def ant_suma():
    while True:
        print("Cuantos terminos deseas sumar?")
        print("(Maximo 4)")
        opcion = int(input("Opcion requerida:"))

        if opcion == 1:
            print("Debes seleccionar 2 como minimo.")
            opcion = 0
            time.sleep(2)
            os.system("cls")
        elif opcion == 2:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            r = a + b
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 3:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            r = a + b + c
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 4:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            d = float(input("Introduce un valor: "))
            r = a + b + c + d
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        else:
            print("Opcion no valida!")
            time.sleep(2)
            os.system("cls")
#--------------------------------------------

#--------------------------------------------
#SELECCIONAR CUANTOS TERMINOS SE VAN A RESTAR
def ant_resta():
    while True:
        print("Cuantos terminos deseas restar?")
        print("(Maximo 4)")
        opcion = int(input("Opcion requerida:"))

        if opcion == 1:
            print("Debes seleccionar 2 como minimo.")
            opcion = 0
            time.sleep(2)
            os.system("cls")
        elif opcion == 2:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            r = a - b
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 3:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            r = a - b - c
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 4:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            d = float(input("Introduce un valor: "))
            r = a - b - c - d
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        else:
            print("Opcion no valida!")
            time.sleep(2)
            os.system("cls")
#---------------------------------------------

#--------------------------------------------------
#SELECCIONAR CUANTOS TERMINOS SE VAN A MULTIPLICAR
def ant_multiplicacion():
    while True:
        print("Cuantos terminos deseas multiplicar?")
        print("(Maximo 4)")
        opcion = int(input("Opcion requerida:"))
    
        if opcion == 1:
            print("Debes seleccionar 2 como minimo.")
            opcion = 0
            time.sleep(2)
            os.system("cls")
        elif opcion == 2:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            r = a * b
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 3:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            r = a * b * c
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        elif opcion == 4:
            a = float(input("Introduce un valor: "))
            b = float(input("Introduce un valor: "))
            c = float(input("Introduce un valor: "))
            d = float(input("Introduce un valor: "))
            r = a * b * c * d
            print(f"Tu resultado es {r}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        else:
            print("Opcion no valida!")
            time.sleep(2)
            os.system("cls")
#---------------------------------------------------

#-----------------------------------------------
#SELECCIONAR CUANTOS TERMINOS SE VAN A DIVIDIR
def ant_division():
    print("Cuantos terminos deseas dividir?")
    print("(Maximo 4)")
    opcion = int(input("Opcion requerida:"))
#-----------------------------------------------