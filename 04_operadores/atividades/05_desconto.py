produto = input("produto: ")
preço = float(input("preço unitario: "))
quantidade = int(input("quantidae : "))
percentual = float(input("desconto (%): "))

subtotal = preço * quantidade
desconto = subtotal * percentual / 100
total = subtotal - desconto

print(f"produto : {produto}")
print(f"subtotal: R$ {subtotal:.2f}")
print(f"desconto: R$ {desconto:.2f}")
print(f"total: R$ {total:.2f}")
