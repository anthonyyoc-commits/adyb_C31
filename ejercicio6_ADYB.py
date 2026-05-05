#ADYB

def calcular_media(lista):
    if not lista:  # Protección por si la lista está vacía
        return 0

    suma_total = sum(lista)
    cantidad_elementos = len(lista)

    return suma_total / cantidad_elementos


# Ejemplo de uso:
numeros = [10, 20, 30, 40, 50]
print(f"La media es: {calcular_media(numeros)}")