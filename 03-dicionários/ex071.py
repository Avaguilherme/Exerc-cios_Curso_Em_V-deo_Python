usuario = {}
pessoas = []
while True:
    while True:
        usuario['nome'] = str(input(f"Digite o nome do {(len(pessoas)) + 1}º usuário: ")).strip().upper()
        if not usuario['nome']:
            print(f'\033[1;31mNão é possível inserir um valor vazio a esse campo!\033[m')
            continue
        break
    while True:
        usuario['sexo'] = str(input(f"Ex: [F/M]\nDigite o sexo de {usuario['nome']}: ")).strip().upper()
        if not usuario['sexo']:
            print(f'\033[1;31mNão é possível inserir um valor vazio a esse campo!\033[m')
            continue
        if usuario['sexo'] not in ['F', 'M']:
            print(f'\033[1;31mDigite apenas "F" ou "M" para continuar!\033[m')
            continue
        break
    while True:
        try:
            usuario['idade'] = int(input(f"Digite a idade de {usuario['nome']}: "))
        except ValueError:
            print(f'\033[1;31mDigite apenas números inteiros!\033[m')
            continue
        if usuario['idade'] <= 0:
            print(f'\033[1;31mDigite apenas números inteiros positivos!\033[m')
            continue
        break
    pessoas.append(usuario.copy())
    usuario.clear()
    while True:
        resposta = str(input(f"Ex: [S/N]\nDeseja adicionar mais uma pessoa? ")).strip().upper()
        if not resposta:
            print(f'\033[1;31mNão é possível inserir um valor vazio a esse campo!\033[m')
            continue
        if resposta not in ['S', 'N']:
            print(f'\033[1;31mDigite apenas "S" ou "N" para continuar!\033[m')
            continue
        break
    if resposta == 'S':
        continue
    else:
        break
print('-='*30,'\n')
soma = 0
mulheres = []
for p in pessoas:
    soma += p['idade']
    if p['sexo'] == 'F':
        mulheres.append(p['nome'])
media = soma / len(pessoas)
maiores_media = []
for p in pessoas:
    if p['idade'] > media:
        maiores_media.append(p['nome'])

print(f"Foram cadastradas {len(pessoas)} pessoa(s).\n"
      f"A média de idade do grupo cadastrado é de {media:.1f} anos.")
if len(mulheres) > 0:
    print('As mulheres cadastradas foram: ', end='')
    for i,p in enumerate(mulheres):
        if i == len(mulheres)-1:
            print(f'{p}')
        else:
            print(f'{p}, ', end='')
if len(maiores_media) > 0:
    print('As pessoas com idade acima da média de idade do grupo foram: ', end='')
    for i,p in enumerate(maiores_media):
        if i == len(maiores_media)-1:
            print(f'{p}')
        else:
            print(f'{p}, ', end='')
print('\n','-='*30)