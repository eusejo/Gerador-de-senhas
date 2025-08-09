import string
from random import choice
from time import sleep
from progress.bar import Bar
import os

print('### LastPass versão Lite ###\n')

# gera senhas a partir de caracteres aleatórios
def gerador():
    chars = string.ascii_lowercase+string.ascii_uppercase+string.digits+r'-_~^"<>|\/{;:]#@!%$&?[}*'
    senha = ''
    tam = int(input('qual o tamanho desejado: '))

    # Cria a senha
    for c in range(tam):
        char = choice(chars[:])
        senha += char
    return senha

# salva em um documento de texto
def salvar(folder='sehnas'):
    
    if not os.path.exists(folder):
        os.mkdir(folder)        
    
    password_folder = os.path.join(folder,'senhas.txt')
    
    try:
        with open(password_folder,'a') as senhas:
            senhas.write(f'{senha}\n')
            # Gera a barra de carregamento L35 também
            with Bar('processando ') as bar:
                for i in range(100):
                    sleep(0.02)
                    bar.next()
            print('Salvo com sucesso')
            sleep(1)
    except Exception as erro:
        print(f'Erro ao salvar senha {erro}')

senha = gerador()
print(F'Senha: {senha}')
opcao = int(input('\nsalvar senhas? [1] sim [2] não -> '))


if opcao == 1:
    salvar()
elif opcao == 2:
    print('Tchau!')
    sleep(1)