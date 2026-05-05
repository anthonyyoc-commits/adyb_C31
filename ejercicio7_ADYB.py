#ADYB
def cuadrados_lista(numeros):
    resultado = []
    for n in numeros:
        resultado.append(n ** 2)
    return resultado

# Prueba
mi_lista = [2, 4, 6]
print(cuadrados_lista(mi_lista))  # Salida: [4, 16, 36]