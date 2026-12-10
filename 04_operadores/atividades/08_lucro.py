receita = float(input("fatutamento positivo: "))
custos = float(input("custos: "))
despesas = float(input("despesas: "))

lucro = receita - custos - despesas
margem = lucro / receita * 100

print(f"resultado: R$ {lucro:.2f}")
print(f"margem: R$ {margem:.2f}")
