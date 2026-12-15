positivos = 0 
negativos = 0
for i in range(5):
    resposta = input("satisfeito (s/n): ").strip().lower()
    if resposta == "s":
        positivos += 1
    elif resposta == "n":
        negativos += 1
    else:
        print("resposta invalida")
    print("positivos: ",positivos)
    print("negativo",negativos) 