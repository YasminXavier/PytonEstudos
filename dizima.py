
print('Calculo de IMC')
peso = input('Digite seu peso: ')
peso = float(peso) # convertendo a informação recebida como string para float
altura = input('Digite sua altura: ')
altura = float(altura)
resultado = peso/altura
print(f'Peso: {peso}kg')
print(f'Altura: {altura}m')
print(f'ÍMC: {resultado:.1f}')