#ADYB


import math

def area_circulo(radio):
    return math.pi * (radio ** 2)

def volumen_cilindro(radio, altura):
    # Usamos la función anterior para obtener el área de la base
    base = area_circulo(radio)
    return base * altura

# Ejemplos de uso:
print(f"Área: {area_circulo(5):.2f}")
print(f"Volumen: {volumen_cilindro(5, 10):.2f}")