def calcmulta (peso):
    r = (peso - 100) * 4
    return r
   

#Início
peso = float (input('Informe o peso em kg: '))
if peso > 100:
    multa = calcmulta(peso)
    print(f'Multa no valor de R$ {multa:.2f}')
else:
    print('Não há multa!')

 
