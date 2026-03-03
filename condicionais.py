nomeCandidato = input("Nome completo: ")
idadeCandidato = input("Idade: ")
idadeCandidato = int(idadeCandidato)
renda = input("Renda: R$ ")
renda = float(renda)

# and ou or

if renda >= 2000 or idadeCandidato >= 18:
    print("Crédito aprovado!")
else:
    print("Crédito negado.")    