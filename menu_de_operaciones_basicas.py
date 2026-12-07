#===================================
#FUNCION CON LAS OPERACIONES BASICAS
#===================================

import os

from operaciones_basicas import(
    ant_suma,
    ant_resta,
    ant_multiplicacion,
    ant_division
)

def operaciones_basicas():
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

    elif opcion == 2:
        opcion = 0
        ant_resta()

    elif opcion == 3:
        opcion = 0
        ant_multiplicacion()

    elif opcion == 4:
        opcion = 0
        ant_division()

    elif opcion == 5:
        opcion = 0
        return