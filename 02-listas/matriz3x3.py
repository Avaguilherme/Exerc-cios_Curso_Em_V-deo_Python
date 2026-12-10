# Criação e alimentação de matriz 3x3 através de listas e laços de repetição

linhas = []
for i in range(0,3):
    linhas.append([0,0,0])
pares = 0
coluna3 = 0
maior_linha2 = 0

for i in range(0,3):
    for j in range(0,3):
        while True:
            try:
                elemento = float(input((f"Digite o elemento índice [{i},{j}] da matriz: ")))
            except ValueError:
                print("\n\033[1;31mValor inválido! Digite novamente.\033[m\n")
                continue
            break
        if elemento % 2 == 0:
            pares += elemento
        if j == 2:
            coluna3 += elemento
        linhas[i][j] = elemento
        if i == 1:
            if j == 0:
                maior_linha2 = elemento
                continue
            if elemento > maior_linha2:
                maior_linha2 = elemento
print('')
print('='*50)
print('')

for i in range(0,3):
    print(' '*5,'[ ',end="")
    for j in range(0,3):
        if j != 2:
            print(f'{str(linhas[i][j]):^10}',end=" , ")
        else:
            print(f'{str(linhas[i][j]):^10}]')

print('')
print('='*50)
print('')

print(f'A soma de todos os valores pares é igual a {pares}')
print(f"A soma dos valores da terceira coluna é igual a {coluna3}")
print(f'O maior valor digitado da segunda linha foi {maior_linha2}')