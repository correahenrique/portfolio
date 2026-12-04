class FreteSedex:
    def calcular_preco(self, peso):
        return 20.00 + peso * 5.00


class FreteTransportadora:
    def calcular_preco(self, peso):
        return 35.00 + peso * 2.50


def mostrar_frete(frete, peso):
    print(f"{type(frete).__name__} para {peso}kg: R$ {frete.calcular_preco(peso):.2f}")


mostrar_frete(FreteSedex(), 10)
mostrar_frete(FreteTransportadora(), 10)
