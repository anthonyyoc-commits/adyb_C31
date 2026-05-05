#ADYB
def decimal_a_binario(n):
    """Convierte un número decimal entero a una cadena binaria."""
    if n == 0:
        return "0"

    binario = ""
    numero = abs(n)

    while numero > 0:
        residuo = numero % 2
        binario = str(residuo) + binario
        numero //= 2

    return binario


def binario_a_decimal(binario):
    """Convierte una cadena o número binario a su valor decimal."""
    binario_str = str(binario)
    decimal = 0
    posicion = 0

    # Recorremos la cadena de derecha a izquierda
    for digito in reversed(binario_str):
        if digito == '1':
            decimal += 2 ** posicion
        posicion += 1

    return decimal


# --- Pruebas ---
num_decimal = 25
string_binario = "11001"

print(f"Decimal {num_decimal} a binario: {decimal_a_binario(num_decimal)}")
print(f"Binario {string_binario} a decimal: {binario_a_decimal(string_binario)}") 