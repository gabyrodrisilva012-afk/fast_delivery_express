from interfaces.calculo_frete_interface import CalculoFreteInterface

class EntregaComum(CalculoFreteInterface):

    def __init__(self, distancia):
        self.distancia = distancia

    def calcular_frete(self):
        return self.distancia * 1.5


class EntregaExpressa(CalculoFreteInterface):

    def __init__(self, distancia):
        self.distancia = distancia

    def calcular_frete(self):
        return self.distancia * 3


class EntregaPremium(CalculoFreteInterface):

    def __init__(self, distancia):
        self.distancia = distancia

    def calcular_frete(self):
        return self.distancia * 5 + 20