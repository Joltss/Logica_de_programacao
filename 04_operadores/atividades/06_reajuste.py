salario = float(input("salario atual: "))
percentual = float(input("reajuste (%): "))

aumento = salario * percentual / 100
novo_salario = salario + aumento

print(f"aumento : R$ {aumento:.2f}")
print(f"novo salario : R$ {novo_salario:.2f}")