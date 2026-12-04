class Eletrodomestico:
    def __init__(self, voltagem, preco):
        self.voltagem = voltagem
        self.preco = preco


class Microondas(Eletrodomestico):
    def __init__(self, voltagem, preco, potencia_watts):
        super().__init__(voltagem, preco)
        self.potencia_watts = potencia_watts

    def funcionar(self):
        return f"Microondas de {self.potencia_watts}W ({self.voltagem}V) esquentando a comida."


micro = Microondas(110, 450.00, 900)
print(micro.funcionar())
print(f"Preço: R$ {micro.preco:.2f}")
