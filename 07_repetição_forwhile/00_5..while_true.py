linhas = ("-"*60)
while True:
    print(linhas)

    opcao = int(input("digite um código(1,2,3,0): "))
 
    if opcao == 1:
        print(f"você digitou essa opção {opcao}")
    elif opcao == 2:
        print(f"você digitou essa opção {opcao}")
    elif opcao == 3:
        print(f"você digitou essa opção {opcao}")
    elif opcao == 0:
        sair = input("deseja sair? s/n")
        if (sair == "s"):
            print(f"você digitou essa opção {opcao}")
            print(f"{opcao} sistema intemrrompido")
            break

    else:
        print(f"você digitou essa opção {opcao}")
        print(f"opção{opcao} invalida")
    print("dentro do laço")

