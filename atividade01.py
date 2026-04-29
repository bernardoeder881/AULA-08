def calcdobro(x):
    r = x * 2
    return r


def calcquadrado(x):
    r = x**2
    return r


#início
n = int(input('Digite um número: '))
dobro = calcdobro(n)
quadrado = calcquadrado(n)
print(f'O dobro é {dobro} e o quadrado é {quadrado}')