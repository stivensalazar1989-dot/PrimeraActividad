"""Calcula la longitud de la circunferencia y 
el área del circulo dado el radio."""
#las siguientes lineas sirven para limpiar la terminal
import os
def limpiar_terminal():
    os.system("cls")
limpiar_terminal()

from math import pi

radio=float(input("digite el valor del radio en cm: "))
long_circulo=(2*pi*radio)
area_circulo=(pi*radio**2)
print(f"la longitud del circulo es: {long_circulo} cm")
print(f"el area del circulo es: {area_circulo} cm^2")
