from modelos.entrega import (
    EntregaComum,
    EntregaExpressa,
    EntregaPremium
)

class EntregaService:

    @staticmethod
    def criar_entrega(tipo, distancia):

        if tipo == 1:
            return EntregaComum(distancia)

        elif tipo == 2:
            return EntregaExpressa(distancia)

        elif tipo == 3:
            return EntregaPremium(distancia)

        return None

    @staticmethod
    def calcular_frete(entrega):
        return entrega.calcular_frete()