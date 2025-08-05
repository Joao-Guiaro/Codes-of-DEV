import os
import datetime
def adicionar():
    os.system('cls')
    name = input('Digite o nome do aluno que você deseja registrar a presença: ')
    with open(lista, 'a')as arquivo:
        arquivo.write(f'{name} adicionado ás {data}\n')
    print(f'O aluno(a) {name} foi adicionado á lista!')
    introducao()
def ver():
    os.system('cls')
    print('Sua lista até o momento está assim: \n\n')
    with open(lista, 'r')as arquivo:
        tudo = arquivo.read() 
    print(f'{tudo}') 
    introducao()
def sair():
    os.system('cls')
    print('Obrigado pelo seu uso!!!')
def introducao():
    print(' === Sistema de Presença === \n [1] Registrar presença \n [2] Ver lista de presença \n [0] Sair')
    while True:
        op =input('Digite uma opção: ')
        if op == '1':
            adicionar()
            break
        elif op == '2':
            ver()
            break
        elif op == '0':
            sair()
            break
        else:
            print('RESPOSTA INVÁLIDA!!!')
    
lista = '20250729\\presencas.txt'
with open(lista, 'a') as aruivo:
    data = datetime.datetime.now()
    aruivo.write('\n\n=== Lista de Preença ===\n\n')
introducao()