def calcimc (p,a):
    i = p / (a**2)
    return i

#Início

resposta = 'S'
while resposta != 'N':
    p = float(input('Informe um o peso e kg: '))
    a = float(input('Informe a altura em metros: '))
    imc = calcimc(p,a)
    match imc:
        case imc if imc < 16.9 :
            classificação = 'Muito abaixo do peso'
        case imc if 17 <= imc <= 18.4:
            classificação = 'Abaixo do peso'
        case imc if 18.5 <= imc <= 24.9:
            classificação = 'Peso normal'
        case imc if 25 <= 29.9:
             classificação = 'Acima do peso'
        case imc if 30 <= imc <= 34.9:
            classificação = 'Obesidade grau I'
        case imc if 35 <= imc <= 40:
            classificação = 'Obesidade grau II'
        case imc if imc > 40:
            classificação = 'Obesidade grau III'
        case _:
            classificação = 'Opção Inválida'
    print(f' O Valor do IMC é {imc} e a classificação é {classificação}')
    resposta = input('Continuar S ou N?').upper().strip()
  
