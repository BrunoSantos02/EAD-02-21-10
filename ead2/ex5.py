votos_cand = [0, 0, 0, 0] 
votos_nulos = 0
votos_brancos = 0

for i in range(100):
    voto = int(input(f"Digite o código do voto {i+1} (1-4=candidatos, 5=nulo, 6=branco): "))

    if 1 <= voto <= 4:
        votos_cand[voto - 1] += 1
    elif voto == 5:
        votos_nulos += 1
    elif voto == 6:
        votos_brancos += 1
    else:
        print("Código inválido! Voto não contabilizado.")

for i in range(4):
    print(f"Candidato {i+1}: {votos_cand[i]} votos")

print(f"Votos nulos: {votos_nulos}")
print(f"Votos em branco: {votos_brancos}")
