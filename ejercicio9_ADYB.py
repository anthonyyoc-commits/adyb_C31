#ADYB
def calcular_mcd(a, b):
    """
    Calcula el Máximo Común Divisor usando el algoritmo de Euclides.
    """
    while b:
        a, b = b, a % b
    return a

def calcular_mcm(a, b):
    """
    Calcula el Mínimo Común Múltiplo basándose en el MCD.
    """
    if a == 0 or b == 0:
        return 0
    # Aplicamos la fórmula: MCM(a,b) = |a*b| / MCD(a,b)
    return abs(a * b) // calcular_mcd(a, b)

# --- Ejemplo de ejecución ---
n1 = 12
n2 = 18

mcd_resultado = calcular_mcd(n1, n2)
mcm_resultado = calcular_mcm(n1, n2)

print(f"Para los números {n1} y {n2}:")
print(f"El MCD es: {mcd_resultado}")
print(f"El MCM es: {mcm_resultado}")