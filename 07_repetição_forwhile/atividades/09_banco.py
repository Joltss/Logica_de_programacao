saldo = 500
while True:
    print("1 - depositar | 2 - sacar | 3 - consultar | 0 - sair")
    opcao = input("Opção: ")
    if opcao == "0":
        break
    elif opcao == 3:
        print(f"Saldo: R$ {saldo:.2f}")
    elif opcao in ("1", "2"):
        valor = float(input("Valor: "))
        if valor <= 0:
            print("Valor invalido")
        elif opcao == "1":
            saldo += valor
        elif valor <= saldo:
            saldo -= valor
        else:
            print("saldo insuficiente")
    else:
        print("opção invalida")
    print(f"Saldo final: R$ {saldo:.2f}")