# Jogo de Par ou Ímpar com rodadas contínuas e break após derrota com contador de vitórias.

import random
vitorias = 0
while True:
    while True:
        escolha = (input("Digite a sua jogada [PAR/IMPAR]: ")).strip().upper()
        print('')
        if escolha in ("PAR","IMPAR"):
            break
        print("Digite apenas \033[1;31m'PAR'\033[m ou \033[1;31m'IMPAR'\033[m\n")
    while True:
        # Uso de try/except para validar a conversão da entrada da variável a fim de evitar perca de fluídez por
        # entradas não inteiras (Ex: texto, float ou vazio).
        try:
            jogada = int(input("Escolha sua jogada [1/10]: "))
            print('')
        except ValueError:
            print('\033[1;31mDigite apenas números inteiros entre 1 e 10!\033[m\n')
            continue
        if jogada in range(1,11):
            break
        print('\033[1;31mDigite apenas números inteiros entre 1 e 10!\033[m\n')
    cpu = random.randint(1,10)
    if escolha == "PAR":
        print("--"*20)
        # Rodada definida pela verificação do resto da divisão por 2 entre a soma da entrada do usuário e o valor gerado
        # pelo randint (linha 24). Par = resto 0 | Ímpar = resto = 1.
        if (jogada + cpu) % 2 == 0:
            print(f"Você colocou {jogada} e eu {cpu}")
            print(f"{jogada} + {cpu} = {jogada+cpu}")
            print("DEU \033[1;33mPAR\033[m VOCÊ VENCEU! PARABÉNS!!")
            vitorias += 1
            print("--"*20,"\n")
        else:
            print(f"Você colocou {jogada} e eu {cpu}")
            print(f"{jogada} + {cpu} = {jogada + cpu}")
            print("DEU \033[1;33mIMPAR\033[m VOCÊ PERDEU! L0SERRR!!")
            print("--"*20,"\n")
            break
    else:
        print("--"*20)
        if (jogada + cpu) % 2 != 0:
            print(f"Você colocou {jogada} e eu {cpu}")
            print(f"{jogada} + {cpu} = {jogada+cpu}")
            print("DEU \033[1;33mIMPAR\033[m VOCÊ VENCEU! PARABÉNS!!")
            print("--"*20,"\n")
            vitorias += 1
        else:
            print(f"Você colocou {jogada} e eu {cpu}")
            print(f"{jogada} + {cpu} = {jogada + cpu}")
            print("DEU \033[1;33mPAR\033[m VOCÊ PERDEU! L0SERR!!")
            print("--"*20,"\n")
            break
print(f"Você obteve {vitorias} vitoria(s)\n")
print("\033[1;32mPROGRAMA FINALIZADO\033[m")

