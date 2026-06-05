import os
from utils.formatador import Formatador


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def exibir_menu():

    Formatador.titulo("FAST DELIVERY EXPRESS")

    print("1 -> Cadastrar Cliente")
    print("2 -> Listar Clientes")
    print("3 -> Buscar Cliente")
    print("4 -> Cadastrar Entregador")
    print("5 -> Criar Pedido")
    print("6 -> Listar Pedidos")
    print("7 -> Atualizar Status do Pedido")
    print("0 -> Sair")

    Formatador.separador()