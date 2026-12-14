quantidade = int(input("quantidade de produtos"))

capacidade = 12

caixas = quantidade // capacidade
sobras = quantidade % capacidade

print("caixas completas: ",caixas)
print("sobras restantes: ",sobras)