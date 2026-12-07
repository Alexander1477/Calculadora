#========================
#FUNCION CON LAS FORMULAS
#========================

import os
from formulas import(
    formula_general
)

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