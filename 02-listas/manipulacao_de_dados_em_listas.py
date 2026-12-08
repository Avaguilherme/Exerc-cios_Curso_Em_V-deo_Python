galera = []
pessoas = []
while True:
    while True:
        pessoas.append(str(input("Digite o nome da pessoa: ")))
        print('')
        if not pessoas[0]:
            print('\033[1;31mVocê precisa digitar um nome\033[m\n')
            pessoas.clear()
            continue
        break
    while True:
        try:
            pessoas.append(int(input("Digite a idade da pessoa: ")))
            print('')
        except ValueError:
            print('\033[1;31mVocê precisa digitar um número inteiro\033[m\n')
            pessoas.pop()
            continue
        if int(pessoas[1]) < 0:
            print('\033[1;31mVocê precisa digitar um número inteiro positivo\033[m\n')
            pessoas.pop()
            continue
        break 
    print("-"*30)
    galera.append(pessoas[:])
    pessoas.clear()
    while True:
        print('[0] Sim [1] Não')
        c = input('Deseja continuar? ')
        print('')
        if not c or c not in ['0','1']:
            print('\033[1;31mVocê precisa digitar 0 ou 1\033[m\n')
            continue
        break
    if c == '1':
        break
    print("-"*30,"\n")
maiores = []
menores = []
for p in galera:
    if p[1] >= 21:
        maiores.append(p[0])
    else:
        menores.append(p[0])
if len(maiores) == 0:
    print('Não há pessoa(s) com mais de 21 anos.')
else:
    print(f"Temos {len(maiores)} pessoa(s) com mais de 21 anos, sendo ela(s):")
    for p in maiores:
        print(p)
if len(menores) == 0:
    print('Não há pessoa(s) com menos de 21 anos.')
else:
    print(f"Temos {len(menores)} pessoa(s) com menos de 21 anos, sendo ela(s):")
    for p in menores:
        print(p)