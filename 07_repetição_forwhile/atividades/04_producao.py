total = 0 
for dia in range(1,6):
    quantidade = int(input(f"produção do dia: {dia}"))
    total += quantidade
print("total: ",total)
print(f"média: {total / 5:.2f}")