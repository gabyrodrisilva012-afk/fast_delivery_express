class Validador:

    @staticmethod
    def validar_cpf(cpf):
        """
        Verifica se o CPF possui 11 dígitos numéricos.
        """
        return cpf.isdigit() and len(cpf) == 11

    @staticmethod
    def validar_telefone(telefone):
        """
        Verifica se o telefone possui apenas números
        e pelo menos 10 dígitos.
        """
        return telefone.isdigit() and len(telefone) >= 10

    @staticmethod
    def validar_distancia(distancia):
        """
        Verifica se a distância é maior que zero.
        """
        return distancia > 0

    @staticmethod
    def validar_peso(peso):
        """
        Verifica se o peso é maior que zero.
        """
        return peso > 0