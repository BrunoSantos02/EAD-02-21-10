
alturas = []

for i in range(15):
    altura = float(input(f"Digite a altura da {i+1}ª pessoa (em metros): "))
    alturas.append(altura)

menor = min(alturas)
maior = max(alturas)

print(f"\nMenor altura do grupo: {menor:.2f} m")
print(f"Maior altura do grupo: {maior:.2f} m")
