# Leia numeros ate o usuario digitar 0 e mostre a soma
soma = 0
n = int(input('Digite um número (0 para parar): '))
while n != 0:
    soma += n
    n = int(input('Digite um número (0 para parar): '))
print('Soma total:', soma)
