print("="*60)
print("MENU DE OPÇÔES")
print("1.para somar")
print("2.para subtrair")
print("3.multiplicar")
print("4.dividir")
print("="*60)
v1 = float(input("valor 1: "))
v2 = float(input("valor 2: "))
opcao = int(input("digite uma opção: "))

if opcao == 1:
    print(f"a soma de {v1}+{v2}= {v1 + v2}")
elif opcao == 2: 
    print(f"a subtração de {v1}-{v2}= {v1 - v2}")
elif opcao == 3:
    print(f"a multiplicação de {v1}*{v2}= {v1 * v2}")
elif opcao == 4: 
    print(f"a divisão de {v1}/{v2} = {v1 / v2}")

print("OPERAÇÃO ENCERRADA")