# Funcao que calcula a media de duas notas e diz a situacao
def situacao(n1, n2):
    media = (n1 + n2) / 2
    if media >= 7:
        return media, 'aprovado'
    elif media >= 5:
        return media, 'recuperação'
    return media, 'reprovado'


n1 = float(input('Nota 1: '))
n2 = float(input('Nota 2: '))
media, resultado = situacao(n1, n2)
print(f'Média {media:.1f}: {resultado}')
