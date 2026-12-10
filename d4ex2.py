# Mostre o maior, o menor e a media de uma lista
numeros = []
for i in range(5):
    numeros.append(float(input('Digite um número: ')))
print('Maior:', max(numeros))
print('Menor:', min(numeros))
print('Média:', sum(numeros) / len(numeros))
