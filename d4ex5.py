# Verifique se um nome esta na lista de convidados
convidados = ['ana', 'bruno', 'carla', 'davi']
nome = input('Seu nome: ').lower()
if nome in convidados:
    print('Pode entrar!')
else:
    print('Você não está na lista.')
