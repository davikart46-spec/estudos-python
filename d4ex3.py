# Lista de compras: adicione itens ate digitar 'fim'
compras = []
item = input('Item (ou fim): ')
while item != 'fim':
    compras.append(item)
    item = input('Item (ou fim): ')

print('Sua lista de compras:')
for i, item in enumerate(compras, start=1):
    print(f'{i}. {item}')
