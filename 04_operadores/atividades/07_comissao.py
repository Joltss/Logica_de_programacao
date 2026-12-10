nome = input("vendedor: ")
salario = float(input("salário fixo: "))
vendas = float(input("total de vendas: "))

TAXA_COMISSAO = 5

comissao = vendas * TAXA_COMISSAO /100
renumeracao = salario + comissao

print(f"vendedor: {nome}")
print(f"comissao: R$ {comissao:.2f}")
print(f"renumeração: R$ {renumeracao:.2f}")