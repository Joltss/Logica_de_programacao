produto = input("Produto: ")
status = input("Bloqueado (s/n): ").strip().lower()
bloqueado = status == "s"
liberado = (status in ("s", "n")) and not bloqueado
print("Produto:", produto)
print("Liberado:", liberado)
