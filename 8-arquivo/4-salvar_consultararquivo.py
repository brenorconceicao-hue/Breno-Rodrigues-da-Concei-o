from dataclasses import dataclass
import os

os.system("cls")


@dataclass
class Cliente:
  nome: str
  idade: int
  altura: float

ARQUIVO = "dados_clientes.csv"
QUANTIDADES_CLIENTES = 2
lista_clientes = []

def salvar_cliente(lista_clientes):
  # salvando em um arquivo.
  with open(ARQUIVO, "a") as arquivo_clientes:
    for cliente in lista_clientes:
      arquivo_clientes.write(
          f"{cliente.nome},{cliente.idade},{cliente.altura}\n"
      )

def ler_dados(lista_clientes):
  lista_clientes.clear()
  with open(ARQUIVO, "r") as arquivo_clientes:
    for linha in arquivo_clientes:
      nome, idade, altura = linha.strip().split(",")
      lista_clientes.append(
          Cliente(nome=nome, idade=int(idade), altura=float(altura))
      )

  print("\n EXIBINDO DADOS DOS CLIENTES: ")
  for cliente in lista_clientes:
    print(f"Nome: {cliente.nome}")
    print(f"idade: {cliente.idade}")
    print(f"Altura: {cliente.altura}")
    print(f"===========================")

novo_cliente = Cliente(
    nome=input("digite seu nome: "),
    idade=int(input("digite sua idade: ")),
    altura=float(input("digite sua altura: ")),
)

lista_clientes.append(novo_cliente)
salvar_cliente(lista_clientes)
ler_dados(lista_clientes)
