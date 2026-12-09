idade = int(input('Qual sua idade? '))
estudante = input('É estudante? (s/n) ')
if idade >= 60 or estudante == 's':
    print('meia entrada')
else:
    print('inteira')