#======================
#BIBLIOTECAS A USAR
import time
import sys
import os
import math
import cmath
#======================

#VARIABLES
sep_guion = "-" * 40
sep_guion_bajo = "_" * 40
sep_igual = "=" * 40

est_fase1 = 0

#======================================================
#FUNCION ESCRIBIR
def escribir(texto, velocidad=0.03):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidad)
    print() # Para dar el salto de línea al final
#======================================================

#=======================================================================================================================
#=======================================================================================================================

#--------------------------------------------
#SELECCIONAR CUANTOS TERMINOS SE VAN A SUMAR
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

#=======================================================================================================================
#=======================================================================================================================

#-------------------
#FORMULA GENERAL
def formula_general():
    while True:
        a = float(input("Introduce el valor de a: "))
        if a == 0:
            print("el valor de 'a' no puede valer 0.")
            continue
        b = float(input("Introduce el valor de b: "))
        c = float(input("Introduce el valor de c: "))
        discriminante = (b * b) - (4 * a * c)
        if discriminante >= 0:
            raiz = math.sqrt(discriminante)
            x1 = (- b + raiz)/(2 * a)
            x2 = (- b - raiz)/(2 * a)
            print(f"x1 = {x1}")
            print(f"x2 = {x2}")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
        else:
            print(f"La discriminante es negativa: {discriminante}, no tiene solucion.")
            input("\nPresiona ENTER para continuar...")
            os.system("cls")
            return
#-------------------

#===================================
#FUNCION CON LAS OPERACIONES BASICAS
#===================================
def operaciones_basicas():
    global est_fase1

    opcion = 0
    print("Que deseas realizar?")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Regresar")

    opcion = int(input("Opcion requerida:"))

    #LIMPIAR TERMINAL
    os.system("cls")

    if opcion == 1:
        opcion = 0
        ant_suma()
        est_fase1 = 0

    elif opcion == 2:
        opcion = 0
        ant_resta()
        est_fase1 = 0

    elif opcion == 3:
        opcion = 0
        ant_multiplicacion()
        est_fase1 = 0

    elif opcion == 4:
        opcion = 0
        ant_division()
        est_fase1 = 0

    elif opcion == 5:
        opcion = 0
        est_fase1 = 0

#========================
#FUNCION CON LAS FORMULAS
#========================
def formulas():
    global est_fase1

    opcion = 0
    print("Que deseas realizar?")
    print("1. Formula general")
    print("2. Binomios cuadrados")
    print("3. Diferencia de binomios")
    print("4. Regresar")

    opcion = int(input("Opcion requerida:"))

    #LIMPIAR TERMINAL
    os.system("cls")

    if opcion == 1:
        opcion = 0
        formula_general()
        est_fase1 = 0

    elif opcion == 4:
        opcion = 0
        est_fase1 = 0

#============
#MENU INICIAL
#============
while est_fase1 == 0:
    print(sep_igual)
    print("Bienvenido!!!")
    print(sep_igual)
    print("Que desea realizar?")
    print(sep_guion)
    print("1. Operaciones basicas")
    print(sep_guion)
    print("2. Formulas")
    print(sep_guion)
    print("3. Cerrar programa")
    print(sep_guion)
    est_fase1 = int(input("Opcion requerida: "))

    #LIMPIAR TERMINAL
    os.system("cls")

    if est_fase1 == 1:
        operaciones_basicas()

    elif est_fase1 == 2:
        formulas()

    elif est_fase1 == 3:
        break

    else:
        print(sep_igual)
        print("Opcion no valida!")
        print(sep_igual)
        time.sleep(2.5)
        est_fase1 = 0