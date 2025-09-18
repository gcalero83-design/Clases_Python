"""
1. Crea 2 variables enteras, 2 variables flotantes, 2 variables string, 1 variable string
2. Suma de una variable entera con la variable string numérica, # Necesitamos convertir string_num a entero
3. Suma de las 2 variables enteras + string numérica + una variable flotante
4. Módulo de las variables enteras
5. Parte entera de la división de las variables enteras
6. Potencia usando una variable flotante y la variable entera como exponente
# Mostrar strings y boolean para comprobar que existen
"""
entero1 = 56
entero2 = 9

flotante1 = 9.8
flotante2 = 3.6

nombre = "Gustavo"
apellido = "Calero"

num = "5"

booleano = True

suma1 = entero1 + int(num)
print("Suma de entero1 + string_num:", suma1)

suma2 = entero1 + entero2 + int(num) + flotante1
print("Suma de enteros + string_num + flotante1:", suma2)

modulo = entero1 % entero2
print("Módulo (entero1 % entero2):", modulo)

division_entera = entero1 // entero2
print("División entera (entero1 // entero2):", division_entera)

potencia = flotante1 ** entero2
print("Potencia (flotante1 ** entero2):", potencia)

print("string1:", nombre)
print("string2:", apellido)
print("Booleano:",booleano)