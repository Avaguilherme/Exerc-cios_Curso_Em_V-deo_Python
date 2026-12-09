import datetime
usuario = {}
while True:
    usuario['nome'] = str(input('Digite seu nome: ')).strip().upper()
    if not usuario['nome']:
        print(f'\n\033[1;31mDigite seu nome!\033[m\n')
        continue
    break
while True:
    try:
        usuario['ano'] = int(input('Digite o ano de nascimento: '))
    except ValueError:
        print(f'\n\033[1;31mDigite o seu ano de nascimento! Ex: 1998\033[m\n')
        continue
    if usuario['ano'] < 1900 or usuario['ano'] > datetime.datetime.now().year:
        print(f'\n\033[1;31mValor inválido!\033[m\n')
        continue
    while True:
        try:
            print(f'Digite 0 caso não possua CTPS.')
            usuario['CTPS'] = int(input('Digite o número da sua CTPS: '))
        except ValueError:
            print(f'\n\033[1;31mDigite apenas números inteiros. Ex: 1234\033[m\n')
            continue
        if usuario['CTPS'] < 0:
            print(f'\n\033[1;31mDigite apenas números inteiros. Ex: 1234\033[m\n')
            continue
        break
    break
usuario['idade'] = datetime.datetime.now().year - usuario['ano']
if usuario['CTPS'] != 0:
    while True:
        try:
            usuario['contratacao'] = int(input('Digite o ano da sua contratação: '))
        except ValueError:
            print(f'\n\033[1;31mDigite o seu ano de contratação! Ex: 1998\033[m\n')
            continue
        if usuario['contratacao'] < (usuario['ano']+14) or usuario['contratacao'] > datetime.datetime.now().year:
            print(f'\n\033[1;31mSua CTPS é assinada a partir dos seus 14 anos de idade até a data atual!\033[m\n')
            continue
        while True:
            try:
                usuario['salario'] = float(input('Digite seu salário: '))
            except ValueError:
                print(f'\n\033[1;31mDigite apenas números! Ex: 1800.00\033[m\n')
                continue
            if usuario['salario'] < 1500:
                print(f'\n\033[1;31mO piso salarial é de R$ 1500.00\033[m\n')
                continue
            break
        break
    usuario['salario'] = round(usuario['salario'],2)
    usuario['aposentadoria'] = (usuario['contratacao'] + 35) - usuario['ano']
    print('-=' * 30)
    print(f'{usuario['nome']} tem {usuario['idade']} anos.\n'
          f'sua CTPS {usuario['CTPS']} foi assinada em {usuario['contratacao']}\n'
          f'com salário de R${usuario["salario"]}.\n'
          f'{usuario['nome']} irá se aposentar com {usuario["aposentadoria"]}.')
else:
    print('-='*30)
    print(f'{usuario['nome']} tem {usuario['idade']} anos e não possui CTPS.')


