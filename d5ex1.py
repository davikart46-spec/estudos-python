# Funcao que diz se um numero e par
def eh_par(n):
    return n % 2 == 0


n = int(input('Digite um número: '))
if eh_par(n):
    print('É par')
else:
    print('É ímpar')
