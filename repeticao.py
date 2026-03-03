while True:
    produto = input("PRODUTO: ")
    valor = input(" VALOR: R$ ")
    valor = float(valor)
    maisUm = input("Deseja cadastrar um novo produto? SIM[s] ou NÃO[n]")
    # = recebe ; == igual
    if maisUm == 'n':
        break
print('Aqui está a lista dos produtos cadastrados')
print(f'PRODUTO: .......... {produto}')
print(f'VALOR:.............R$ {valor:.2f}')
