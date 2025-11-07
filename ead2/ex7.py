nome = input("Digite seu nome completo: ")

primeiro_nome = nome.split()[0]

print("Primeiro nome na horizontal:")
print(primeiro_nome)

print("\nPrimeiro nome na vertical:")
for letra in primeiro_nome:
    print(letra)
