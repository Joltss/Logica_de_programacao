meta = int(input("Meta positiva de produção: "))
manha = int(input("Produção da manhã: "))
tarde = int(input("Produção da tarde: "))
noite = int(input("Produção da noite: "))

produtotal = manha + tarde + noite
dife = meta - produtotal
percentual = produtotal / dife * 10

print(f"produçaão total {produtotal:.2f}")
print(f"diferença para a meta {dife:.2f}")
print(f"atingimento da meta {percentual}%")
# Calcule a produção total.

# Calcule a diferença entre a meta e a produção.

# Calcule o percentual de atingimento.

# Apresente os indicadores.
