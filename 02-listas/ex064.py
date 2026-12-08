# [0,0] - [0,1] - [0,2]
# [1,0] - [1,1] - [1,2]
# [2,0] - [2,1] - [2,2]

linhas = []
matriz = []
pares = 0
coluna3 = 0
maior_linha2 = 0

for i in range(0,3):
    for j in range(0,3):
        elemento = int(input(f"Digite o elemento índice [{i},{j}] da matriz: "))
        if elemento % 2 == 0:
            pares += elemento
        if j == 2:
            coluna3 += elemento
        if i == 1:
            if elemento > maior_linha2:
                maior_linha2 = elemento
        linhas.append(elemento)
        matriz.append(linhas[:])
        linhas.clear()

print('')
print('='*30)
print('')

for i in range(0,9):
    if (i+1) % 3 != 0:
        print(f'\033[1;34m{matriz[i]}\033[m', end='')
    else:
        print(f'\033[1;34m{matriz[i]}\033[m')

print('')
print('='*30)
print('')

print(f'A soma de todos os valores pares é igual a {pares}')
print(f"A soma dos valores da terceira coluna é igual a {coluna3}")
print(f'O maior valor digitado da segunda linha foi {maior_linha2}')
