# Leia 5 numeros, guarde numa lista e mostre a lista
numeros = []
for i in range(5):
    numeros.append(int(input(f'Digite o {i + 1}º número: ')))
print('Você digitou:', numeros)
