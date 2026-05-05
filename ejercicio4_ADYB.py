#ADYB


def calcular_total_factura(cantidad, porcentaje_iva=21):
    total = cantidad + (cantidad * (porcentaje_iva / 100))
    return total

# Ejemplos de uso:
print(calcular_total_factura(100))     # Usa el 21% por defecto (Salida: 121.0)
print(calcular_total_factura(100, 10)) # Usa el 10% (Salida: 110.0)
