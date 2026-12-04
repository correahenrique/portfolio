class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        return "O animal emite um som."


class Gato(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca

    def emitir_som(self):
        return "Miau!"


gato = Gato("Mingau", 3, "Siamês")
print(f"{gato.nome}, {gato.idade} anos, raça {gato.raca}: {gato.emitir_som()}")
