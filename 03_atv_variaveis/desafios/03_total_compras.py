# Solicite o nome de dois produtos.
# Solicite o preço de cada um.
# Some os valores.
# Exiba o total.

compra1 = input("qual o primeiro produto:")
compra2 = input("qual o seu segundo produto:")
valor1 = float(input("qual o valor do primeiro produto:"))
valor2 = float(input("qual o valor do segundo produto:"))

print("="*40)
print("RESUMO DA COMPRA")
print("produto 1:",compra1)
print("preço:",valor1)
print("-"*50)
print("produto 2:",compra2)
print("preço:",valor2)
print("-"*50)
print("total da compra:",valor1 + valor2)