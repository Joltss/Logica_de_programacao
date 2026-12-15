total = 0 
for i in range(1,6):
    valor = float(input(f"venda {i}: "))
    if valor <= 0:
        print("registro ignorado")
        continue
    total += valor
print(f"total válido: R$ {total:.2f}")
