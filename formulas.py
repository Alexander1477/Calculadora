#-------------------
#FORMULA GENERAL

import math
import os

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
