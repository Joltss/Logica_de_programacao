produtos = ["mouse","teclado","mouse","monitor"]

busca = input("produto: ").strip().lower()

if busca in produtos:
    
    print("primeiro índice: ",produtos.index(busca))
    print("Ocorrências: ",produtos.count(busca))

else:
    print("Não encontrado")