tentativas = 0
while tentativas < 3:
    senha = input("senha fictícia: ")
    tentativas += 1 
    if senha == "1234":
        print("Acesso autorizado")
        break
    print("Senha incorreta")
else:
    print("limite de tentativas atingido") 