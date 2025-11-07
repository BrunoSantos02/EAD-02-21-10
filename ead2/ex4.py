negativos = 0

for i in range(5):
    valor = float(input(f"Digite o {i+1}º valor: "))
    if valor < 0:
        negativos += 1

print(f"\nQuantidade de valores negativos: {negativos}")
