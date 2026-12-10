boletim = { }
while True:
    boletim['nome'] = str(input('Digite o nome do aluno: ')).strip().upper()
    if not boletim['nome']:
        print('\033[1;31mvalor inválido! Digite novamente.\033[m')
        continue
    break
while True:
    try:
        boletim['media'] = float(input(f'Digite a média do {boletim['nome']}: '))
    except ValueError:
        print(f'\033[1;31mValor inválido! Digite apenas números.\033[m')
        continue
    if boletim['media'] < 0 or boletim['media'] > 10:
        print(f'\033[1;31mDigite apenas números reais positivos entre 0 e 10!\033[m')
        continue
    break
boletim['media'] = round(boletim['media'],2)
if boletim['media'] >= 7:
    boletim['situação'] = '\033[1;32mAprovado\033[m'
else:
    boletim['situação'] = '\033[1;31mReprovado\033[m'
print(f'Nome é igual a {boletim["nome"]}')
print(f'Média é igual a {boletim["media"]}')
print(f'Situação é igual a {boletim['situação']}')

