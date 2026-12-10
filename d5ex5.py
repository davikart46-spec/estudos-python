# Calculadora usando funcoes (versao melhorada do d2ex7)
def calcular(n1, operacao, n2):
    if operacao == '+':
        return n1 + n2
    elif operacao == '-':
        return n1 - n2
    elif operacao == '*':
        return n1 * n2
    elif operacao == '/':
        if n2 == 0:
            return 'não dá para dividir por zero'
        return n1 / n2
    return 'operação inválida'


n1 = float(input('Primeiro número: '))
operacao = input('Operação (+ - * /): ')
n2 = float(input('Segundo número: '))
print('Resultado:', calcular(n1, operacao, n2))
