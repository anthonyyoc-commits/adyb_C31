#ADYB
def analizar_muestra(lista):
    if not lista:
        return {"media": 0, "varianza": 0, "desviacion_tipica": 0}

    n = len(lista)

    # 1. Calcular la Media
    media = sum(lista) / n

    # 2. Calcular la Varianza (poblacional)
    # Suma de los cuadrados de las diferencias respecto a la media
    suma_cuadrados_dif = sum((x - media) ** 2 for x in lista)
    varianza = suma_cuadrados_dif / n

    # 3. Calcular la Desviación Típica
    desviacion = varianza ** 0.5

    return {
        "media": media,
        "varianza": varianza,
        "desviacion_tipica": desviacion
    }


# Ejemplo de uso:
muestra = [1, 2, 3, 4, 5]
resultados = analizar_muestra(muestra)
print(resultados)