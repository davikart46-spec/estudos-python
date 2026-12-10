# Dia 4: listas

frutas = ['maçã', 'banana', 'uva']
print(frutas[0])        # primeiro item
print(len(frutas))      # quantidade de itens

frutas.append('manga')  # adiciona no final
frutas.remove('banana') # remove um item

for fruta in frutas:
    print('Eu gosto de', fruta)
