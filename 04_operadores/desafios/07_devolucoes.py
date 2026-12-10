vendidos = int(input("Quantidade vendida positiva: "))
devolvidos = int(input("Quantidade devolvida: "))
preco = float(input("Preço unitário: "))
 
vendadev = vendidos - devolvidos
bruto = vendidos * preco
valordevol = devolvidos * preco
fatuposdevo = bruto - valordevol
percentual = valordevol / bruto * 100

print(f"quantidade líquida vendida: {vendadev}")
print(f"faturamento bruto: R$ {bruto}")
print(f"valor das devoluções: R$ {valordevol}")
print(f"faturamento após as devoluções: R$ {fatuposdevo}")
print(f"percentual das devoluções: {percentual}%")


# Calcule a quantidade líquida vendida.

# Calcule o faturamento bruto.

# Calcule o valor das devoluções.

# Calcule o faturamento após devoluções.

# Calcule o percentual de devoluções.

# Apresente o relatório.
