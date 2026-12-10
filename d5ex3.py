# Funcao que converte Celsius para Fahrenheit (reaproveitando o exe10)
def celsius_para_fahrenheit(c):
    return c * 1.8 + 32


for c in [0, 25, 37, 100]:
    print(f'{c}°C = {celsius_para_fahrenheit(c):.1f}°F')
