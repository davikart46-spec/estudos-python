# Jogo de adivinhacao: o computador sorteia um numero de 1 a 10
import random

secreto = random.randint(1, 10)
tentativas = 0
chute = 0
while chute != secreto:
    chute = int(input('Adivinhe o número (1 a 10): '))
    tentativas += 1
    if chute < secreto:
        print('Mais alto!')
    elif chute > secreto:
        print('Mais baixo!')
print(f'Acertou em {tentativas} tentativas!')
