produto = "Computador"
preco = 201.99
qtd =  input("Quantas unidades deseja comprar? ")
qtd = int(qtd) #cast
resultado = qtd*preco
nomeCliente = input("Nome completo: ")
docCliente = input("CPF: ")

if qtd >= 5:
    resultado = resultado * 0.1



print('................................')
print('PRODUTO:......', produto)
print('VALOR DO PRODUTO:......R$', preco)
print('UNIDADES:......', qtd)
print(f"VALOR TOTAL:......R$ {resultado:.2f}")
print("________________________________")
print('CLIENTE: ', nomeCliente)
print('CPF: ', docCliente)