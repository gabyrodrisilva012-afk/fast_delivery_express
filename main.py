from modelos.entregador import Entregador
from modelos.cliente import Cliente
from modelos.pedido import Pedido


from services.cliente_service import ClienteService
from services.pedido_service import PedidoService
from services.entrega_service import EntregaService

entregadores = []

from utils.menu import exibir_menu

cliente_service = ClienteService()
pedido_service = PedidoService()

while True:

    exibir_menu()

    opcao = input("Escolha: ")

    if opcao == "1":

        nome = input("Nome: ")
        cpf = input("CPF: ")
        telefone = input("Telefone: ")
        endereco = input("Endereço: ")

        cliente = Cliente(
            nome,
            cpf,
            telefone,
            endereco
        )

        cliente_service.cadastrar(cliente)

        print("\nCliente cadastrado com sucesso!")

    elif opcao == "2":

        print("\n<- CLIENTES CADASTRADOS ->\n")

        clientes = cliente_service.listar()

        if not clientes:
            print("Nenhum cliente cadastrado.")
        else:
            for cliente in clientes:
                print(cliente)

        input("\nPressione Enter para continuar...")

    elif opcao == "3":

        cpf = input("Digite o CPF: ")

        cliente = cliente_service.buscar(cpf)

        if cliente:
            print("\nCliente encontrado:")
            print(cliente)
        else:
            print("\nCliente não encontrado.")

        input("\nPressione Enter para continuar...")

    elif opcao == "4":

        nome = input("Nome: ")
        veiculo = input("Veículo: ")
        cnh = input("CNH: ")

        entregador = Entregador(
            nome,
            veiculo,
            cnh
        )

        entregadores.append(entregador)

        print("\nEntregador cadastrado com sucesso!")

    elif opcao == "5":

        codigo = input("Código: ")
        cpf = input("CPF do cliente: ")

        cliente = cliente_service.buscar(cpf)

        if cliente is None:
            print("\nCliente não encontrado!")
            input("\nPressione Enter para continuar...")
            continue

        peso = float(input("Peso do pedido (kg): "))
        distancia = float(input("Distância (km): "))

        print("\n1 - Comum")
        print("2 - Expressa")
        print("3 - Premium")

        tipo = input("Tipo: ")

        entrega = EntregaService.criar_entrega(
            int(tipo),
            distancia
        )

        pedido = Pedido(
            codigo,
            cliente,
            peso,
            distancia,
            entrega
        )

        pedido_service.cadastrar(pedido)

        print("\nPedido cadastrado com sucesso!")

    elif opcao == "6":

        print("\n<- PEDIDOS CADASTRADOS ->\n")

        pedidos = pedido_service.listar()

        if not pedidos:
            print("Nenhum pedido cadastrado.")
        else:
            for pedido in pedidos:
                print(pedido)

        input("\nPressione Enter para continuar...")

    elif opcao == "7":

        codigo = input("Código do pedido: ")

        encontrado = False

        for pedido in pedido_service.listar():

            if pedido.codigo == codigo:

                print("\n1 - Em preparação")
                print("2 - Saiu para entrega")
                print("3 - Entregue")
                print("4 - Cancelado")

                op = input("Novo status: ")

                if op == "1":
                    pedido.atualizar_status("Em preparação")
                elif op == "2":
                    pedido.atualizar_status("Saiu para entrega")
                elif op == "3":
                    pedido.atualizar_status("Entregue")
                elif op == "4":
                    pedido.atualizar_status("Cancelado")

                print("\nStatus atualizado!")
                encontrado = True
                break

        if not encontrado:
            print("\nPedido não encontrado.")

        input("\nPressione Enter para continuar...")

    elif opcao == "0":
        break