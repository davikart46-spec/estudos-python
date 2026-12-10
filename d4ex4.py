# Separe os numeros pares e impares de uma lista
numeros = [3, 8, 15, 22, 7, 10, 1, 4]
pares = []
impares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
print('Pares:', pares)
print('Ímpares:', impares)
