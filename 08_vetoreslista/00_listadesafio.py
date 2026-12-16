produto = ["mouse","monitor","teclado","china"]
valor = [10,40,25,999]
estoque = [20,15,30,999]

linha = "-"*60
t =len(produto)
while True:
    posicao = int(input("Escolha um produto: "))
    print(f"{linha}")
    if posicao < 4 and posicao > -5:
        print(f"produto: {produto[posicao]}")
        print(f"valor: {valor[posicao]}".replace (".",","))
        print(f"estoque: {estoque[posicao]}")
        total = estoque[posicao] * valor[posicao]
        print(f"Valor Estoque: R$ {total:.2f}".replace(".",","))
        print(f"{linha}\n")
    else:
        print(f"produto {posicao} indisponivel")
    

