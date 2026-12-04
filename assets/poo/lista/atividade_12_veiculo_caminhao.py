class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano


class Caminhao(Veiculo):
    def __init__(self, marca, ano, capacidade_carga_toneladas):
        super().__init__(marca, ano)
        self.capacidade_carga_toneladas = capacidade_carga_toneladas

    def descrever(self):
        return f"Caminhão {self.marca} ({self.ano}) com capacidade de {self.capacidade_carga_toneladas} toneladas."


caminhao = Caminhao("Volvo", 2020, 25)
print(caminhao.descrever())
