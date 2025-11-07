
A = int(input("Digite um número para calcular o fatorial: "))
resultado = 1
sequencia = ""

for i in range(A, 0, -1):
    resultado *= i
    sequencia += str(i)
    if i != 1:
        sequencia += " x "

print(f"{A}! = {sequencia} = {resultado}")
