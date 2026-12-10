# Dicionário com dados da temporada de jogadores com código, nome, gols e total de gols
# com função de busca por código do jogador.

jogador = {}
temporada = []
gols = []
while True:
    jogador['nome'] = str(input('Digite o nome do jogador: ')).strip().upper()
    while not jogador['nome']:
        jogador['nome'] = str(input('Digite o nome do jogador: ')).strip().upper()
    while True:
        try:
            rodadas = int(input('Digite quantas rodadas o jogador jogou? '))
        except ValueError:
            print(f'\033[1;31mValor inválido!\033[m')
            continue
        if rodadas <= 0:
            print(f'\033[1;31mValor inválido!\033[m')
            continue
        break
    gol = []
    for i in range(0, rodadas):
        while True:
            try:
                gol = (int(input(f"Quantos gols {jogador['nome']} marcou na rodada {i + 1}? ")))
            except ValueError:
                print(f'\033[1;31mValor invalido!\033[m')
                continue
            if gol < 0:
                print(f'\033[1;31mValor invalido!\033[m')
                continue
            gols.append(gol)
            break
    jogador['gols'] = gols[:]
    jogador['total'] = sum(gols)
    temporada.append(jogador.copy())
    jogador.clear()
    gols.clear()
    while True:
        resposta = input('Ex: [S/N]\nDeseja continuar? ').strip().upper()
        if not resposta:
            print('\033[1;31mValor inválido!\033[m')
            continue
        if resposta not in ['S', 'N']:
            print('\033[1;31mDigite apenas "S" ou "N".\033[m')
            continue
        break
    if resposta == 'S':
        continue
    else:
        break
print(f'\n','-='*30)
print(f'{"COD":^7}{"NOME":<15}{"GOLS":<20}{"TOTAL":^7}')
print('-'*50)
for i,jogador in enumerate(temporada):
    print(f'{i:^7}{jogador['nome']:<15}{str(jogador['gols']):<20}{jogador['total']:^7}')
print('-'*50)
while True:
    while True:
        try:
            busca = int(input('\n[Digite o código do jogador]\n'
                              '[Digite o código 999 para finalizar!]\n'
                              'A temporada de qual jogador você deseja consultar? '))
        except ValueError:
            print('\033[1;31mValor inválido!\033[m')
            continue
        if (busca < 0 or busca > len(temporada) - 1) and busca != 999:
            print('\033[1;31mValor inválido!\033[m')
            continue
        break
    if busca == 999:
        print(f'\n{"-="*30}\n{"FINALIZANDO...":^60}\n{"-="*30}')
        break
    print(f'\n--LEVANTAMENTO DO JOGADOR {temporada[busca]["nome"]}')
    for i,gols in enumerate(temporada[busca]["gols"]):
        print(f'    No jogo {i+1} fez {gols} gols.')