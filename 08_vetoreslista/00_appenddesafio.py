produto = ["maça","banana"]
Preco = [3,5]
estoque =[40,50]
linha = "-"*50

pr = input("Digite um produto: ")
pre = float(input("Digite o valor: "))
esto = int(input("Digite a quantidade: "))

produto.append(pr)
Preco.append(pre)
estoque.append(esto)
for i in range(len(produto)):
    n = i+1
    print(linha)
    total = Preco[i]*estoque[i]
    print(f"{n} Produto: {produto[i]} Preço: {Preco[i]} Estoque: {estoque[i]}")
    print(f"Valor Estoque: R$ {total:.2f}".replace(".",","))