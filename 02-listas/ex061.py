galera = []
pessoas = []
c = '0'
while c != '1':
    pessoas.append(str(input("Digite o nome da pessoa: ")))
    pessoas.append(int(input("Digite a idade da pessoa: ")))
    print("-"*30)
    galera.append(pessoas[:])
    pessoas.clear()
    print('[0] Sim [1] Não')
    c = input('Deseja continuar? ')
    while c != '0' and c!= '1':
        print('-'*30)
        if c not in ['0','1']:
            print('\033[1;31mVocê precisa digitar 0 ou 1\033[m')
        print('[0] Sim [1] Não')
        c = input('Deseja continuar? ')
    print("-"*30)
maiores = []
menores = []
for p in galera:
    if p[1] >= 21:
        maiores.append(p[0])
    else:
        menores.append(p[0])
if len(maiores) == 0:
    print('Não há pessoas com mais de 21 anos.')
else:
    print(f"Temos {len(maiores)} pessoas com mais de 21 anos, sendo eles:")
    for p in maiores:
        print(p)
if len(menores) == 0:
    print('Não há pessoas com menos de 21 anos.')
else:
    print(f"Temos {len(menores)} pessoas com menos de 21 anos, sendo eles:")
    for p in menores:
        print(p)