#======================
#BIBLIOTECAS A USAR
import time
import sys
import os
from menu_de_operaciones_basicas import operaciones_basicas
from menu_de_formulas import formulas
#======================

#VARIABLES
sep_guion = "-" * 40
sep_guion_bajo = "_" * 40
sep_igual = "=" * 40

#======================================================
#FUNCION ESCRIBIR
def escribir(texto, velocidad=0.03):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidad)
    print() # Para dar el salto de línea al final
#======================================================

#============
#MENU INICIAL
#============
while True:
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