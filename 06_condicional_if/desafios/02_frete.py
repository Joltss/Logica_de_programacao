total = float(input("Compra: "))
uf = input("UF: ").strip().upper()
total2 = total + 25
if total <= 0 :
    print("valor invalido")
elif total >= 300 and uf == "CE":
    print(f"total da compra: R${total}".replace(".",","))
    print("frete:0")
elif total < 300 :
    print(f"Total da compra: {total2}".replace(".",","))
    print("frete:25")


# Valide o valor da compra.

# Verifique as duas condições para frete grátis.

# Defina a tarifa de frete.

# Apresente o frete e o total da compra.
