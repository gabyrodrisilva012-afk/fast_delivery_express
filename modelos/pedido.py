class Pedido:

    def __init__(self, codigo, cliente, peso, distancia, tipo_entrega):
        self.__codigo = codigo
        self.__cliente = cliente
        self.__peso = peso
        self.__distancia = distancia
        self.__tipo_entrega = tipo_entrega

        self.__status = "Em preparação"

    @property
    def codigo(self):
        return self.__codigo

    @property
    def status(self):
        return self.__status

    @property
    def cliente(self):
        return self.__cliente

    @property
    def tipo_entrega(self):
        return self.__tipo_entrega

    def atualizar_status(self, novo_status):
        self.__status = novo_status

    def calcular_frete(self):
        return self.__tipo_entrega.calcular_frete()

    def __str__(self):
        return (
            f"Código: {self.codigo} | "
            f"Cliente: {self.cliente.nome} | "
            f"Frete: R$ {self.calcular_frete():.2f} | "
            f"Status: {self.status}"
        )

