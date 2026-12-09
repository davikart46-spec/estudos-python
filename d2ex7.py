n1 = float(input('Primeiro número: '))
operacao = input('Operação (+ - * /): ')
n2 = float(input('Segundo número: '))

if operacao == '+':
    print('Resultado:', n1 + n2)
elif operacao == '-':
    print('Resultado:', n1 - n2)
elif operacao == '*':
    print('Resultado:', n1 * n2)
elif operacao == '/':
    print('Resultado:', n1 / n2)
else:
    print('Operação inválida')