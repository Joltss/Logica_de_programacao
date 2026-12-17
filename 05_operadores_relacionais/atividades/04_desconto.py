total = float(input("Total da compra: "))
cliente = input("Cliente fidelidade (s/n): ").strip().lower()
elegivel = (total >= 200) or (cliente == "s")
print("Elegível para desconto:", elegivel)
