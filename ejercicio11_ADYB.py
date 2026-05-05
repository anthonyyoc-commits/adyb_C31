#ADYB
import string


def contar_palabras(texto):
    """
    Limpia el texto, lo divide en palabras y cuenta su frecuencia.
    """
    # 1. Convertimos a minúsculas para que 'Hola' y 'hola' sean lo mismo
    texto = texto.lower()

    # 2. Eliminamos signos de puntuación para limpiar las palabras
    # Esto quita: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    texto = texto.translate(str.maketrans('', '', string.punctuation))

    # 3. Dividimos el texto en una lista de palabras
    palabras = texto.split()

    # 4. Creamos el diccionario de frecuencias
    frecuencias = {}
    for p in palabras:
        frecuencias[p] = frecuencias.get(p, 0) + 1

    return frecuencias


def palabra_mas_repetida(diccionario):
    """
    Busca la palabra con mayor frecuencia en el diccionario.
    """
    if not diccionario:
        return None

    # Buscamos la clave (palabra) con el valor (frecuencia) máximo
    palabra_top = max(diccionario, key=diccionario.get)
    frecuencia_top = diccionario[palabra_top]

    return (palabra_top, frecuencia_top)


# --- Ejemplo de uso ---
frase = "¡Hola mundo! Este es un mundo de Python, y Python es genial."

# Primera función
dicc_frecuencias = contar_palabras(frase)
print(f"Diccionario de frecuencias: {dicc_frecuencias}")

# Segunda función
resultado = palabra_mas_repetida(dicc_frecuencias)
print(f"La palabra más repetida es: {resultado}")