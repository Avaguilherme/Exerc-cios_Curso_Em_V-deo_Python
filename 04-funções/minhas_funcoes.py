# Impede entradas inválidas para str, float e int 
# conjuntos numéricos | ccz = conjunto com zero; csc = conjunto sem zero; pos = apenas números positivos

def validacao(txt, formato, conjunto=None):
    if formato not in (str, int, float):
        raise ValueError('Insira um parâmetro definido para a função:\n'
        'str / float / int')
    if formato in (float, int):
        if conjunto is None or conjunto not in ('ccz','csc','pos'):
            raise ValueError('ccz = conjunto com zero; csc = conjunto sem zero; pos = apenas números positivos\n' \
            'Defina um parâmetro de conjunto para entradas numéricas.')
        while True:
            try:
                x = formato(input(f"{txt}"))
            except ValueError:
                print('\n\033[31mERRO! Digite um número válido.\033[m\n')
                continue
            if conjunto == 'ccz':
                break
            elif conjunto == 'csc':
                if x == 0:
                    print('\n\033[31mERRO! Digite um número diferente de zero.\033[m\n')
                    continue
            else:
                if x <= 0:
                    print('\n\033[31mERRO! Digite um número maior que zero.\033[m\n')
                    continue
            break
        return x
    else:
        while True:
            x = input(f"{txt}").strip()
            if not x:
                print('\n\033[31mERRO! Esse campo não pode ficar vazio.\033[m\n')
                continue
            break
        return x
    
