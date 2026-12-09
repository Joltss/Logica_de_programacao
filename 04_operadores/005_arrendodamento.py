v1 = float(input("digite um valor: "))
qtd = int(input("digite uma quantidade: "))
divisao = v1 / qtd
print(f"a divisão entre {v1} e {qtd:.2f} é: ")
print(f"Resultado com 2f : {divisao} ")
print(f"Resultado com round : {round(divisao,2)}")