media = int(input("Qual foi sua média? :"))
frequencia = int(input("Qual sua frequencia?: "))

if not (0 <= media <= 10 and 0 <= frequencia <= 100):
    print("dados invalidos")
elif frequencia < 75:
    print("Reprovado por falta")
elif media >= 7:
    print("aprovado")
elif media >= 5 :
    print("Recuperação")
else:
    print("Reprovado por nota")
