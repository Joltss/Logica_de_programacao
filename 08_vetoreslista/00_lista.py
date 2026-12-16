nome = "reginaldo"
nome = ["reginaldo","joão paulo","el pepe"]
idade = [46,42,67]
profissao = ["nutricionista","chapeiro","influencer"]

# print(f"{nome}\n{idade}\n{profissao}")
linha = print("="*60)
t = len(nome)
while True:
    posicao = int(input("digite um número"))
    print(linha)
    print("Tamanaho da lista: {t} posições")
    if posicao < 3 and posicao > -4:
        print(f"Nome: {nome[posicao]}")
        print(f"Idade: {idade[posicao]}")
        print(f"Profissão: {profissao[posicao]}")
        print(f"{linha}\n")
    else:
        print(f"posição {posicao} invalida")
