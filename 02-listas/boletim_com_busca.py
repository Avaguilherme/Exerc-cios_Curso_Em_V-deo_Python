# Boletim escolar com dados código, nome e notas guardados em listas com adições contínuas
# e função de busca através do código do aluno

boletim = []
alunos = []
notas = []
N_alunos = 0

while True:
    while True:
        Nome = str(input(f'Digite o nome do {N_alunos+1}º aluno: ')).strip().upper()
        if not Nome:
            print("\033[1;31mValor inválido! Digite novamente.\033[m")
            continue
        break
    while True:
        try:
            nota1 = float(input(f'Digite a primeira nota do {Nome}: '))
        except ValueError:
            print('\033[1;31mValor invalido! Digite apenas números reais não negativos.\033[m')
            continue
        if nota1 < 0 or nota1 > 10:
            print('\033[1;31mValor invalido! Digite apenas números reais não negativos no intervalo de 0.0 a 10.0.\033[m')
            continue
        if 0 <= nota1 <= 10:
            break
    while True:
        try:
            nota2 = float(input(f'Digite a segunda nota do {Nome}: '))
        except ValueError:
            print('\033[1;31mValor invalido! Digite apenas números reais não negativos.\033[m')
            continue
        if nota2 < 0 or nota2 > 10:
            print('\033[1;31mValor invalido! Digite apenas números reais não negativos no intervalo de 0.0 a 10.0.\033[m')
            continue
        if 0 <= nota2 <= 10:
            break
    media = (nota1 + nota2)/2
    media = round(media,2)
    notas.append(nota1)
    notas.append(nota2)
    alunos.append(N_alunos)
    alunos.append(Nome)
    alunos.append(media)
    alunos.append(notas[:])
    boletim.append(alunos[:])
    alunos.clear()
    notas.clear()
    N_alunos += 1
    while True:
        validacao = input('Deseja continuar? [S/N] ').strip().upper()
        if validacao not in ['S','N']:
            print('\033[1;31mDigite apenas S ou N !\033[m')
            continue
        else:
            break
    print('')
    print('='*30)
    if validacao == 'N':
        break

print(f'{'Nº':<5}{'NOME':<15}{'MÉDIA':^5}')
print('-'*30)
for aluno in boletim:
    print(f'{aluno[0]:<5}{aluno[1]:<15}{aluno[2]:^5}')
print('-'*30)
while True:
    try:
        print("\n[Digite o número do aluno]\n"
              "\033[1;33m[Digite 999 para sair]\033[m\n")
        comando = int(input("Deseja visualizar a nota de qual aluno? "))
    except ValueError:
        print('\n\033[1;31mValor invalido!.\033[m')
        continue
    if (comando < 0 or comando > (N_alunos-1)) and comando != 999:
        print('\n\033[1;31mValor invalido! Digite apenas números dentro da chamada ou 999 para sair.\033[m')
        continue
    if comando in range(0,N_alunos):
        for alunos in boletim:
            if comando == alunos[0]:
                print(f"\nAs notas de {alunos[1]} foram: {alunos[3]}")
    if comando == 999:
        break
print('')
print('\033[1;32mFinalizando...\033[m')









