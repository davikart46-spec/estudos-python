# Funcao que conta quantas vogais tem uma frase
def contar_vogais(texto):
    total = 0
    for letra in texto.lower():
        if letra in 'aeiouáéíóúâêôãõ':
            total += 1
    return total


frase = input('Digite uma frase: ')
print('Vogais:', contar_vogais(frase))
