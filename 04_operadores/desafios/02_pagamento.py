DESCONTO_AVISTA = 10
TAXA_PARCELAMENTO = 6

valor = float(input("Valor da compra: "))
parcelas = int(input("Número positivo de parcelas: "))

desconto = valor * DESCONTO_AVISTA / 100
valortaxa = valor * TAXA_PARCELAMENTO / 100
valorcdesconto = valor - desconto
valorctaxa = valor + valortaxa
valordparcela = valorctaxa / parcelas

print("="*40)
print(f"valor da compra: R$ {valor:.2f}".replace(".",","))
print(f"quantidade de parcelas: {parcelas:.2f}")
print("COM DESCONTO")
print("-"*40)
print(f"valor com desconto: R$ {valorcdesconto:.2f}".replace(".",","))
print("-"*40)
print("SIMULAR COMPRA PARCELADA")
print(f"valor com taxa: R$ {valorctaxa:.2f}".replace(".",","))
print(f"valor da parcela: {parcelas} x de {valortaxa}".replace(".",","))
print("="*40)
# Calcule o desconto à vista.

# Calcule o valor final à vista.

# Calcule o acréscimo do parcelamento.

# Calcule o valor total parcelado.

# Calcule o valor de cada parcela.

# Apresente as duas opções.
