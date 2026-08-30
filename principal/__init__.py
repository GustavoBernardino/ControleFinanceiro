from time import sleep
from datetime import datetime
arq = 'movimentaçoes.txt'  #Arquivo onde esta sando meus dados

def cadastrar(arq,tipo,descrição,valor,categoria,data):
    try:
        a = open(arq,'at')
    except:
        print('Houve um erro na abertura do arquivo')
    else:
        try:
            a.write(f'{tipo};{descrição};{valor:.2f};{categoria};{data}\n')
        except:
            print('Houve um erro na hora de escrever os dados')
        else:
            print('Dados adicionados com sucesso!')
        a.close()


def linha(msg):
    print('='*30)
    print(f'{msg}'.center(30))
    print('='*30)


def menu():
    print('=' *30)
    print('CONTROLE FINANCEIRO'.center(30))
    print('='*30)
    print('[1] Cadastrar Movimentação\n'
          '[2] Listar Movimentações\n'
          '[3] Pesquisar por Categoria\n'
          '[4] Mostrar resumo\n'
          '[5] Sair')
    print('='*30)


def lerArquivo(nome):
    try:
        a = open(nome,'rt')
    except:
        print('Erro ao ler o arquivo')
    else:
        linha('Listagem de Movimentações')
        for linhas in a:
            dado = linhas.strip().split(';')
            print(f'Tipo: {dado[0]}')
            print(f'Descrição: {dado[1]}')
            print(f'Valor: {dado[2]}')
            print(f'Categoria: {dado[3]}')
            print(f'Data: {dado[4]}')
            print('='*30)
        a.close()


while True:
    menu()
    opçao = input('Opção desejada: ').strip()

    if opçao == '1':
        tipo = int(input('Deseja cadastrar uma [1]Receita ou [2]Despesa: '))
        while tipo not in (1,2):
            print('Opção inválida')
            tipo = int(input('Deseja cadastrar uma [1]Receita ou [2]Despesa: '))
        if tipo == 1:
            linha(tipo)
            tipo = ('Despesa')
            print('Descrição inicial: Alimentação, Transporte, Moradia, Lazer, Saúde, Salário ou Outros: ')
            descrição = str(input('Descrição: ')).strip()
            valor = float(input('Valor: '))
            categoria = str(input('Categoria: ')).strip()
            while True:
                data = input('Digite a Data [DD/MM/AAAA]: ').strip()
                try:
                    datetime.strptime(data,'%d/%m/%Y')
                    break
                except ValueError:
                    print('Data inválida! Digite no formato DD/MM/AAAA.')
            cadastrar(arq, tipo, descrição, valor, categoria, data)



    elif opçao == '2':
        sleep(1)
        print('Listar Movimentções')
        lerArquivo(arq)

    elif opçao == '3':
        sleep(1)
        print('Pesquisar por Categoria')

    elif opçao == '4':
        sleep(1)
        print('Mostrar Resumo')

    elif opçao == '5':
        sleep(1)
        print('Encerrando Programa !!!')
        sleep(0.5)
        print('Até Mais ...')
        break
    else:
        print('ERRO! Digite uma opção válida! ')
