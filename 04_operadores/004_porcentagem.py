valor = float(input("digite um valor:"))
porcentagem = float(input("digite um valor %:"))
calcular = (valor * porcentagem)/ 100
print("="*40)
print("CÁLCULO PORCENTAGEM")
print("="*40)
print(f"valor da porcentagem: R$ {valor:.2f}")
print(f"porcentagem: {porcentagem:.2f}")
print(f"valor da multa: {calcular:.2f}")