lista = ["paula","maria","jose"]
idade = [45,23,67]
nm = input("Digite novo nome: ")
id = int(input("Digite idade:"))
lista.append(nm)
idade.append(id)
for i in range(len(lista)):
    ordem = i+1
    print(f"{ordem} Nome: {lista[i]} Idade: {idade[i]}")
    