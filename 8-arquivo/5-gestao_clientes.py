from dataclasses import dataclass
import os
os.system("cls")

ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

def salvar_cliente():
    print("\n=== CADASTRAR CLIENTE ===")

def mostrar_todos_clientes():
    print('\n=== TODOS OS CLIENTES ===')

while True:
    print('''
    ==== GESTAO DE CLIENTES ===
    1 - CADASTRAR CLIENTE
    2 - EXIBIR TODOS OS CLIENTES
    3 - SAIR
    ''')
    opcao = int(input('digite a opçao desejada: '))
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print('\n opcao invalida , tente novamente!')
    input('pressione uma tecla pra continuar...')
    os.system('cls')