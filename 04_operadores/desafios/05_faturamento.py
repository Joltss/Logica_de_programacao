anterior = float(input("Faturamento anterior positivo: "))
atual = float(input("Faturamento atual: "))

dife = atual - anterior
sla = dife / anterior
porce = dife * sla / 100

print(f"diferença: R$ {dife:.2f}")
print(f"variação: {porce:.2f}%")

# Calcule a diferença entre os faturamentos.

# Calcule a variação percentual.

# Apresente os resultados.
