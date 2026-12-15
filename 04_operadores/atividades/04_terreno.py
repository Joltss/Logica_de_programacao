largura = float(input("largura (m) : "))
comprimento = float(input("comprimento (m) : "))

área = largura * comprimento

perimetro = 2 * (largura + comprimento)

diagonal = (largura ** 2 + comprimento ** 2) ** 0.5

print(f"área: {área:.2f} m²")
print(f"perimetro: {perimetro:.2f} m")
print(f"diagonal: {diagonal:.2f} m")

