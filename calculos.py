nomeComprador = 'Ana Maria'
produto = 'Celular'
precoProduto = 1507.27
quantidade = 3
# ou
total = quantidade*precoProduto

print('Nome do comprador: ', nomeComprador)
print('Produto: ', produto)
print('Quantidade: ', quantidade)
print('Preço do produto: R$', precoProduto, ',00')
print('Valor total: R$', quantidade*precoProduto, ',00')
# ou
print('Valor total: R$', total, ',00')
# ou
print(f'Valor total: R$ {total},00')

# formatando dizimas: .2f = . duas casas formatação
print(f'Valor total: R$ {total:.2f}')