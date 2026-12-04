class Smartphone:
    def __init__(self, marca, modelo, capacidade_bateria):
        self.marca = marca
        self.modelo = modelo
        self.capacidade_bateria = capacidade_bateria

    def carregar(self, minutos):
        print(f"O {self.marca} {self.modelo} está carregando por {minutos} minutos...")
